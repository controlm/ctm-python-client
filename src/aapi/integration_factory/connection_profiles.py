
from __future__ import annotations
import attrs
import typing
import enum
from aapi.bases import AAPIObject
from aapi.job import Job
from aapi.connectionprofile import ConnectionProfile


@attrs.define
class ConnectionProfileIBMMQ(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:IBM MQ', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:IBM MQ'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    i_b_m_m_q_console_url: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'IBM MQ Console URL'})
    queue_manager_name: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Queue Manager Name'})
    queue_name: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Queue Name'})
    api_version: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'API_Version'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSAPIntegrationSuite(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:SAP Integration Suite', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:SAP Integration Suite'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    action: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Action'})
    authentication_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'Authentication URL'})
    integration_flow_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Integration Flow Client ID'})
    integration_flow_client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                                      '_aapi_repr_': 'Integration Flow Client Secret'})
    api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API URL'})
    api_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'API Client ID'})
    api_client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'API Client Secret'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsDataSync(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS DataSync', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS DataSync'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_data_sync_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'AWS DataSync URL'})
    aws_logs_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Logs URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPVertexAI(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Vertex AI', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Vertex AI'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identitty_type: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Identitty Type'})
    service_type: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Service Type'})
    gcp_vertex_ai__url: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'GCP Vertex AI  URL'})
    gcp_vertex_ai_url: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'GCP Vertex AI URL'})
    location: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Location'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsDynamoDB(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS DynamoDB', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS DynamoDB'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_dynamo_db_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'AWS DynamoDB URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSAPBuildProcessAutomation(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:SAP Build Process Automation', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:SAP Build Process Automation'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Token URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPDeploymentManager(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Deployment Manager', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Deployment Manager'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    deployment_manager_url: str = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'Deployment Manager URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureDevOps(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure DevOps', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure DevOps'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    azure_dev_ops_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Azure DevOps URL'})
    organization_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Organization ID'})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    azure_username: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Azure Username'})
    azure_devops_token: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Azure Devops Token'})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Azure Login URL'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSAPIBP(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:SAP IBP', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:SAP IBP'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    host: str = attrs.field(kw_only=True, default=None,
                            metadata={'_aapi_repr_': 'Host'})
    service_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Service URL'})
    user_name: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'User Name'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsRDS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS RDS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS RDS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_r_d_s_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'AWS RDS URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    master_username: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Master Username'})
    master_user_password: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'Master User Password'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsEC2(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS EC2', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS EC2'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    ec2_region: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'EC2 Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Access key ID'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection timeout'})


@attrs.define
class ConnectionProfileRubrik(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Rubrik', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Rubrik'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    rubrik_url: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Rubrik URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    secret_token: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Secret Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsAutoScalingGroups(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Auto Scaling Groups', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Auto Scaling Groups'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    auto_scaling_groups_url: str = attrs.field(kw_only=True, default=None, metadata={
                                                 '_aapi_repr_': 'Auto Scaling Groups URL'})
    ec2_url: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'EC2 URL'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Access key ID'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection timeout'})


@attrs.define
class ConnectionProfileAwsBackup(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Backup', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Backup'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_backup_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'AWS Backup URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAirbyte(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Airbyte', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Airbyte'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    airbyte_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Airbyte Base URL'})
    api_key: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'API Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPVM(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP VM', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP VM'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    gcp_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'GCP API URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection timeout'})


@attrs.define
class ConnectionProfileAwsAppRunner(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS App Runner', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS App Runner'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_app_runner_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'AWS App Runner URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPDataFusion(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Data Fusion', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Data Fusion'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    gcp_data_fusion_url: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'GCP Data Fusion URL'})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileOracleIntegrationCloud(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Oracle Integration Cloud', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Oracle Integration Cloud'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    o_i_c_runtime_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'OIC Runtime URL'})
    o_i_c_designtime_url: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'OIC Design-time URL'})
    integration_instance: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'Integration Instance'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    access_token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Access Token URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileDatadog(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Datadog', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Datadog'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    datadog_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Datadog URL'})
    api_key: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'API Key'})
    application_key: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Application Key'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileUIPath(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:UI Path', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:UI Path'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    tenant_name: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Tenant Name'})
    tenant_url: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Tenant Url'})
    app_id: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'App ID'})
    app_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'App Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureVirtualMachineScaleSets(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Virtual Machine Scale Sets', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Virtual Machine Scale Sets'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Azure Login URL'})
    virtual_machine_scale_set_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Virtual Machine Scale Set URL'})
    virtual_machine_scale_set_resource: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Virtual Machine Scale Set Resource'})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    token_file_location: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Token File Location'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    empty: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Empty'})


