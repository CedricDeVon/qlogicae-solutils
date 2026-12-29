__all__ = (
    "JsonIoPluginDataManager",
)

_JsonIoPluginDataManager = None


def _allocate():
    global _allocate
    global _JsonIoPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __JsonIoPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "json"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "valid_file_extensions": {".json",},
                        "options": {
                            "is_ascii_format_enabled": False,
                            "indent_count": 4,
                            "is_key_sortable": False,
                        },
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_options(self):
            value = (
                self.read_one_data(
                    ("options"),
                ) or {}
            )
            self.throw_if_invalid_instance(
                value, (dict)
            )

            return value


        @AbstractPluginDataManager().apply_method_decorator()
        def read_option(self, key):
            self.throw_if_invalid_instance(
                key, (str)
            )

            value = (
                self.read_one_data(
                    ("options", key,),
                ) or ""
            )
            self.throw_if_invalid_instance(
                value, (str)
            )

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_valid_file_extensions(self):
            value = (
                self.read_one_data(
                    ("options", "valid_file_extensions",),
                ) or {".json",}
            )
            self.throw_if_invalid_instance(
                value, (dict)
            )

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_is_ascii_format_enabled(self):
            value = (
                self.read_one_data(
                    ("options", "is_ascii_format_enabled",),
                ) or False
            )
            self.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_indent_count(self):
            value = (
                self.read_one_data(
                    ("options", "indent_count",),
                ) or 4
            )
            self.throw_if_invalid_instance(
                value, (int)
            )

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_is_key_sortable(self):
            value = (
                self.read_one_data(
                    ("options", "is_key_sortable",),
                ) or False
            )
            self.throw_if_invalid_instance(
                value, (bool)
            )

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_option(self, key, value):
            self.throw_if_invalid_instance(
                key, (str)
            )
            
            return (
                self.write_one_data(
                    ("options", key,),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_options(self, value):
            return (
                self.write_one_data(
                    ("options",),
                    value
                )
            )


    _JsonIoPluginDataManager = __JsonIoPluginDataManager
    _allocate = lambda: None


def JsonIoPluginDataManager():
    if _JsonIoPluginDataManager is None:
        _allocate()

    return _JsonIoPluginDataManager
