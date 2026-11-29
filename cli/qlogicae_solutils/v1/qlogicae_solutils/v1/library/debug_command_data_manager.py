__all__ = (
    "DebugCommandDataManager",
)

_DebugCommandDataManager = None
_ExternalDependencyManager = None

_ValueCacheStorageManager = None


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
            global _ValueCacheStorageManager

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _ValueCacheStorageManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.value_cache_storage_manager",
                            member="ValueCacheStorageManager",
                            is_member_callable=True,
                        )
                )

            return True

        def run_debug_view_value_cache_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            result = True
            key_path = (
                (getattr(arguments, "key_path", tuple())
                if not isinstance(arguments, tuple)
                else arguments.get("key_path", tuple())) or tuple()
            )
            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )

            if key_path:
                result = (
                    value_cache_storage_manager
                        .display_one_data(
                            key_path=key_path
                        )
                )

            else:
                result = (
                    value_cache_storage_manager
                        .display_all_data()
                )

            return result

        def setup_plugin_data(self):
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
                                                        self.run_debug_view_value_cache_command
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
