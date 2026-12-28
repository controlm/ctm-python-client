import abc
import os
import typing
import json
import warnings
from unittest import result
import attrs
import enum

from clients import ctm_api_client, ctm_saas_client
from ctm_python_client.core.credential import AbstractCredentials, SimpleCredentials

import urllib3

from clients.ctm_api_client.rest import ApiException

__all__ = ['AbstractAAPIClient', 'AAPIClientResponse',
           'OnPremAAPIClient', 'SaasAAPIClient', 'EnvironmentMode', 'Environment',
           'resolve_ssl_settings']

VERIFY_SSL_ENV_VAR = 'CTM_VERIFY_SSL'
SSL_CA_CERT_ENV_VAR = 'CTM_SSL_CA_CERT'

_TRUE_VALUES = ('1', 'true', 'yes', 'on')
_FALSE_VALUES = ('0', 'false', 'no', 'off')


def resolve_ssl_settings(verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None,
                         default_verify_ssl: bool = False) -> typing.Tuple[bool, typing.Optional[str]]:
    """
    Resolve TLS certificate verification settings.

    Precedence: explicit arguments, then the CTM_VERIFY_SSL / CTM_SSL_CA_CERT environment
    variables, then default_verify_ssl. Supplying a CA bundle implies verification unless
    verify_ssl is explicitly False.
    """
    if ssl_ca_cert is None:
        ssl_ca_cert = os.environ.get(SSL_CA_CERT_ENV_VAR) or None

    if verify_ssl is None:
        env_value = os.environ.get(VERIFY_SSL_ENV_VAR, '').strip().lower()
        if env_value in _TRUE_VALUES:
            verify_ssl = True
        elif env_value in _FALSE_VALUES:
            verify_ssl = False
        elif env_value:
            raise ValueError(
                f'Invalid value for {VERIFY_SSL_ENV_VAR}: {env_value!r}. Expected one of {_TRUE_VALUES + _FALSE_VALUES}')
        else:
            verify_ssl = True if ssl_ca_cert else default_verify_ssl

    if not verify_ssl:
        warnings.warn(
            'TLS certificate verification is disabled; credentials and API keys can be intercepted. '
            f'Pass verify_ssl=True (and ssl_ca_cert=<CA bundle path> for private CAs) or set {VERIFY_SSL_ENV_VAR}=true.')
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    return verify_ssl, ssl_ca_cert


class AAPIClientResponse:

    def __init__(self, success: bool, result: typing.Any = None, errors: typing.List[typing.Any] = None) -> None:
        self.success = success
        self.result = result
        self.errors = errors

    def is_ok(self):
        return self.success


def sanitize_output(apirequest):
    def wrap(*args, **kwargs):
        try:
            res = apirequest(*args, **kwargs)
            return AAPIClientResponse(True, res)
        except Exception as e:
            errors = [err.get('message', '') + ' ' + err.get('item', '')
                      for err in json.loads(e.body)['errors']]
            raise RuntimeError(f"AAPI request failed: {', '.join(errors)}")

    return wrap


class AbstractAAPIClient(abc.ABC):

    @abc.abstractclassmethod
    def authenticate(self):
        pass


class OnPremAAPIClient(AbstractAAPIClient):

    def __init__(self, endpoint: str, credentials: AbstractCredentials,
                 verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None) -> None:
        super().__init__()

        self.endpoint = endpoint
        self.credentials = credentials
        self.verify_ssl, self.ssl_ca_cert = resolve_ssl_settings(verify_ssl, ssl_ca_cert)

        self.configuration = ctm_api_client.Configuration()
        self.configuration.host = self.endpoint
        self.configuration.verify_ssl = self.verify_ssl
        self.configuration.ssl_ca_cert = self.ssl_ca_cert
        self.configuration.api_key_prefix['Authorization'] = 'Bearer'

        self.apiclient = ctm_api_client.ApiClient(self.configuration)

        # apis
        self.session_api = ctm_api_client.SessionApi(self.apiclient)
        self.config_api = ctm_api_client.ConfigApi(self.apiclient)
        self.build_api = ctm_api_client.BuildApi(self.apiclient)
        self.deploy_api = ctm_api_client.DeployApi(self.apiclient)
        self.run_api = ctm_api_client.RunApi(self.apiclient)

        # self.authenticate()

    def authenticate(self):
        self.apiclient.configuration.host = self.endpoint
        self.apiclient.configuration.api_key_prefix['Bearer'] = 'Bearer'
        token = self.session_api.do_login(
            {
                'username': self.credentials.get_username(),
                'password': self.credentials.get_password()
            }
        ).token
        self.apiclient.configuration.api_key['Bearer'] = token


