import jinja2
import typing
import requests
import attrs

from ctm_python_client.core.comm import resolve_ssl_settings

__all__ = ['generate_ai_plugins_classes']

IF_PLUGINS = ['ADF062021', 'DBX032022', 'NFI042024', 'ODF062024', 'UIP072021', 'ASG032026', 'ABB092025', 'SBT032025', 'VNB032025', 'ZWB072025', 'GBQ102022', 'ODF0420241', 'APP022025', 'GDR052023', 'ZML022023', 'AAP092024', 'AMM082023', 'ODI032024', 'APK032026', 'ZLA112022', 'AQS012023', 'ASF012023', 'FVT032025', 'SIS062026', 'ACS042023', 'ACF082023', 'SEM092026', 'ZSY062022', 'ASQ032024', 'ICS032022', 'CCI012025', 'BAK092023', 'OFC032026', 'ADO112023', 'JEN022024', 'AAI042026', 'PDY092024', 'ABR092025', 'GCR042024', 'ZRM082023', 'AEC082022', 'ADM062025', 'SOP072023', 'OTR052026', 'GDU102023', 'MFL022023', 'MFB062025', 'ZVM062022', 'RMQ082024', 'MPA032026', 'JCP102025', 'GDM082023', 'ABC102026', 'GDQ112023', 'GIT092025', 'AEM072022', 'OIC012027', 'MFW022023', 'ARG092026', 'ABY122023', 'GVM062022', 'DKU052026', 'TAB072023', 'SNC022026', 'VBR062025', 'CCS122026', 'AAR072022', 'ODS052024', 'AHD062022', 'MAT022025', 'GDF032022', 'BEC032025', 'DBT042023', 'NBU032025', 'PBI082024', 'SPA072026', 'SDS122025', 'RDS032026', 'TER102023', 'SIB062025', 'ATR122022', 'ARS112024', 'ASM0220223', 'DSL122024', 'RBK072025', 'GLU062021', 'IMQ042025', 'AST072024', 'ALM012024', 'ASE122026', 'BOO032022', 'SAC102026', 'OAI082026', 'AWX122024', 'ZBA042022', 'DTG022025', 'MBI042022', 'GVA092025', 'ZDX112021', 'VMW102024', 'ZFN032022', 'ADS102024', 'JDE092026', 'SFI122022', 'ADP122022', 'GAP102026', 'GIG072026', 'QLC092022', 'ANS032024', 'LAN012026', 'TDO042024', 'GEA072025', 'KBN062023', 'AMW112024', 'GFU012023', 'CRW122025', 'ADB112022', 'AAT052023', 'COM032023', 'ASB012025', 'ABA092022', 'TDM052022', 'DTG052025', 'VMS032026', 'GCC052024', 'AAF112024', 'DSW122024', 'GDP042022', 'CMR022024', 'RST062023', 'OVM012024', 'ABK042023', 'WKT102026', 'SNF092022', 'GWF092023', 'OFC042026', 'GBA032023', 'ADY122023']


imports_str = '''from aapi import *
import attrs

'''
template_job = jinja2.Template('''
@attrs.define
class {{plugin.class_name}}(AIJob):
    _type = AIJob.type_field('{{plugin.type_field}}')

    {% for p in plugin.mandatory_properties %}
    {{p[0]}} = AIJob.field('{{p[1]}}')
    {%endfor%}

    {% for p in plugin.optional_properties %}
    {{p[0]}} = AIJob.field_optional('{{p[1]}}', default='{{p[2]}}')
    {%endfor%}    
    ''')

template_cp = jinja2.Template('''
@attrs.define
class {{plugin.class_name}}(AIConnectionProfile):
    _type = AIConnectionProfile.type_field('{{plugin.type_field}}')

    {% for p in plugin.mandatory_properties %}
    {{p[0]}} = AIConnectionProfile.field('{{p[1]}}')
    {%endfor%}

    {% for p in plugin.optional_properties %}
    {{p[0]}} = AIConnectionProfile.field_optional('{{p[1]}}', default='{{p[2]}}')
    {%endfor%}    
    ''')


@attrs.define
class Plugin:
    job_name: str
    cp_name: str
    job_definition: typing.Dict[str, str]
    cp_definition: typing.Dict[str, str]

    plugin_type: str


@attrs.define
class AIPluginCustomDefinition:
    class_name: str
    type_field: str

    mandatory_properties: typing.List[typing.Tuple[str]]
    optional_properties: typing.List[typing.Tuple[str]]
    comments: typing.List[str]


def normalize_default(default):
    if not isinstance(default, str) or '\n' not in default:
        return default
    without_trailing_newlines = default.rstrip('\n')
    if '\n' not in without_trailing_newlines and without_trailing_newlines.strip():
        return without_trailing_newlines
    return ''