@attrs.define
class ConnectionProfileAwsGlue(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Glue', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Glue'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    glue_url: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Glue url'})
    aws_logs_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Logs URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Access key ID'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileApacheAirflow(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Apache Airflow', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Apache Airflow'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    airflow_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Airflow URL'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsCloudFormation(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS CloudFormation', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS CloudFormation'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    cloud_formation_url: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'CloudFormation URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileMicrosoftPowerAutomate(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Microsoft Power Automate', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Microsoft Power Automate'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    power_automate_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'Power Automate URL'})
    resource: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Resource'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsAppFlow(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS AppFlow', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS AppFlow'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_appflow_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Appflow URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Access key ID'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureBatchAccounts(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Batch Accounts', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Batch Accounts'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    azure_ad_url: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Azure AD url'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    app_id: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'App ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    batch_resource_url: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Batch Resource url'})
    batch_account_name: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Batch Account Name'})
    batch_region_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Batch Region ID'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})


@attrs.define
class ConnectionProfileAzureFunctions(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Functions', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Functions'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Azure Login URL'})
    function_app_web_site: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Function App Web Site'})
    resource: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Resource'})
    custom_app_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Custom App Key'})
    token_file_location: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Token File Location'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsEMR(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS EMR', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS EMR'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Base URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Access Key ID'})
    aws_secret_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'AWS Secret Access Key'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileDataiku(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Dataiku', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Dataiku'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    dataiku_d_s_s_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Dataiku DSS URL'})
    api_secret_key: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'API Secret Key'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileTableau(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Tableau', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Tableau'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    tableau_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Tableau URL'})
    token_name: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Token Name'})
    token_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Token Secret'})
    site_name: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Site Name'})
    api_version: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'API Version'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection timeout'})


@attrs.define
class ConnectionProfileGCPDataplex(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Dataplex', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Dataplex'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    gcp_dataplex_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'GCP Dataplex URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection timeout'})


@attrs.define
class ConnectionProfileGCPComposer(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Composer', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Composer'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    composer_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Composer URL'})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureVM(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure VM', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure VM'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    vm_resource: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'VM Resource'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Azure Login url'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    token_file_location: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Token File Location'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection timeout'})


@attrs.define
class ConnectionProfileApacheNiFi(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Apache NiFi', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Apache NiFi'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    ni_fi_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'NiFi URL'})
    port: str = attrs.field(kw_only=True, default=None,
                            metadata={'_aapi_repr_': 'Port'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSAPBTPScheduler(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:SAP BTP Scheduler', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:SAP BTP Scheduler'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    s_a_p_authentication_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'SAP Authentication URL'})
    trigger_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Trigger URL'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileArgoWorkflows(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Argo Workflows', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Argo Workflows'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    argo_server_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Argo Server URL'})
    argo_bearer_token: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Argo Bearer Token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})


@attrs.define
class ConnectionProfileGCPEventArc(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP EventArc', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP EventArc'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    eventarc_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Eventarc URL'})
    project_id: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Project ID'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPDataflow(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Dataflow', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Dataflow'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    data_flow_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'DataFlow URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})


@attrs.define
class ConnectionProfileAwsBedrock(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Bedrock', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Bedrock'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    bedrock_agent_runtime_url: str = attrs.field(kw_only=True, default=None, metadata={
                                                   '_aapi_repr_': 'Bedrock Agent Runtime URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileAwsMWAA(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS MWAA', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS MWAA'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_m_w_a_a_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS MWAA URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    aws_iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    idp_token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'IDP Token URL'})
    idp_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'IDP Client ID'})
    idp_client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'IDP Client Secret'})
    idp_scope: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'IDP Scope'})
    aws_s_t_s_endpoint_url: str = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'AWS STS Endpoint URL'})
    s_t_s_iam_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'STS IAM Role ARN'})
    s_t_s_iam_role_session_name: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'STS IAM Role Session Name'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileVeritasNetBackup(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Veritas NetBackup', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Veritas NetBackup'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    master_server_name: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Master Server Name'})
    endpoint_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Endpoint URL'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    domain_type: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Domain Type'})
    domain_name: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Domain Name'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API Token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileMatillion(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Matillion', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Matillion'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    environment: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Environment'})
    matillion_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'Matillion Base URL'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client Id'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    matillion_e_t_l_instance_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Matillion ETL Instance URL'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPDataproc(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Dataproc', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Dataproc'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    dataproc_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Dataproc URL'})
    service_account_key__json_format: str = attrs.field(kw_only=True, default=None, metadata={
                                                        '_aapi_repr_': 'Service Account Key (JSON Format)'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection timeout'})


@attrs.define
class ConnectionProfileVMwareByBroadcom(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:VMware By Broadcom', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:VMware By Broadcom'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureSynapse(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Synapse', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Synapse'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    azure_ad_url: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Azure AD url'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    app_id: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'App ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    synapse_resource: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Synapse Resource'})
    synapse_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Synapse url'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAmazonSES(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Amazon SES', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Amazon SES'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_s_e_s_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'AWS SES URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileCommunicationSuite(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Communication Suite', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Communication Suite'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    platform: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Platform'})
    microsoft_teams_webhook_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Microsoft Teams Webhook URL'})
    slack_webhook_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Slack Webhook URL'})
    telegram_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Telegram URL'})
    telegram_bot_token: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Telegram Bot Token'})
    telegram_chat_id: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Telegram Chat ID'})
    whats_app_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'WhatsApp URL'})
    whats_app_business_id: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'WhatsApp Business ID'})
    phone_number_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Phone Number ID'})
    recipient_phone_number: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'Recipient Phone Number'})
    user_access_token: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'User Access Token'})
    version: str = attrs.field(kw_only=True, default=None, metadata={
                               '_aapi_repr_': 'Version'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureMachineLearning(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Machine Learning', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Machine Learning'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Azure Login URL'})
    azure_management_url: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'Azure Management URL'})
    azure_m_l_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Azure ML URL'})
    location_name: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Location Name'})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureDataFactory(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Data Factory', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Data Factory'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    token_file_location: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Token File Location'})
    rest_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'REST Login url'})
    management_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Management url'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileWebServicesSOAP(ConnectionProfile):

    @attrs.define
    class WebServiceAuthenticationBasic(AAPIObject):

        user: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'User'})
        use_preemptive_auth: bool = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'UsePreemptiveAuth'})
        password: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Password'})

    _type: str = attrs.field(init=False, default='ConnectionProfile:Web Services SOAP', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Web Services SOAP'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    web_service_authentication_basic: WebServiceAuthenticationBasic = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationBasic'})


