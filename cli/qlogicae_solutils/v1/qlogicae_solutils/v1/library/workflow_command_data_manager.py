__all__ = (
    "WorkflowCommandDataManager",
)

_ExternalDependencyManager = None
_WorkflowCommandDataManager = None

_WorkflowManager = None
_WorkflowDataManager = None


def _allocate():
    global _allocate
    global _WorkflowCommandDataManager

    from qlogicae_cor.v3.library.base_data_manager import (
        BaseDataManager
    )

    class __WorkflowCommandDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "command"
            })

            self.construct()

        def construct(self):
            global _ExternalDependencyManager   
            global _WorkflowDataManager

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _WorkflowManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.workflow_manager",
                            member="WorkflowManager",
                            is_member_callable=True,
                        )
                )
                _WorkflowDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.workflow_data_manager",
                            member="WorkflowDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        def run_workflow_show_selections_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            workflow_data_manager = (
                _WorkflowDataManager()
                    .read_singleton()
            )

            selections = (
                workflow_data_manager
                    .read_selection()
            )
            for selection in selections:
                if not selection:
                    continue

                print(selection)

            return True

        def run_workflow_run_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            targets = (
                (getattr(arguments, "targets", tuple())
                if not isinstance(arguments, tuple)
                else arguments.get("targets", tuple())) or tuple()
            )
            if not targets:
                return True

            workflow_manager = (
                _WorkflowManager()
                    .read_singleton()
            )

            result = True
            result = (
                workflow_manager.run_workflows({
                    "targets": targets
                })
            )

            return result

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "parser_options": {
                            "commands": [
                                {
                                    "name": "workflow",
                                    "args": (),
                                    "kwargs": { "help": "Manage workflow operations.", },
                                    "subcommands": [
                                        {
                                            "name": "run",
                                            "args": (),
                                            "kwargs": { "help": "Run operations.", },
                                            "command_handler": (
                                                self.run_workflow_run_command
                                            ),
                                            "arguments": [
                                                {
                                                    "args": (
                                                        "--selections",
                                                        "-s"
                                                    ),
                                                    "kwargs": {
                                                        "dest": "selections",
                                                        "help": "Workflow selections.",
                                                        "required": True,
                                                        "default": (),
                                                        "type": str,
                                                        "nargs": "+",
                                                    }
                                                }
                                            ],
                                        },
                                        {
                                            "name": "show",
                                            "args": (),
                                            "kwargs": { "help": "Display operations.", },
                                            "subcommands": [
                                                {
                                                    "name": "selections",
                                                    "args": (),
                                                    "kwargs": { "help": "Show workflow selections.", },
                                                    "command_handler": (
                                                        self.run_workflow_show_selections_command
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
