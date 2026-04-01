import csv
import json
import sys
import warnings
from pathlib import Path
import dynaconf.vendor.ruamel.yaml as yaml
from dynaconf.vendor.box.exceptions import BoxError, BoxWarning
from dynaconf.vendor import tomllib as toml
BOX_PARAMETERS = ('default_box', 'default_box_attr', 'conversion_box', 'frozen_box', 'camel_killer_box', 'box_safe_prefix', 'box_duplicates', 'ordered_box', 'default_box_none_transform', 'box_dots', 'modify_tuples_box', 'box_intact_types', 'box_recast')

def _exists(filename, create=False):
    pass

def _to_json(obj, filename=None, encoding='utf-8', errors='strict', **json_kwargs):
    pass

def _from_json(json_string=None, filename=None, encoding='utf-8', errors='strict', multiline=False, **kwargs):
    pass

def _to_yaml(obj, filename=None, default_flow_style=False, encoding='utf-8', errors='strict', **yaml_kwargs):
    pass

def _from_yaml(yaml_string=None, filename=None, encoding='utf-8', errors='strict', **kwargs):
    pass

def _to_toml(obj, filename=None, encoding='utf-8', errors='strict'):
    pass

def _from_toml(toml_string=None, filename=None, encoding='utf-8', errors='strict'):
    pass

def _to_csv(box_list, filename, encoding='utf-8', errors='strict'):
    pass

def _from_csv(filename, encoding='utf-8', errors='strict'):
    pass