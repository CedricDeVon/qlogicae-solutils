__all__ = (
    "JsonIoPluginDataManager",
)

_JsonIoPluginDataManager = None


def _allocate():
    global _allocate
    global _JsonIoPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __JsonIoPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "json"
            })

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

        def read_options(self):
            return (
                self.read_one_data(
                    ("options"),
                ) or {}
            )

        def write_options(self, value):
            return (
                self.write_one_data(
                    ("options",),
                    value
                )
            )

        def read_option(self, key):
            return (
                self.read_one_data(
                    ("options", key,),
                ) or ""
            )

        def write_option(self, key, value):
            return (
                self.write_one_data(
                    ("options", key,),
                    value
                )
            )

        def read_valid_file_extensions(self):
            return (
                self.read_one_data(
                    ("options", "valid_file_extensions",),
                ) or {".json",}
            )

        def read_is_ascii_format_enabled(self):
            return (
                self.read_one_data(
                    ("options", "is_ascii_format_enabled",),
                ) or False
            )

        def read_indent_count(self):
            return (
                self.read_one_data(
                    ("options", "indent_count",),
                ) or 4
            )

        def read_is_key_sortable(self):
            return (
                self.read_one_data(
                    ("options", "is_key_sortable",),
                ) or False
            )


    _JsonIoPluginDataManager = __JsonIoPluginDataManager
    _allocate = lambda: None


def JsonIoPluginDataManager():
    if _JsonIoPluginDataManager is None:
        _allocate()

    return _JsonIoPluginDataManager