class SaasAAPIClient(AbstractAAPIClient):

    def __init__(self, endpoint: str, credentials: AbstractCredentials,
                 verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None) -> None:
        super().__init__()

        self.endpoint = endpoint
        self.credentials = credentials
        self.verify_ssl, self.ssl_ca_cert = resolve_ssl_settings(
            verify_ssl, ssl_ca_cert, default_verify_ssl=True)

        self.configuration = ctm_saas_client.Configuration()
        self.configuration.host = self.endpoint
        self.configuration.verify_ssl = self.verify_ssl
        self.configuration.ssl_ca_cert = self.ssl_ca_cert
        self.configuration.api_key['x-api-key'] = self.credentials.get_password()

        self.apiclient = ctm_saas_client.ApiClient(self.configuration)

        # apis
        self.config_api = ctm_saas_client.ConfigApi(self.apiclient)
        self.build_api = ctm_saas_client.BuildApi(self.apiclient)
        self.deploy_api = ctm_saas_client.DeployApi(self.apiclient)
        self.run_api = ctm_saas_client.RunApi(self.apiclient)

        self.authenticate()

    def authenticate(self):

        self.apiclient.configuration.host = self.endpoint
        self.apiclient.configuration.api_key['x-api-key'] = self.credentials.get_password()


class EnvironmentMode(enum.Enum):
    ONPREM = 'Control-M'
    WORKBENCH = 'Control-M Workbench'
    SAAS = 'Control-M Helix'


class Environment:

    @staticmethod
    def create_workbench(host: str = 'localhost', port: str = '8443',
                         verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None):
        return Environment(f'https://{host}:{port}/automation-api', 'workbench', 'workbench', mode=EnvironmentMode.WORKBENCH,
                           verify_ssl=verify_ssl, ssl_ca_cert=ssl_ca_cert)

    @staticmethod
    def create_onprem(host: str, port: str = '8443',  username: str = None, password: str = None, credentials: AbstractCredentials = None,
                      verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None):
        return Environment(f'https://{host}:{port}/automation-api', username=username, password=password, credentials=credentials, mode=EnvironmentMode.ONPREM,
                           verify_ssl=verify_ssl, ssl_ca_cert=ssl_ca_cert)

    @staticmethod
    def create_saas(endpoint: str, api_key: str = None, credentials: AbstractCredentials = None,
                    verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None):
        return Environment(endpoint=endpoint, api_key=api_key, credentials=credentials, mode=EnvironmentMode.SAAS,
                           verify_ssl=verify_ssl, ssl_ca_cert=ssl_ca_cert)

    def __init__(self, endpoint: str, username: str = None, password: str = None, api_key: str = None, credentials: AbstractCredentials = None, mode: EnvironmentMode = None,
                 verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None) -> None:
        """
        :param verify_ssl: Verify the server TLS certificate. Defaults to the CTM_VERIFY_SSL environment variable,
            otherwise True for SaaS and False for on-prem and workbench.
        :param ssl_ca_cert: Path to a CA bundle used for verification (e.g. a private enterprise CA).
            Defaults to the CTM_SSL_CA_CERT environment variable.
        """
        self.endpoint = endpoint
        self.credentials = credentials
        self.mode = mode

        self._validate_input(username, password, api_key, credentials, mode)

        self.verify_ssl, self.ssl_ca_cert = resolve_ssl_settings(
            verify_ssl, ssl_ca_cert, default_verify_ssl=self.mode == EnvironmentMode.SAAS)

    def create_aapi_client(self) -> AbstractAAPIClient:
        client_class = SaasAAPIClient if self.mode == EnvironmentMode.SAAS else OnPremAAPIClient
        return client_class(self.endpoint, self.credentials, verify_ssl=self.verify_ssl, ssl_ca_cert=self.ssl_ca_cert)

    def _validate_input(self, username: str = None,  password: str = None, api_key: str = None, credentials: AbstractCredentials = None, mode: EnvironmentMode = None):
        if mode is None:
            if credentials is not None:
                raise Exception(
                    'Please define EnvironmentMode when working with Credentials object')
            else:
                if api_key and (password or username):
                    raise Exception(
                        'Cannot define api_key and password or username')

                if api_key is None and username is None and password is None:
                    raise Exception(
                        'api_key or (username + password) needs to be defined')

                if username and not password:
                    raise Exception('Cannot define username without password')

                if password and not username:
                    raise Exception('Cannot define password without username')

                if api_key:
                    self.mode = EnvironmentMode.SAAS
                    self.credentials = SimpleCredentials('', api_key)

                else:
                    self.mode = EnvironmentMode.ONPREM
                    self.credentials = SimpleCredentials(
                        username=username, password=password)

        else:
            # TO DO : Validate
            if credentials is None:
                if mode == EnvironmentMode.SAAS:
                    self.credentials = SimpleCredentials('', api_key)
                else:
                    self.credentials = SimpleCredentials(username, password)
