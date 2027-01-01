__all__ = (
    "WorkflowCommandPluginDataManager",
)

_ImportManager = None
_WorkflowCommandPluginDataManager = None

_WorkflowCommandManager = None


def _allocate():
    global _allocate
    global _WorkflowCommandPluginDataManager

    from qlogicae_cor.v3.library.abstract_plugin_data_manager import (
        AbstractPluginDataManager,
    )

    class __WorkflowCommandPluginDataManager(AbstractPluginDataManager()):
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

                global _WorkflowCommandManager

                _ImportManager = (
                    ImportManager()
                )
                _WorkflowCommandManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.workflow_command_manager",
                            member="WorkflowCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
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
                                },
                                {
                                    "args": (
                                        "--macros",
                                        "-m"
                                    ),
                                    "kwargs": {
                                        "dest": "macros",
                                        "help": "Workflow macros.",
                                        "required": False,
                                        "default": (),
                                        "type": lambda value: value.split("=", 1),
                                        "nargs": "+",
                                    }
                                },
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


    _WorkflowCommandPluginDataManager = __WorkflowCommandPluginDataManager
    _allocate = lambda: None


def WorkflowCommandPluginDataManager():
    if _WorkflowCommandPluginDataManager is None:
        _allocate()

    return _WorkflowCommandPluginDataManager



