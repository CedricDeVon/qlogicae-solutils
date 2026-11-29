__all__ = (
    "AboutCommandDataManager",
)

_AboutCommandDataManager = None
_ExternalDependencyManager = None

_BuildDataManager = None


def _allocate():
    global _allocate
    global _AboutCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )

    class __AboutCommandDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

            self.construct()

        def construct(self):
            global _ExternalDependencyManager   
            global _BuildDataManager

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _BuildDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.build_data_manager",
                            member="BuildDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        def run_about_show_property_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise ValueError("'arguments' must be defined")

            result = True
            names = (
                (getattr(arguments, "names", tuple())
                if not isinstance(arguments, tuple)
                else arguments.get("names", tuple())) or tuple()
            )

            build_data_manager = (
                _BuildDataManager()
                    .read_singleton()
            )
            for name in names:
                if not name:
                    continue

                print(
                    build_data_manager.read_one_data(
                        (name,)
                    )
                )

            return result

        def setup_plugin_data(self):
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
                                                    "name": "property",
                                                    "args": (),
                                                    "kwargs": { "help": "Display application property value.", },
                                                    "command_handler": (
                                                        self.run_about_show_property_command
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
