__all__ = (
    "AboutCommandDataManager",
)

_AboutCommandDataManager = None
_ExternalDependencyManager = None

_AboutCommandManager = None


def _allocate():
    global _allocate
    global _AboutCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )
    from qlogicae_cor.v3.library.method_wrapper_manager import (
        MethodWrapperManager
    )

    class __AboutCommandDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

            self.construct()

        @MethodWrapperManager().standard_method_wrapper
        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )

                global _AboutCommandManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _AboutCommandManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.about_command_manager",
                            member="AboutCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        @MethodWrapperManager().standard_method_wrapper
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
                                                    "kwargs": { "help": "Display one or more application property values.", },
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


    _AboutCommandDataManager = __AboutCommandDataManager
    _allocate = lambda: None


def AboutCommandDataManager():
    if _AboutCommandDataManager is None:
        _allocate()

    return _AboutCommandDataManager
