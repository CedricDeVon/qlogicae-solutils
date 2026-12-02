__all__ = (
    "WorkspaceCommandManager",
)

_ExternalDependencyManager = None
_WorkspaceCommandManager = None

_KwargsManager = None
_WorkflowManager = None
_WorkflowDataManager = None
_FilesystemTreeManager = None
_FilesystemNavigationDataManager = None
_FileEntityFilesystemTreeSetupOptions = None
_FolderEntityFilesystemTreeSetupOptions = None


def _allocate():
    global _allocate
    global _WorkspaceCommandManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager
    from qlogicae_cor.v3.library.decorator_manager import DecoratorManager

    class __WorkspaceCommandManager(AbstractManager()):
        __slots__ = (
            "_template_targets",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager,
                )

                global _KwargsManager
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
                _KwargsManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.kwargs_manager",
                            member="KwargsManager",
                            is_member_callable=True,
                        )
                )

            self._template_targets = {
                "qlogicae-solutils-v1-init": (
                    self.run_template_target_qlogicae_solutils_v1_init
                ),
                "qlogicae-solutils-v1-init-debug": (
                    self.run_template_target_qlogicae_solutils_v1_init_debug
                ),
            }

            return True

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_workspace_show_templates_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            for key, _value in self._template_targets.items():
                if not key:
                    continue

                print(key)

            return True

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_workspace_setup_template_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            result = True
            targets = (
                (arguments.get("targets", tuple()) or tuple())
                if isinstance(arguments, (dict))
                else getattr(arguments, "targets", tuple())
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

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_template_target_qlogicae_solutils_v1_init_debug(self):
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

            default_plugin_file_content = (
"""
__all__ = (
    "export_plugin"
)


def local_method(*args, **kwargs):
    print(args)
    print(kwargs)

    return True

def export_plugin():
    data = {
        "layer": 2,
        "root_key_path": "qlogicae_cor_v3_workflow",
        "data": {
            "selection": {
                "main-workflow": {
                    "jobs": [
                        {
                            "run": "sub-workflow",
                        },
                    ],

                },
                "sub-workflow": {
                    "jobs": [
                        {
                            "run": "about-show-properties",
                            "arguments": {
                                "kwargs": {
                                    "names": "current_version_label",
                                },
                            },
                        },
                        {
                            "run": local_method,
                            "arguments": {
                                "args": (
                                    "key",
                                    "value",
                                ),
                                "kwargs": {
                                    "key": "value",
                                },
                            },
                        },
                        {
                            "run": "echo 'Hello World!'",
                            "is_enabled": True,
                            "platforms_included": set(),
                            "platforms_excluded": set(),
                            "is_failure_optional": False,
                            "delay": 0,
                            "process_type": "subprocess",
                            "encoding_type": "utf-8",
                            "is_output_visible": False,
                            "is_output_capturable": False,
                            "successful_return_codes": set(),
                            "unsuccessful_return_codes": set(),
                        },
                    ],
                    "is_enabled": True,
                    "platforms_included": set(),
                    "platforms_excluded": set(),
                    "filesystem_path": ".",
                    "is_failure_optional": False,
                    "delay": 0,
                },
            }
        }
    }

    return data
"""
            )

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

        def run_template_target_qlogicae_solutils_v1_init(self):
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

            default_plugin_file_content = (
"""
__all__ = (
    "export_plugin"
)


def export_plugin():
    data = {
        "root_key_path": "qlogicae_cor_v3_workflow",
        "data": {
            "selection": {
                "main-workflow": {
                    "jobs": [
                        {
                            "run": "about-show-properties",
                            "arguments": {
                                "kwargs": {
                                    "names": "current_version_label",
                                },
                            },
                        },
                    ],
                },
            }
        }
    }

    return data
"""
            )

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


    _WorkspaceCommandManager = __WorkspaceCommandManager
    _allocate = lambda: None


def WorkspaceCommandManager():
    if _WorkspaceCommandManager is None:
        _allocate()

    return _WorkspaceCommandManager
