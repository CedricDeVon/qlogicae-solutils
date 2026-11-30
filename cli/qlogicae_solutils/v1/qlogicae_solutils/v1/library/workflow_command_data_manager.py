__all__ = (
    "WorkflowCommandDataManager",
)

_ExternalDependencyManager = None
_WorkflowCommandDataManager = None

_WorkflowCommandManager = None


def _allocate():
    global _allocate
    global _WorkflowCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )
    from qlogicae_cor.v3.library.method_wrapper_manager import (
        MethodWrapperManager
    )

    class __WorkflowCommandDataManager(BaseDataManager()):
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

                global _WorkflowCommandManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _WorkflowCommandManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.workflow_command_manager",
                            member="WorkflowCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        @MethodWrapperManager().standard_method_wrapper
        def setup_plugin_data(self):
            workflow_command_manager = (
                _WorkflowCommandManager()
                    .read_singleton()
            )

            return (
                self.base_setup_plugin_data({
                    "data": {
                        "parser_options": {
                            "commands": [
                                {
                                    "name": "workflow",
                                    "kwargs": { "help": "Manage workflow operations.", },
                                    "subcommands": [
                                        {
                                            "name": "run",
                                            "kwargs": { "help": "Run operations.", },
                                            "subcommands": [
                                                {
                                                    "name": "selections",
                                                    "kwargs": { "help": "Show workflow selections.", },
                                                    "command_handler": (
                                                        workflow_command_manager
                                                            .run_workflow_run_selections_command
                                                    ),
                                                    "arguments": [
                                                        {
                                                            "args": (
                                                                "--targets",
                                                                "-t"
                                                            ),
                                                            "kwargs": {
                                                                "dest": "targets",
                                                                "help": "Workflow selections.",
                                                                "required": True,
                                                                "default": (),
                                                                "type": str,
                                                                "nargs": "+",
                                                            }
                                                        }
                                                    ],
                                                },
                                            ],                                            
                                        },
                                        {
                                            "name": "show",
                                            "kwargs": { "help": "Display operations.", },
                                            "subcommands": [
                                                {
                                                    "name": "selections",
                                                    "kwargs": { "help": "Show workflow selections.", },
                                                    "command_handler": (
                                                        workflow_command_manager
                                                            .run_workflow_show_selections_command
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


    _WorkflowCommandDataManager = __WorkflowCommandDataManager
    _allocate = lambda: None


def WorkflowCommandDataManager():
    if _WorkflowCommandDataManager is None:
        _allocate()

    return _WorkflowCommandDataManager
