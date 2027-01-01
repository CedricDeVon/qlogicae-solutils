__all__ = (
    "WorkspaceCommandPluginDataManager",
)

_ImportManager = None
_WorkspaceCommandPluginDataManager = None

_WorkspaceCommandManager = None


def _allocate():
    global _allocate
    global _WorkspaceCommandPluginDataManager

    from qlogicae_cor.v3.library.abstract_plugin_data_manager import (
        AbstractPluginDataManager,
    )

    class __WorkspaceCommandPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()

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

                global _WorkspaceCommandManager

                _ImportManager = (
                    ImportManager()
                )
                _WorkspaceCommandManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.workspace_command_manager",
                            member="WorkspaceCommandManager",
                            is_member_callable=True,
                        )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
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
                            "name": "boilerplates",
                            "args": (),
                            "kwargs": { "help": "Apply boilerplates.", },
                            "command_handler": (
                                workspace_command_manager
                                    .run_workspace_setup_boilerplate_command
                            ),
                            "arguments": [
                                {
                                    "args": (
                                        "--targets",
                                        "-t"
                                    ),
                                    "kwargs": {
                                        "dest": "targets",
                                        "help": "Boilerplate targets.",
                                        "required": True,
                                        "default": (),
                                        "type": str,
                                        "nargs": "+",
                                    }
                                },
                            ]
                        },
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
                            "name": "boilerplates",
                            "args": (),
                            "kwargs": { "help": "Show list of boilerplates.", },
                            "command_handler": (
                                workspace_command_manager
                                    .run_workspace_show_boilerplates_command
                            ),
                        },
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


    _WorkspaceCommandPluginDataManager = __WorkspaceCommandPluginDataManager
    _allocate = lambda: None


def WorkspaceCommandPluginDataManager():
    if _WorkspaceCommandPluginDataManager is None:
        _allocate()

    return _WorkspaceCommandPluginDataManager



