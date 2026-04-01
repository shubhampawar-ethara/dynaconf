from dynaconf.vendor.box.box import Box

class SBox(Box):
    """
    ShorthandBox (SBox) allows for
    property access of `dict` `json` and `yaml`
    """
    _protected_keys = dir({}) + ['to_dict', 'to_json', 'to_yaml', 'json', 'yaml', 'from_yaml', 'from_json', 'dict', 'toml', 'from_toml', 'to_toml']

    @property
    def dict(self):
        pass

    @property
    def json(self):
        pass

    @property
    def yaml(self):
        pass

    @property
    def toml(self):
        pass

    def __repr__(self):
        return '<ShorthandBox: {0}>'.format(str(self.to_dict()))

    def copy(self):
        pass

    def __copy__(self):
        return SBox(super(SBox, self).copy())