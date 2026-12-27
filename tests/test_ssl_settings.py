import datetime
import http.server
import os
import ssl
import subprocess
import sys
import threading

import pytest

from ctm_python_client.core.comm import (
    Environment,
    OnPremAAPIClient,
    SaasAAPIClient,
    SSL_CA_CERT_ENV_VAR,
    VERIFY_SSL_ENV_VAR,
    resolve_ssl_settings,
)
from ctm_python_client.core.credential import SimpleCredentials


@pytest.fixture(autouse=True)
def clear_ssl_env(monkeypatch):
    monkeypatch.delenv(VERIFY_SSL_ENV_VAR, raising=False)
    monkeypatch.delenv(SSL_CA_CERT_ENV_VAR, raising=False)


def cert_reqs(client):
    return client.apiclient.rest_client.pool_manager.connection_pool_kw['cert_reqs']


def test_verification_disabled_by_default():
    assert Environment.create_saas('https://example.invalid/automation-api', api_key='key').verify_ssl is False
    assert Environment.create_onprem('host', username='u', password='p').verify_ssl is False
    assert Environment.create_workbench().verify_ssl is False


def test_explicit_argument_overrides_default():
    assert Environment.create_onprem('host', username='u', password='p', verify_ssl=True).verify_ssl is True
    assert Environment.create_saas('https://example.invalid', api_key='key', verify_ssl=True).verify_ssl is True


@pytest.mark.parametrize('value, expected', [('true', True), ('1', True), ('YES', True), ('false', False), ('0', False)])
def test_env_var_overrides_default(monkeypatch, value, expected):
    monkeypatch.setenv(VERIFY_SSL_ENV_VAR, value)
    assert Environment.create_onprem('host', username='u', password='p').verify_ssl is expected
    assert Environment.create_saas('https://example.invalid', api_key='key').verify_ssl is expected


def test_explicit_argument_overrides_env_var(monkeypatch):
    monkeypatch.setenv(VERIFY_SSL_ENV_VAR, 'false')
    assert Environment.create_saas('https://example.invalid', api_key='key', verify_ssl=True).verify_ssl is True


def test_invalid_env_var_raises(monkeypatch):
    monkeypatch.setenv(VERIFY_SSL_ENV_VAR, 'maybe')
    with pytest.raises(ValueError, match=VERIFY_SSL_ENV_VAR):
        resolve_ssl_settings()


def test_ca_cert_implies_verification(monkeypatch):
    env = Environment.create_onprem('host', username='u', password='p', ssl_ca_cert='corp-ca.pem')
    assert (env.verify_ssl, env.ssl_ca_cert) == (True, 'corp-ca.pem')

    monkeypatch.setenv(SSL_CA_CERT_ENV_VAR, 'env-ca.pem')
    env = Environment.create_onprem('host', username='u', password='p')
    assert (env.verify_ssl, env.ssl_ca_cert) == (True, 'env-ca.pem')

    assert Environment.create_onprem('host', username='u', password='p', verify_ssl=False).verify_ssl is False


def test_settings_reach_connection_pool():
    env = Environment.create_onprem('host', username='u', password='p', verify_ssl=True, ssl_ca_cert='corp-ca.pem')
    client = env.create_aapi_client()
    assert isinstance(client, OnPremAAPIClient)
    assert cert_reqs(client) == ssl.CERT_REQUIRED
    assert client.apiclient.rest_client.pool_manager.connection_pool_kw['ca_certs'] == 'corp-ca.pem'

    client = Environment.create_saas('https://example.invalid', api_key='key', verify_ssl=True).create_aapi_client()
    assert isinstance(client, SaasAAPIClient)
    assert cert_reqs(client) == ssl.CERT_REQUIRED

    assert cert_reqs(Environment.create_onprem('host', username='u', password='p').create_aapi_client()) == ssl.CERT_NONE
    assert cert_reqs(Environment.create_saas('https://example.invalid', api_key='key').create_aapi_client()) == ssl.CERT_NONE


def test_authenticate_keeps_verification():
    client = SaasAAPIClient('https://example.invalid', SimpleCredentials('', 'key'), verify_ssl=True)
    client.authenticate()
    assert client.apiclient.configuration.verify_ssl is True
    assert cert_reqs(client) == ssl.CERT_REQUIRED


def test_disabling_verification_warns():
    with pytest.warns(UserWarning, match='TLS certificate verification is disabled'):
        resolve_ssl_settings(verify_ssl=False)


def test_import_does_not_suppress_insecure_request_warning():
    code = (
        'import warnings, urllib3, ctm_python_client.core.comm, ctm_python_client.ext.autogen\n'
        'assert not any(f[0] == "ignore" and f[2] is urllib3.exceptions.InsecureRequestWarning for f in warnings.filters)\n'
    )
    subprocess.run([sys.executable, '-c', code], check=True,
                   env={**os.environ, 'PYTHONPATH': os.pathsep.join(sys.path)})


@pytest.fixture
def self_signed_https_server(tmp_path):
    pytest.importorskip('cryptography')
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import NameOID

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'untrusted-endpoint.invalid')])
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
            .serial_number(x509.random_serial_number()).not_valid_before(now)
            .not_valid_after(now + datetime.timedelta(days=1)).sign(key, hashes.SHA256()))
    cert_path, key_path = tmp_path / 'srv.crt', tmp_path / 'srv.key'
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    key_path.write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL,
                                           serialization.NoEncryption()))

    received = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            received.append(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            body = b'{"username": "u", "token": "t", "version": "9.0.21"}'
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    server = http.server.HTTPServer(('127.0.0.1', 0), Handler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(cert_path, key_path)
    server.socket = context.wrap_socket(server.socket, server_side=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f'https://127.0.0.1:{server.server_address[1]}/automation-api', received
    server.shutdown()


def test_untrusted_certificate_rejected_when_verifying(self_signed_https_server):
    url, received = self_signed_https_server
    client = OnPremAAPIClient(url, SimpleCredentials('ctm_admin', 'secret'), verify_ssl=True)
    with pytest.raises(Exception, match='CERTIFICATE_VERIFY_FAILED'):
        client.authenticate()
    assert received == []


def test_untrusted_certificate_accepted_when_not_verifying(self_signed_https_server):
    url, received = self_signed_https_server
    client = OnPremAAPIClient(url, SimpleCredentials('ctm_admin', 'secret'), verify_ssl=False)
    client.authenticate()
    assert len(received) == 1
