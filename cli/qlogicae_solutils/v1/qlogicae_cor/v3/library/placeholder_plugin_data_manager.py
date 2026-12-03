__all__ = (
    "PlaceholderPluginDataManager",
)

_PlaceholderPluginDataManager = None


def _allocate():
    global _allocate
    global _PlaceholderPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __PlaceholderPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "placeholder"
            })

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "none": "None",
                        "not_a_number": "NaN",
                        "redacted": "REDACTED",
                        "expunged": "EXPUNGED",
                        "censored": "CENSORED",
                    }
                })
            )

        def read_none(self):
            value = (
                self.read_one_data(
                    ("none",),
                ) or "None"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        def read_not_a_number(self):
            value = (
                self.read_one_data(
                    ("not_a_number",),
                ) or "NaN"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        def read_redacted(self):
            value = (
                self.read_one_data(
                    ("redacted",),
                ) or "REDACTED"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        def read_expunged(self):
            value = (
                self.read_one_data(
                    ("expunged",),
                ) or "EXPUNGED"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        def read_censored(self):
            value = (
                self.read_one_data(
                    ("censored",),
                ) or "CENSORED"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        def write_none(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("none",),
                    value
                )
            )

        def write_not_a_number(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("not_a_number",),
                    value
                )
            )

        def write_redacted(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("redacted",),
                    value
                )
            )

        def write_expunged(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("expunged",),
                    value
                )
            )

        def write_censored(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("censored",),
                    value
                )
            )


    _PlaceholderPluginDataManager = __PlaceholderPluginDataManager
    _allocate = lambda: None


def PlaceholderPluginDataManager():
    if _PlaceholderPluginDataManager is None:
        _allocate()

    return _PlaceholderPluginDataManager
