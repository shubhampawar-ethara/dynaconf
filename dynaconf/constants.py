from __future__ import annotations
INI_EXTENSIONS = ('.ini', '.conf', '.properties')
TOML_EXTENSIONS = ('.toml', '.tml')
YAML_EXTENSIONS = ('.yaml', '.yml')
JSON_EXTENSIONS = ('.json',)
ALL_EXTENSIONS = INI_EXTENSIONS + TOML_EXTENSIONS + YAML_EXTENSIONS + JSON_EXTENSIONS
EXTERNAL_LOADERS = {'ENV': 'dynaconf.loaders.env_loader', 'VAULT': 'dynaconf.loaders.vault_loader', 'REDIS': 'dynaconf.loaders.redis_loader'}
DJANGO_PATCH = '\n# HERE STARTS DYNACONF EXTENSION LOAD (Keep at the very bottom of settings.py)\n# Read more at https://www.dynaconf.com/django/\nimport dynaconf  # noqa\nsettings = dynaconf.DjangoDynaconf(__name__)  # noqa\n# HERE ENDS DYNACONF EXTENSION LOAD (No more code below this line)\n '
INSTANCE_TEMPLATE = '\nfrom dynaconf import Dynaconf\n\nsettings = Dynaconf(\n    envvar_prefix="DYNACONF",\n    settings_files={settings_files},\n)\n\n# `envvar_prefix` = export envvars with `export DYNACONF_FOO=bar`.\n# `settings_files` = Load these files in the order.\n'
EXTS = ('py', 'toml', 'tml', 'yaml', 'yml', 'ini', 'conf', 'properties', 'json')
DEFAULT_SETTINGS_FILES = [f'settings.{ext}' for ext in EXTS] + [f'.secrets.{ext}' for ext in EXTS]