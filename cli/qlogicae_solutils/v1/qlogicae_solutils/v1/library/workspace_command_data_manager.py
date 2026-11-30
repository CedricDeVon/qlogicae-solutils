__all__ = (
    "WorkspaceCommandDataManager",
)

_ExternalDependencyManager = None
_WorkspaceCommandDataManager = None

_WorkspaceCommandManager = None


def _allocate():
    global _allocate
    global _WorkspaceCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )

    class __WorkspaceCommandDataManager(BaseDataManager()):
        __slots__ = (
            "_template_targets",
        )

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

                global _WorkspaceCommandManager
                
                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _WorkspaceCommandManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.workspace_command_manager",
                            member="WorkspaceCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        def setup_plugin_data(self):
            workspace_command_manager = (
                _WorkspaceCommandManager()
                    .read_singleton()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
                        "parser_options": {
                            "commands": [
                                {
                                    "name": "workspace",
                                    "args": (),
                                    "kwargs": { "help": "Manage workspace operations.", },
                                    "subcommands": [
                                        {
                                            "name": "apply",
                                            "args": (),
                                            "kwargs": { "help": "Apply operations.", },
                                            "subcommands": [
                                                {
                                                    "name": "templates",
                                                    "args": (),
                                                    "kwargs": { "help": "Apply templates.", },
                                                    "command_handler": (
                                                        workspace_command_manager
                                                            .run_workspace_setup_template_command
                                                    ),
                                                    "arguments": [
                                                        {
                                                            "args": (
                                                                "--targets",
                                                                "-t"
                                                            ),
                                                            "kwargs": {
                                                                "dest": "targets",
                                                                "help": "Template targets.",
                                                                "required": True,
                                                                "default": (),
                                                                "type": str,
                                                                "nargs": "+",
                                                            }
                                                        },
                                                    ]
                                                },
                                            ],
                                        },
                                        {
                                            "name": "show",
                                            "args": (),
                                            "kwargs": { "help": "Display operations.", },
                                            "subcommands": [
                                                {
                                                    "name": "templates",
                                                    "args": (),
                                                    "kwargs": { "help": "Show list of templates.", },
                                                    "command_handler": (
                                                        workspace_command_manager
                                                            .run_workspace_show_templates_command
                                                    ),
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


    _WorkspaceCommandDataManager = __WorkspaceCommandDataManager
    _allocate = lambda: None


def WorkspaceCommandDataManager():
    if _WorkspaceCommandDataManager is None:
        _allocate()

    return _WorkspaceCommandDataManager
