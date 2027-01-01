__all__ = (
    "DatabaseCommandPluginDataManager",
)

_DatabaseCommandPluginDataManager = None
_ImportManager = None

_DatabaseCommandManager = None


def _allocate():
    global _allocate
    global _DatabaseCommandPluginDataManager

    from qlogicae_cor.v3.library.abstract_plugin_data_manager import (
        AbstractPluginDataManager,
    )

    class __DatabaseCommandPluginDataManager(AbstractPluginDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from qlogicae_cor.v3.library.import_manager import (
                    ImportManager,
                )

                global _DatabaseCommandManager

                _ImportManager = (
                    ImportManager()
                )
                _DatabaseCommandManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.database_command_manager",
                            member="DatabaseCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            database_command_manager = (
                _DatabaseCommandManager()
                    .read_singleton()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
"parser_options": {
    "commands": [
        {
            "name": "database",
            "args": (),
            "kwargs": { "help": "Manage database operations.", },
            "subcommands": [
                {
                    "name": "view",
                    "args": (),
                    "kwargs": { "help": "Display operations.", },
                    "subcommands": [
                        {
                            "name": "value-cache",
                            "args": (),
                            "kwargs": {
                                "help": "Display value cache database values.",
                            },
                            "command_handler": (
                                database_command_manager
                                    .run_database_view_value_cache_command
                            ),
                            "arguments": [
                                {
                                    "args": (
                                        "--key-path",
                                        "-kp"
                                    ),
                                    "kwargs": {
                                        "dest": "key_path",
                                        "help": "Value cache database key path.",
                                        "default": (),
                                        "type": str,
                                        "nargs": "+",
                                    }
                                }
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
                    }
                })
            )


    _DatabaseCommandPluginDataManager = __DatabaseCommandPluginDataManager
    _allocate = lambda: None


def DatabaseCommandPluginDataManager():
    if _DatabaseCommandPluginDataManager is None:
        _allocate()

    return _DatabaseCommandPluginDataManager