@attrs.define
class ConnectionProfileOCIDataScience(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:OCI Data Science', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:OCI Data Science'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oci_instances_url: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'OCI Instances URL'})
    oci_region: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'OCI Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    user_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'User OCID'})
    tenancy_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Tenancy OCID'})
    fingerprint: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Fingerprint'})
    private_key: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Private Key'})
    config_file_path: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Config File Path'})
    profile: str = attrs.field(kw_only=True, default=None, metadata={
                               '_aapi_repr_': 'Profile'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSAPDatasphere(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:SAP Datasphere', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:SAP Datasphere'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Base URL'})
    token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Token URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    refresh_token: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Refresh Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileOracleJDEdwardsEnterpriseOne(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Oracle JD Edwards EnterpriseOne', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Oracle JD Edwards EnterpriseOne'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    j_d_e_hostname_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'JDE Hostname URL'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client Id'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    id_p_token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'IdP Token URL'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileBoomiAtomsphere(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Boomi Atomsphere', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Boomi Atomsphere'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    api_username: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'API Username'})
    api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API Token'})
    end_point: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'End Point'})
    account_id: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AccountId'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSAPAnalyticsCloud(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:SAP Analytics Cloud', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:SAP Analytics Cloud'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    s_a_p_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'SAP API URL'})
    token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Token URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureDatabricks(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Databricks', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Databricks'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    token_file_location: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Token File Location'})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Azure Login url'})
    databricks_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Databricks url'})
    databricks_resource: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Databricks Resource'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileGitHubActions(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GitHub Actions', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GitHub Actions'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    git_hub_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'GitHub URL'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    token: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsECS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS ECS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS ECS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_ecs_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'AWS ECS URL'})
    cloud_watch_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Cloud Watch URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    aws_iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAutomationAnywhere(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Automation Anywhere', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Automation Anywhere'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    host: str = attrs.field(kw_only=True, default=None,
                            metadata={'_aapi_repr_': 'Host'})
    user_name: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'User Name'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})


@attrs.define
class ConnectionProfileLangGraph(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:LangGraph', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:LangGraph'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    lang_smith_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'LangSmith URL'})
    lang_smith_deployment_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'LangSmith Deployment URL'})
    lang_smith_service_api_key: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'LangSmith Service API Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})


