__all__ = (
    "AboutCommandPluginDataManager",
)

_AboutCommandPluginDataManager = None
_ImportManager = None

_AboutCommandManager = None


def _allocate():
    global _allocate
    global _AboutCommandPluginDataManager

    from qlogicae_cor.v3.library.abstract_plugin_data_manager import (
        AbstractPluginDataManager,
    )

    class __AboutCommandPluginDataManager(AbstractPluginDataManager()):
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

                global _AboutCommandManager

                _ImportManager = (
                    ImportManager()
                )
                _AboutCommandManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.about_command_manager",
                            member="AboutCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            about_command_manager = (
                _AboutCommandManager()
                    .read_singleton()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
"parser_options": {
    "commands": [
        {
            "name": "about",
            "args": (),
            "kwargs": { "help": "Manage application operations.", },
            "subcommands": [
                {
                    "name": "show",
                    "args": (),
                    "kwargs": { "help": "Display operations.", },
                    "subcommands": [
                        {
                            "name": "properties",
                            "args": (),
                            "kwargs": {
"help": "Display one or more application property values.",
                            },
                            "command_handler": (
                                about_command_manager
                                    .run_about_show_properties_command
                            ),
                            "arguments": [
                                {
                                    "args": (
                                        "--names",
                                        "-n"
                                    ),
                                    "kwargs": {
                                        "dest": "names",
                                        "help": "Property names.",
                                        "required": False,
                                        "default": (),
                                        "type": str,
                                        "nargs": "+",
                                    }
                                },
                            ]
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


    _AboutCommandPluginDataManager = __AboutCommandPluginDataManager
    _allocate = lambda: None


def AboutCommandPluginDataManager():
    if _AboutCommandPluginDataManager is None:
        _allocate()

    return _AboutCommandPluginDataManager



