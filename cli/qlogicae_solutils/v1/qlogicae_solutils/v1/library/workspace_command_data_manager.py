__all__ = (
    "WorkspaceCommandDataManager",
)

_ExternalDependencyManager = None
_WorkspaceCommandDataManager = None

_WorkflowManager = None
_WorkflowDataManager = None
_FilesystemTreeManager = None
_FilesystemNavigationDataManager = None
_FileEntityFilesystemTreeSetupOptions = None
_FolderEntityFilesystemTreeSetupOptions = None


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

                global _WorkflowDataManager
                global _FilesystemTreeManager
                global _FilesystemNavigationDataManager
                global _FileEntityFilesystemTreeSetupOptions
                global _FolderEntityFilesystemTreeSetupOptions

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
                _FilesystemNavigationDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_navigation_data_manager",
                            member="FilesystemNavigationDataManager",
                            is_member_callable=True,
                        )
                )
                _FilesystemTreeManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_tree_manager",
                            member="FilesystemTreeManager",
                            is_member_callable=True,
                        )
                )
                _FileEntityFilesystemTreeSetupOptions = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.file_entity_filesystem_tree_setup_options",
                            member="FileEntityFilesystemTreeSetupOptions",
                            is_member_callable=True,
                        )
                )
                _FolderEntityFilesystemTreeSetupOptions = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.folder_entity_filesystem_tree_setup_options",
                            member="FolderEntityFilesystemTreeSetupOptions",
                            is_member_callable=True,
                        )
                ) 

            self._template_targets = {
                "v1-init": self.run_template_target_v1_init
            }

            return True

        def run_workspace_show_templates_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            for key, _value in self._template_targets.items():
                if not key:
                    continue

                print(key)

            return True

        def run_workspace_setup_template_command(self, arguments):
            if not isinstance(arguments, object) or not arguments:
                raise TypeError("")

            result = True
            targets = (
                (getattr(arguments, "targets", tuple())
                if not isinstance(arguments, tuple)
                else arguments.get("targets", tuple())) or tuple()
            )
            if not targets:
                return result

            for target in targets:
                if not target:
                    continue

                command = (
                    self._template_targets
                        .get(
                            target,
                            None
                        ) or None
                )
                if not command or not callable(command):
                    continue

                result = command() and result

            return result

        def run_template_target_v1_init(self):
            filesystem_navigation_data_manager = (
                _FilesystemNavigationDataManager()
                    .read_singleton()
            )
            filesystem_tree_manager = (
                _FilesystemTreeManager()
                    .read_singleton()
            )
            FileEntityFilesystemTreeSetupOptions = (
                _FileEntityFilesystemTreeSetupOptions()
            )
            FolderEntityFilesystemTreeSetupOptions = (
                _FolderEntityFilesystemTreeSetupOptions()
            )

            default_plugin_file_content = """
def export_plugin():
    return {}
"""

            gitignore_filesystem = (
                FileEntityFilesystemTreeSetupOptions(
                    name=".gitignore",
                    content="*",
                )
            )
            plugin_filesystem = (
                FolderEntityFilesystemTreeSetupOptions(
                    name="plugin",
                    entities=(
                        FileEntityFilesystemTreeSetupOptions(
                            name="__init__.py",
                        ),
                        FileEntityFilesystemTreeSetupOptions(
                            name="root.py",
                            content=default_plugin_file_content
                        ),
                    )
                )
            )
            private_filesystem = (
                FolderEntityFilesystemTreeSetupOptions(
                    name="private",
                    entities=(
                        gitignore_filesystem,
                        plugin_filesystem,
                    )
                )
            )
            public_filesystem = (
                FolderEntityFilesystemTreeSetupOptions(
                    name="public",
                    entities=(
                        plugin_filesystem,
                    )
                )
            )

            result = True
            result = filesystem_tree_manager.setup_filesystem_tree(
                filesystem_navigation_data_manager
                    .read_original_executing_filesystem_path(),
                (
                    FolderEntityFilesystemTreeSetupOptions(
                        name="qlogicae",
                        entities=(
                            FolderEntityFilesystemTreeSetupOptions(
                                name="solutils",
                                entities=(
                                    FolderEntityFilesystemTreeSetupOptions(
                                        name="v1",
                                        entities=(
                                            private_filesystem,
                                            public_filesystem,
                                        )
                                    ),
                                )
                            ),
                        )
                    ),
                )
            ) and result

            return result

        def setup_plugin_data(self):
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
                                                    "name": "template",
                                                    "args": (),
                                                    "kwargs": { "help": "Apply templates.", },
                                                    "command_handler": (
                                                        self.run_workspace_setup_template_command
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
                                                        self.run_workspace_show_templates_command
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