@attrs.define
class ConnectionProfileJenkins(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Jenkins', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Jenkins'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    jenkins_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Jenkins URL'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    user_api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'User API Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileRabbitMQ(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:RabbitMQ', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:RabbitMQ'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    rabbit_m_q_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'RabbitMQ URL'})
    port: str = attrs.field(kw_only=True, default=None,
                            metadata={'_aapi_repr_': 'Port'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsBedrockAgentCore(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Bedrock AgentCore', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Bedrock AgentCore'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    bedrock_agent_core_runtime_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Bedrock AgentCore Runtime URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileMicrosoftFabric(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Microsoft Fabric', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Microsoft Fabric'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Login URL'})
    fabric_url: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Fabric URL'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    request_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Request Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})


@attrs.define
class ConnectionProfileAwsRedshift(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Redshift', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Redshift'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Base URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Access Key ID'})
    aws_secret_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'AWS Secret Access Key'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileVeeamBackup(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Veeam Backup', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Veeam Backup'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    enterprise_manager_server: str = attrs.field(kw_only=True, default=None, metadata={
                                                 '_aapi_repr_': 'Enterprise Manager Server'})
    url: str = attrs.field(kw_only=True, default=None,
                             metadata={'_aapi_repr_': 'URL'})
    api_supported_version: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'API Supported Version'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureBackup(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Backup', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Backup'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Azure Login URL'})
    azure_management_url: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'Azure Management URL'})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application__id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Application  ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileMicrosoftPowerBI(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Microsoft Power BI', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Microsoft Power BI'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    user_name: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'User Name'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API URL'})


@attrs.define
class ConnectionProfileSnowflake(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Snowflake', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Snowflake'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    snowflake_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Snowflake URL'})
    account_identifier: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Account Identifier'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    refresh_token: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Refresh Token'})
    redirect_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Redirect URL'})
    access_token: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Access Token'})


@attrs.define
class ConnectionProfileMicrosoftPowerBISP(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Microsoft Power BI SP', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Microsoft Power BI SP'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    power_b_i_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Power BI URL'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    user_name: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'UserName'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsDatabaseMigrationService(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Database Migration Service', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Database Migration Service'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_d_m_s_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'AWS DMS URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileMicroFocusWindows(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Micro Focus Windows', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Micro Focus Windows'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    mfbsi_directory_path: str = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'MFBSI Directory Path'})
    mfbsi_config_path: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'MFBSI Config Path'})
    runtime_environment: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Runtime Environment'})
    additional_micro_focus_settings_script: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Additional Micro Focus Settings Script'})
    micro_focus_authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Micro Focus Authentication'})
    micro_focus_user_id: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Micro Focus User ID'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    run_as: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Run As'})
    run_as_pass: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'RunAs-Pass'})


@attrs.define
class ConnectionProfileGCPManagedInstanceGroups(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Managed Instance Groups', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Managed Instance Groups'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    managed_instance_groups_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Managed Instance Groups URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileOCIDataTransforms(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:OCI Data Transforms', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:OCI Data Transforms'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oci_data_transform_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'OCI Data Transform URL'})
    hostname: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Hostname'})
    oci_region: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'OCI Region'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    tenancy_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Tenancy OCID'})
    database_name: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Database Name'})
    cloud_database_name: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Cloud Database Name'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureAIFoundry(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure AI Foundry', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure AI Foundry'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    foundry_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Foundry URL'})
    resource_name: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Resource Name'})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    api_key: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'API Key'})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Azure Login url'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    workload_identity_token_parameter: str = attrs.field(kw_only=True, default=None, metadata={
                                                         '_aapi_repr_': 'Workload Identity Token Parameter'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileIBMDataStageLinux(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:IBM DataStage Linux', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:IBM DataStage Linux'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    server_name: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Server Name'})
    domain_name: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Domain Name'})
    user_name: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'User Name'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    authentication_file: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication File'})
    empty: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Empty'})
    d_s_j_o_b_path: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'DSJOB Path'})


@attrs.define
class ConnectionProfileSnowflakeCortexAI(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Snowflake Cortex AI', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Snowflake Cortex AI'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    snowflake_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Snowflake URL'})
    account_identifier: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Account Identifier'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    snowflake_oauth_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                 '_aapi_repr_': 'Snowflake Oauth Client ID'})
    snowflake_oauth_client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                                     '_aapi_repr_': 'Snowflake Oauth Client Secret'})
    refresh_token: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Refresh Token'})
    redirect_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Redirect URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    identity_provider_url: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'Identity Provider URL'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})
    access_token: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Access Token'})


