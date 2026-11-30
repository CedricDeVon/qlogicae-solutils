__all__ = (
    "DebugCommandDataManager",
)

_DebugCommandDataManager = None
_ExternalDependencyManager = None

_DebugCommandManager = None


def _allocate():
    global _allocate
    global _DebugCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )

    class __DebugCommandDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

            self.construct()

        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )

                global _DebugCommandManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _DebugCommandManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.debug_command_manager",
                            member="DebugCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        def setup_plugin_data(self):
            debug_command_manager = (
                _DebugCommandManager()
                    .read_singleton()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
                        "parser_options": {
                            "commands": [
                                {
                                    "name": "debug",
                                    "args": (),
                                    "kwargs": { "help": "Manage debug operations.", },
                                    "subcommands": [
                                        {
                                            "name": "view",
                                            "args": (),
                                            "kwargs": { "help": "Display operations.", },
                                            "subcommands": [
                                                {
                                                    "name": "value-cache",
                                                    "args": (),
                                                    "kwargs": { "help": "Display value cache database values.", },
                                                    "command_handler": (
                                                        debug_command_manager
                                                            .run_debug_view_value_cache_command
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


    _DebugCommandDataManager = __DebugCommandDataManager
    _allocate = lambda: None


def DebugCommandDataManager():
    if _DebugCommandDataManager is None:
        _allocate()

    return _DebugCommandDataManager
