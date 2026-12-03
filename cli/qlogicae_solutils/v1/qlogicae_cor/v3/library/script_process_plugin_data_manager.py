__all__ = (
    "ScriptProcessPluginDataManager",
)

_ImportManager = None
_ScriptProcessPluginDataManager = None

_sys = None


def _allocate():
    global _allocate
    global _ScriptProcessPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __ScriptProcessPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "script_process"
            })

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _sys
                global _platform

                _ImportManager = (
                    ImportManager()
                )

                _sys = (
                    _ImportManager().read_singleton().import_module(
                        path="sys",
                    )
                )

            return True

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "selected_script_process_type": (
                                "subprocess"
                            ),
                            "is_output_clearable": (
                                False
                            ),
                            "is_output_hidden": (
                                False
                            ),
                            "is_terminal_connection_enabled": (
                                _sys().stdout.isatty()
                            ),
                        },
                        "valid_script_process_types": {
                            "shell",
                            "subprocess",
                        },
                    }
                })
            )

        def read_is_terminal_connection_enabled(self):
            return (
                self.read_one_data(
                    ("options", "is_terminal_connection_enabled",),
                ) or _sys.stdout.isatty()
            )

        def write_is_terminal_connection_enabled(self, value):
            return (
                self.write_one_data(
                    ("options", "is_terminal_connection_enabled",),
                    value
                )
            )

        def read_is_output_clearable(self):
            return (
                self.read_one_data(
                    ("options", "is_output_clearable",),
                )
            )

        def write_is_output_clearable(self, value):
            return (
                self.write_one_data(
                    ("options", "is_output_clearable",),
                    value,
                )
            )

        def read_is_output_hidden(self):
            return (
                self.read_one_data(
                    ("options", "is_output_hidden",),
                )
            )

        def write_is_output_hidden(self, value):
            return (
                self.write_one_data(
                    ("options", "is_output_hidden",),
                    value,
                )
            )

        def read_selected_script_process_type(self):
            return (
                self.read_one_data(
                    ("options", "selected_script_process_type",),
                ) or "subprocess"
            )

        def read_valid_script_process_types(self):
            return (
                self.read_one_data(
                    ("valid_script_process_types",),
                ) or {
                    "shell",
                    "subprocess",
                }
            )

        def write_selected_script_process_type(self, value):
            return (
                self.write_one_data(
                    ("options", "selected_script_process_type",),
                    value,
                )
            )


    _ScriptProcessPluginDataManager = __ScriptProcessPluginDataManager
    _allocate = lambda: None


def ScriptProcessPluginDataManager():
    if _ScriptProcessPluginDataManager is None:
        _allocate()

    return _ScriptProcessPluginDataManager