@attrs.define
class ConnectionProfileApacheKafkaViaConfluent(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Apache Kafka via Confluent', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Apache Kafka via Confluent'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    kafka_deployment: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Kafka Deployment'})
    kafka_cluster_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Kafka Cluster URL'})
    cluster_id: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Cluster ID'})
    kafka_authentication_endpoint: str = attrs.field(kw_only=True, default=None, metadata={
                                                     '_aapi_repr_': 'Kafka Authentication Endpoint'})
    confluent_authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                                       '_aapi_repr_': 'Confluent Authentication Method'})
    api_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'API Key ID'})
    api_key_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'API Key Secret'})
    o_auth_2_0_token_endpoint: str = attrs.field(kw_only=True, default=None, metadata={'_aapi_repr_': 'OAuth 2.0 Token Endpoint'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAlibabaECS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Alibaba ECS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Alibaba ECS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Access Key ID'})
    secret_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Secret Access Key'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    api_v_e_r_s_i_o_n: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'API-VERSION'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAnsibleAWX(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Ansible AWX', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Ansible AWX'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    ansible_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Ansible URL'})
    ansible_url_api_path: str = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'Ansible URL API Path'})
    ansible_token: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Ansible Token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPBatch(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Batch', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Batch'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    batch_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Batch URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsMainframeModernization(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Mainframe Modernization', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Mainframe Modernization'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    mainframe_modernization_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Mainframe Modernization URL'})
    aws_logs_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Logs URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileOCIGenerativeAIAgents(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:OCI Generative AI Agents', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:OCI Generative AI Agents'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oci_generative_ai_agents_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'OCI Generative AI Agents URL'})
    oci_region: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'OCI Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    user_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'User OCID'})
    tenancy_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Tenancy OCID'})
    fingerprint: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Fingerprint'})
    private_key: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Private Key'})
    config_file_path: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Config File Path'})
    profile: str = attrs.field(kw_only=True, default=None, metadata={
                               '_aapi_repr_': 'Profile'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileWebServicesREST(ConnectionProfile):

    @attrs.define
    class WebServiceAuthenticationBasic(AAPIObject):

        user: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'User'})
        use_preemptive_auth: bool = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'UsePreemptiveAuth'})
        password: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Password'})

    @attrs.define
    class WebServiceAuthenticationOauth2(AAPIObject):

        @attrs.define
        class BasicAuthentication(AAPIObject):

            user: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'User'})
            password: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Password'})

        @attrs.define
        class GrantTypePassword(AAPIObject):

            user: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'User'})
            password: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Password'})

        basic_authentication: BasicAuthentication = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'BasicAuthentication'})
        api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'ApiUrl'})
        grant_type_password: GrantTypePassword = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'GrantTypePassword'})
        client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'ClientId'})
        client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'ClientSecret'})
        content_type: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'ContentType'})
        headers: typing.List[str] = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'Headers'})
        body: typing.List[str] = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'Body'})

    @attrs.define
    class WebServiceAuthenticationAws(AAPIObject):

        @attrs.define
        class AuthMethodAccessAndSecretKeys(AAPIObject):

            access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'AccessKey'})
            secret_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                                 '_aapi_repr_': 'SecretAccessKey'})

        @attrs.define
        class AuthMethodIAMRole(AAPIObject):

            iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'IAMRole'})

        region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Region'})
        custom_service_name: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'CustomServiceName'})
        auth_method_access_and_secret_keys: AuthMethodAccessAndSecretKeys = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'AuthMethodAccessAndSecretKeys'})
        auth_method_iam_role: AuthMethodIAMRole = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'AuthMethodIAMRole'})

    @attrs.define
    class WebServiceAuthenticationGoogle(AAPIObject):

        class TokenType(enum.Enum):

            Access = "Access"
            Identity = "Identity"

        token_type: TokenType = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'TokenType'})
        service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'ServiceAccountKey'})

    _type: str = attrs.field(init=False, default='ConnectionProfile:Web Services REST', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Web Services REST'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    web_service_authentication_basic: WebServiceAuthenticationBasic = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationBasic'})
    web_service_authentication_oauth2: WebServiceAuthenticationOauth2 = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationOauth2'})
    web_service_authentication_aws: WebServiceAuthenticationAws = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationAws'})
    web_service_authentication_google: WebServiceAuthenticationGoogle = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationGoogle'})