def create_ai_custom_definitions(ai_plugin: Plugin) -> typing.Tuple[AIPluginCustomDefinition, AIPluginCustomDefinition]:
    plugin_name = ai_plugin.job_name.split(':')[-1]
    plugin_cp_name = ai_plugin.cp_name.split(':')[-1]
    job = {
        'class_name': 'AIJob'+plugin_name.capitalize().replace(" ", ""),
        'type_field': plugin_name,
        'mandatory_properties': [],
        'optional_properties': [],

        'comments': [f'Auto generated class for {plugin_name}']
    }
    cp = {
        'class_name': 'ConnectionProfileAI'+plugin_cp_name.capitalize().replace(" ", ""),
        'type_field': plugin_cp_name,
        'mandatory_properties': [],
        'optional_properties': [],
        'comments': [f'Auto generated class for {plugin_cp_name}']
    }

    for k, v in ai_plugin.job_definition.items():
        if not k.startswith('AI-'):
            continue

        if k == 'AI-Connection Profile':
            continue

        domain_name = v.get('DomainName')
        if domain_name in ai_plugin.job_definition['Defaults']:
            default = normalize_default(ai_plugin.job_definition['Defaults'][domain_name])

            job['optional_properties'].append((
                domain_name.split(r'%%UCM-')[1].lower(),
                k.split('AI-')[1],
                default
            ))
        else:
            job['mandatory_properties'].append((
                domain_name.split(r'%%UCM-')[1].lower(),
                k.split('AI-')[1],
                None
            ))

    for k, v in ai_plugin.cp_definition.items():
        if not k.startswith('AI-'):
            continue

        if k in ['AI-Run As', 'AI-RunAs-Pass']:
            continue

        domain_name = v.get('DomainName')
        if domain_name in ai_plugin.cp_definition['Defaults']:
            default = normalize_default(ai_plugin.cp_definition['Defaults'][domain_name])

            cp['optional_properties'].append((
                domain_name.lower(),
                k.split('AI-')[1],
                default
            ))
        else:
            cp['mandatory_properties'].append((
                domain_name.lower(),
                k.split('AI-')[1],
                None
            ))

    return (AIPluginCustomDefinition(**job), AIPluginCustomDefinition(**cp))


def get_all_plugins_versions_from_url(url: str, verify: typing.Union[bool, str] = False) -> typing.Dict[str, str]:
    r = requests.get(url=url, verify=verify)

    return r.json()


def parse_plugin(url, verify: typing.Union[bool, str] = False):
    r = requests.get(url, verify=verify)
    plugin = {}

    for k, v in r.json().items():
        if k.startswith('Job:'):
            plugin["job_name"] = k
            plugin["job_definition"] = v
            continue

        if k.startswith('ConnectionProfile:'):
            plugin["cp_name"] = k
            plugin["cp_definition"] = v
            continue

    if 'Aliases' in r.json():
        plugin['plugin_type'] = 'AI'
    else:
        plugin['plugin_type'] = 'IF'

    return Plugin(**plugin)
    # return plugin


def get_all_plugins(host: str, port: str = '8443', exlude_list=[],
                    verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None):
    verify_ssl, ssl_ca_cert = resolve_ssl_settings(verify_ssl, ssl_ca_cert)
    verify = (ssl_ca_cert or True) if verify_ssl else False

    versions = get_all_plugins_versions_from_url(
        f'https://{host}:{port}/automation-api/ai-repo/deployed_plugins.json', verify=verify)

    res = []
    for plugin, version in versions.items():
        if plugin in exlude_list:
            continue

        url = f'https://{host}:{port}/automation-api/ai-repo/{plugin}/v{version}/descriptorDictionary{plugin}.json'

        res.append(parse_plugin(url, verify=verify))

    return res


def create_class_code(plugin_definitions):
    job_str = template_job.render(plugin=plugin_definitions[0])
    cp_str = template_cp.render(plugin=plugin_definitions[1])

    return (job_str, cp_str)


def generate_ai_plugins_classes(host: str = 'localhost', port: str = '8443', output_file: str = 'generated.py',
                                verify_ssl: typing.Optional[bool] = None, ssl_ca_cert: typing.Optional[str] = None):
    plugins = get_all_plugins(host=host, port=port, exlude_list=IF_PLUGINS,
                              verify_ssl=verify_ssl, ssl_ca_cert=ssl_ca_cert)
    definitions = [create_ai_custom_definitions(plugin) for plugin in plugins]
    with open(output_file, 'w') as f:
        f.write(imports_str)

        for definition in definitions:
            def_str = create_class_code(definition)
            f.write(f'''

# Auto generated code for AI Plugin {definition[0].type_field}
            ''')
            f.write(def_str[0])  # JOB
            f.write(def_str[1])  # Connection Profile
