__all__ = (
    "PlaceholderPluginDataManager",
)

_PlaceholderPluginDataManager = None


def _allocate():
    global _allocate
    global _PlaceholderPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __PlaceholderPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "placeholder"
            })

        @AbstractPluginDataManager().apply_method_decorator()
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

        @AbstractPluginDataManager().apply_method_decorator()
        def read_none(self):
            value = (
                self.read_one_data(
                    ("none",),
                ) or "None"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_not_a_number(self):
            value = (
                self.read_one_data(
                    ("not_a_number",),
                ) or "NaN"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_redacted(self):
            value = (
                self.read_one_data(
                    ("redacted",),
                ) or "REDACTED"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_expunged(self):
            value = (
                self.read_one_data(
                    ("expunged",),
                ) or "EXPUNGED"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_censored(self):
            value = (
                self.read_one_data(
                    ("censored",),
                ) or "CENSORED"
            )
            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_none(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("none",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_not_a_number(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("not_a_number",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_redacted(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("redacted",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_expunged(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("expunged",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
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