@attrs.define
class ConnectionProfileOCIDataFlow(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:OCI Data Flow', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:OCI Data Flow'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oci_data_flow_url: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'OCI Data Flow URL'})
    oci_region: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'OCI Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    user_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'User OCID'})
    tenancy_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Tenancy OCID'})
    fingerprint: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Fingerprint'})
    private_key: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Private Key'})
    config_file_path: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Config File Path'})
    profile: str = attrs.field(kw_only=True, default=None, metadata={
                               '_aapi_repr_': 'Profile'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileTalendOAuth(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Talend OAuth', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Talend OAuth'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    talend_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Talend API URL'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureHDInsight(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure HDInsight', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure HDInsight'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    cluster_name: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Cluster Name'})
    cluster_username: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Cluster Username'})
    cluster_password: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Cluster Password'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsQuickSight(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS QuickSight', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS QuickSight'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_quick_sight_url: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'AWS QuickSight URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    aws_account_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Account ID'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAtlassianJira(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Atlassian Jira', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Atlassian Jira'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    jira_platform: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Jira Platform'})
    jira_url: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Jira URL'})
    atlassian_email: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Atlassian Email'})
    atlassian_token: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Atlassian Token'})
    jira_data_center_url: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'Jira Data Center URL'})
    jira_data_center_token: str = attrs.field(kw_only=True, default=None, metadata={
                                              '_aapi_repr_': 'Jira Data Center Token'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    jira_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Jira API URL'})
    cloud_id: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Cloud ID'})
    service_account_email: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Service Account Email'})
    s_p_api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'SP API Token'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileCircleCI(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:CircleCI', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:CircleCI'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    circle_c_i_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'CircleCI URL'})
    api_key: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'API Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureAppServicesWebJobs(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure App Services WebJobs', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure App Services WebJobs'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Login URL'})
    management_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Management URL'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileOracleFusionCloudESS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Oracle Fusion Cloud ESS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Oracle Fusion Cloud ESS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oracle_fusion_cloud_e_s_s_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Oracle Fusion Cloud ESS URL'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    access_token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Access Token URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsSageMaker(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS SageMaker', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS SageMaker'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    sage_maker_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'SageMaker URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})


@attrs.define
class ConnectionProfileAstronomer(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Astronomer', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Astronomer'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    deployment_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Deployment URL'})
    bearer_token: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Bearer Token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPAgentPlatform(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Agent Platform', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Agent Platform'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identitty_type: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Identitty Type'})
    service_type: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Service Type'})
    gcp_agent_platform_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'GCP Agent Platform URL'})
    gcp_notebooks_url: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'GCP Notebooks URL'})
    location: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Location'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileOracleUtilitiesCCS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Oracle Utilities CCS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Oracle Utilities CCS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oracle_utilities_c_c_s_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Oracle Utilities CCS URL'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    access_token_url: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Access Token URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileKubernetes(ConnectionProfile):

    @attrs.define
    class WebServiceAuthenticationBasic(AAPIObject):

        user: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'User'})
        use_preemptive_auth: bool = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'UsePreemptiveAuth'})
        password: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Password'})

    @attrs.define
    class WebServiceAuthenticationOauth2(AAPIObject):

        @attrs.define
        class BasicAuthentication(AAPIObject):

            user: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'User'})
            password: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Password'})

        @attrs.define
        class GrantTypePassword(AAPIObject):

            user: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'User'})
            password: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Password'})

        basic_authentication: BasicAuthentication = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'BasicAuthentication'})
        api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'ApiUrl'})
        grant_type_password: GrantTypePassword = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'GrantTypePassword'})
        client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'ClientId'})
        client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'ClientSecret'})
        content_type: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'ContentType'})
        headers: typing.List[str] = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'Headers'})
        body: typing.List[str] = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'Body'})

    @attrs.define
    class WebServiceAuthenticationAws(AAPIObject):

        @attrs.define
        class AuthMethodAccessAndSecretKeys(AAPIObject):

            access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'AccessKey'})
            secret_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                                 '_aapi_repr_': 'SecretAccessKey'})

        @attrs.define
        class AuthMethodIAMRole(AAPIObject):

            iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'IAMRole'})

        region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Region'})
        custom_service_name: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'CustomServiceName'})
        auth_method_access_and_secret_keys: AuthMethodAccessAndSecretKeys = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'AuthMethodAccessAndSecretKeys'})
        auth_method_iam_role: AuthMethodIAMRole = attrs.field(
            kw_only=True, default=None, metadata={'_aapi_repr_': 'AuthMethodIAMRole'})

    @attrs.define
    class WebServiceAuthenticationGoogle(AAPIObject):

        class TokenType(enum.Enum):

            Access = "Access"
            Identity = "Identity"

        token_type: TokenType = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'TokenType'})
        service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'ServiceAccountKey'})

    _type: str = attrs.field(init=False, default='ConnectionProfile:Kubernetes', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Kubernetes'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    namespace: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Namespace'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    spec_endpoint_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Spec Endpoint URL'})
    web_service_authentication_basic: WebServiceAuthenticationBasic = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationBasic'})
    web_service_authentication_oauth2: WebServiceAuthenticationOauth2 = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationOauth2'})
    web_service_authentication_aws: WebServiceAuthenticationAws = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationAws'})
    web_service_authentication_google: WebServiceAuthenticationGoogle = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'WebServiceAuthenticationGoogle'})
    kubernetes_cluster_url: str = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'Kubernetes Cluster URL'})
    service_token_file: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Service Token File'})


@attrs.define
class ConnectionProfileAwsSNS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS SNS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS SNS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_sns_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'AWS SNS URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    aws_iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsLambda(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Lambda', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Lambda'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    lambda_url: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Lambda URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key_id: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'AWS Access key ID'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileAlteryxTrifacta(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Alteryx Trifacta', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Alteryx Trifacta'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    trifacta_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Trifacta URL'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSnowflakeIdP(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Snowflake IdP', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Snowflake IdP'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    endpoint_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Endpoint URL'})
    account_identifier: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Account Identifier'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    idp_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'IDP URL'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})


@attrs.define
class ConnectionProfileAwsSQS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS SQS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS SQS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_sqs_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'AWS SQS URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    aws_iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileIBMDataStageWindows(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:IBM DataStage Windows', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:IBM DataStage Windows'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    server_name: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Server Name'})
    domain_name: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Domain Name'})
    user_name: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'User Name'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    authentication_file: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication File'})
    empty: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Empty'})
    d_s_j_o_b_path: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'DSJOB Path'})


@attrs.define
class ConnectionProfileGCPDataprep(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Dataprep', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Dataprep'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    gcp_dataprep_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'GCP Dataprep URL'})
    user_access_token: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'User Access Token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsGlueDataBrew(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Glue DataBrew', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Glue DataBrew'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_api_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'AWS API Base URL'})
    aws_logs_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Logs URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileDatabricks(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Databricks', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Databricks'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    databricks_workspace_url: str = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'Databricks workspace url'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    databricks_personal_access_token: str = attrs.field(kw_only=True, default=None, metadata={
                                                        '_aapi_repr_': 'Databricks personal access token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileAwsAthena(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Athena', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Athena'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    aws_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Base URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Secret Key'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileDBT(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:DBT', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:DBT'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    dbt_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'DBT URL'})
    dbt_token: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'DBT Token'})
    account_id: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Account ID'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureServiceBus(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Service Bus', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Service Bus'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Azure Login url'})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileFivetran(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Fivetran', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Fivetran'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    fivetran_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Fivetran Base URL'})
    api_base_64_key: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'API Base 64 Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileWorkato(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Workato', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Workato'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    workato_url: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Workato URL'})
    api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsBatch(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Batch', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Batch'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    batch_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Batch URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileNetBackup(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:NetBackup', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:NetBackup'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    master_server_name: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Master Server Name'})
    endpoint_url: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Endpoint URL'})
    authentication_type: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Authentication Type'})
    domain_type: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Domain Type'})
    domain_name: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Domain Name'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API Token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileSAPEventMesh(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:SAP Event Mesh', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:SAP Event Mesh'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    api_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'API Base URL'})
    event_mesh_queue_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                                   '_aapi_repr_': 'Event Mesh Queue Base URL'})
    grant_type: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Grant Type'})
    o_auth2_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'OAuth2 API URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})


@attrs.define
class ConnectionProfileGCPWorkflows(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Workflows', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Workflows'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    gcp_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'GCP API URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPBigQuery(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP BigQuery', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP BigQuery'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    gcp_big_query_url: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'GCP BigQuery URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    idp_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'IDP URL'})
    gcp_s_t_s_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'GCP STS URL'})
    client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Client ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    scope: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Scope'})
    gcp_audience: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'GCP Audience'})


@attrs.define
class ConnectionProfilePagerDuty(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:PagerDuty', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:PagerDuty'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    pager_duty_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Pager Duty URL'})
    api_key: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'API Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileTalendDataManagement(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Talend Data Management', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Talend Data Management'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API URL'})
    talend_url: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Talend URL'})
    personal_access_token_authorization: str = attrs.field(kw_only=True, default=None, metadata={
                                                           '_aapi_repr_': 'Personal access token authorization'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    connection_timout: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'ConnectionTimout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})


@attrs.define
class ConnectionProfileMicroFocusLinux(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Micro Focus Linux', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Micro Focus Linux'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    mfbsi_directory_path: str = attrs.field(kw_only=True, default=None, metadata={
                                                '_aapi_repr_': 'MFBSI Directory Path'})
    mfbsi_config_path: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'MFBSI Config Path'})
    runtime_environment: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Runtime Environment'})
    additional_micro_focus_settings_script: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Additional Micro Focus Settings Script'})
    enable_cluster_mode: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Enable Cluster Mode'})
    cluster_host: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Cluster Host'})
    cluster_port: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'Cluster Port'})
    casclsec_is_enabled_on_micro_focus: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'Casclsec is enabled on MicroFocus'})
    micro_focus_authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Micro Focus Authentication'})
    user_id: str = attrs.field(kw_only=True, default=None, metadata={
                               '_aapi_repr_': 'User ID'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    run_as: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Run As'})
    run_as_pass: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'RunAs-Pass'})


@attrs.define
class ConnectionProfileCrewAI(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:CrewAI', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:CrewAI'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    crew_url: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Crew URL'})
    token: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureResourceManager(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Resource Manager', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Resource Manager'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Azure Login URL'})
    azure_base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Azure Base URL'})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    app_id: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'App ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsStepFunctions(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Step Functions', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Step Functions'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    step_functions_url: str = attrs.field(kw_only=True, default=None, metadata={
                                            '_aapi_repr_': 'Step Functions URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    assume_role_arn: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Assume Role ARN'})
    assume_role_session: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Assume Role Session'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})


@attrs.define
class ConnectionProfileInformaticaCS(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Informatica CS', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Informatica CS'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Login URL'})
    base_url: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'Base URL'})
    username: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Username'})
    password: str = attrs.field(kw_only=True, default=None, metadata={
                                '_aapi_repr_': 'Password'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileTerraform(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Terraform', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Terraform'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    terraform_org_name: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Terraform Org Name'})
    token: str = attrs.field(kw_only=True, default=None, metadata={
                             '_aapi_repr_': 'Token'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})



@attrs.define
class ConnectionProfileAtlassianBitbucket(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Atlassian Bitbucket', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Atlassian Bitbucket'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    bitbucket_rest_url: str = attrs.field(kw_only=True, default=None, metadata={
                                               '_aapi_repr_': 'Bitbucket REST URL'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    account_email: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Account Email'})
    api_token: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'API Token'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    rerun_attempts: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Attempts'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPFunctions(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Functions', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Functions'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    gcp_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'GCP API URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAzureLogicApps(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Azure Logic Apps', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Azure Logic Apps'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    subscription_id: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Subscription ID'})
    authentication_method: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'Authentication Method'})
    specify_managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                          '_aapi_repr_': 'Specify Managed Identity Client ID'})
    managed_identity_client_id: str = attrs.field(kw_only=True, default=None, metadata={
                                                  '_aapi_repr_': 'Managed Identity Client ID'})
    resource_group: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Resource Group'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    application_id: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Application ID'})
    client_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Client Secret'})
    azure_login_url: str = attrs.field(kw_only=True, default=None, metadata={
                                         '_aapi_repr_': 'Azure Login URL'})
    http_codes: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'HTTP Codes'})
    rerun_interval: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Rerun Interval'})
    attempt_reruns: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Attempt Reruns'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileQlikCloud(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:Qlik Cloud', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:Qlik Cloud'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    qlik_api_url: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Qlik API URL'})
    tenant_id: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'Tenant ID'})
    region: str = attrs.field(kw_only=True, default=None, metadata={
                              '_aapi_repr_': 'Region'})
    api_key: str = attrs.field(kw_only=True, default=None, metadata={
                                 '_aapi_repr_': 'API Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileOCIVM(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:OCI VM', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:OCI VM'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oci_instances_url: str = attrs.field(kw_only=True, default=None, metadata={
                                             '_aapi_repr_': 'OCI Instances URL'})
    oci_region: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'OCI Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    user_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'User OCID'})
    tenancy_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Tenancy OCID'})
    fingerprint: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Fingerprint'})
    private_key: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Private Key'})
    config_file_path: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Config File Path'})
    profile: str = attrs.field(kw_only=True, default=None, metadata={
                               '_aapi_repr_': 'Profile'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileOCIDataIntegration(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:OCI Data Integration', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:OCI Data Integration'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    oci_data_integration_url: str = attrs.field(
        kw_only=True, default=None, metadata={'_aapi_repr_': 'OCI Data Integration URL'})
    oci_region: str = attrs.field(kw_only=True, default=None, metadata={
                                    '_aapi_repr_': 'OCI Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    user_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'User OCID'})
    tenancy_ocid: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Tenancy OCID'})
    fingerprint: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Fingerprint'})
    private_key: str = attrs.field(kw_only=True, default=None, metadata={
                                   '_aapi_repr_': 'Private Key'})
    config_file_path: str = attrs.field(kw_only=True, default=None, metadata={
                                        '_aapi_repr_': 'Config File Path'})
    profile: str = attrs.field(kw_only=True, default=None, metadata={
                               '_aapi_repr_': 'Profile'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileAwsDataPipeline(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:AWS Data Pipeline', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:AWS Data Pipeline'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    data_pipeline_url: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Data Pipeline URL'})
    aws_region: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Region'})
    authentication: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'Authentication'})
    aws_access_key: str = attrs.field(kw_only=True, default=None, metadata={
                                      '_aapi_repr_': 'AWS Access Key'})
    aws_secret: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'AWS Secret'})
    iam_role: str = attrs.field(kw_only=True, default=None, metadata={
                                  '_aapi_repr_': 'IAM Role'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})


@attrs.define
class ConnectionProfileGCPCloudRun(ConnectionProfile):

    _type: str = attrs.field(init=False, default='ConnectionProfile:GCP Cloud Run', metadata={
                             '_aapi_repr_': 'Type', '_type_aapi_': 'ConnectionProfile:GCP Cloud Run'})
    object_name: str = attrs.field(metadata={'_aapi_name_': True})
    identity_type: str = attrs.field(kw_only=True, default=None, metadata={
                                     '_aapi_repr_': 'Identity Type'})
    cloud_run_url: str = attrs.field(kw_only=True, default=None, metadata={
                                       '_aapi_repr_': 'Cloud Run URL'})
    service_account_key: str = attrs.field(kw_only=True, default=None, metadata={
                                           '_aapi_repr_': 'Service Account Key'})
    connection_timeout: str = attrs.field(kw_only=True, default=None, metadata={
                                          '_aapi_repr_': 'Connection Timeout'})
