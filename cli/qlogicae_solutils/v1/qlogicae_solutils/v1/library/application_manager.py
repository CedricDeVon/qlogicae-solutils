__all__ = (
    "ApplicationManager",
)

_ApplicationManager = None
_ExternalDependencyManager = None

_pathlib = None

_DebugPluginManager = None
_FileLogPluginManager = None

_PluginManager = None
_BuildPluginManager = None
_CommandPluginManager = None
_HardwarePluginManager = None
_WorkflowPluginManager = None
_TimeZonePluginManager = None
_TimestampPluginManager = None
_FilesystemPluginManager = None
_TextEncodingPluginManager = None
_ConsoleDisplayPluginManager = None
_FilesystemMetadataPluginManager = None
_FilesystemNavigationDataManager = None
_FilesystemNavigationPluginManager = None
_FilesystemCompressionPluginManager = None

_AboutCommandPluginManager = None
_DebugCommandPluginManager = None
_FooterCommandPluginManager = None
_WorkflowCommandPluginManager = None
_WorkspaceCommandPluginManager = None
_FilesystemCommandPluginManager = None


def _allocate():
    global _allocate
    global _ApplicationManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager

    class __ApplicationManager(AbstractManager()):
        def __init__(self):
            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager,
                )

                global _pathlib
                global _PluginManager
                global _BuildPluginManager
                global _DebugPluginManager
                global _FileLogPluginManager
                global _CommandPluginManager
                global _HardwarePluginManager
                global _WorkflowPluginManager
                global _TimeZonePluginManager
                global _TimestampPluginManager
                global _FilesystemPluginManager
                global _TextEncodingPluginManager
                global _ConsoleDisplayPluginManager
                global _FilesystemNavigationDataManager
                global _FilesystemMetadataPluginManager
                global _FilesystemNavigationPluginManager
                global _FilesystemCompressionPluginManager

                global _AboutCommandPluginManager
                global _DebugCommandPluginManager
                global _FooterCommandPluginManager
                global _WorkflowCommandPluginManager
                global _WorkspaceCommandPluginManager
                global _FilesystemCommandPluginManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _pathlib = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="pathlib",
                    )
                )
                _DebugPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.debug_plugin_manager",
                        member="DebugPluginManager",
                        is_member_callable=True,
                    )
                )
                _ConsoleDisplayPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.console_display_plugin_manager",
                        member="ConsoleDisplayPluginManager",
                        is_member_callable=True,
                    )
                )
                _FileLogPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.file_log_plugin_manager",
                        member="FileLogPluginManager",
                        is_member_callable=True,
                    )
                )
                _PluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.plugin_manager",
                        member="PluginManager",
                        is_member_callable=True,
                    )
                )
                _HardwarePluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.hardware_plugin_manager",
                        member="HardwarePluginManager",
                        is_member_callable=True,
                    )
                )
                _BuildPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.build_plugin_manager",
                        member="BuildPluginManager",
                        is_member_callable=True,
                    )
                )
                _TextEncodingPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.text_encoding_plugin_manager",
                        member="TextEncodingPluginManager",
                        is_member_callable=True,
                    )
                )
                _TimestampPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.timestamp_plugin_manager",
                        member="TimestampPluginManager",
                        is_member_callable=True,
                    )
                )
                _TimeZonePluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.time_zone_plugin_manager",
                        member="TimeZonePluginManager",
                        is_member_callable=True,
                    )
                )
                _FilesystemPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.filesystem_plugin_manager",
                        member="FilesystemPluginManager",
                        is_member_callable=True,
                    )
                )
                _FilesystemCompressionPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.filesystem_compression_plugin_manager",
                        member="FilesystemCompressionPluginManager",
                        is_member_callable=True,
                    )
                )
                _FilesystemMetadataPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.filesystem_metadata_plugin_manager",
                        member="FilesystemMetadataPluginManager",
                        is_member_callable=True,
                    )
                )
                _FilesystemNavigationPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.filesystem_navigation_plugin_manager",
                        member="FilesystemNavigationPluginManager",
                        is_member_callable=True,
                    )
                )
                _FilesystemNavigationDataManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.filesystem_navigation_data_manager",
                        member="FilesystemNavigationDataManager",
                        is_member_callable=True,
                    )
                )
                _WorkflowPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.workflow_plugin_manager",
                        member="WorkflowPluginManager",
                        is_member_callable=True,
                    )
                )
                _CommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.command_plugin_manager",
                        member="CommandPluginManager",
                        is_member_callable=True,
                    )
                )


                _AboutCommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_solutils.v1.library.about_command_plugin_manager",
                        member="AboutCommandPluginManager",
                        is_member_callable=True,
                    )
                )
                _DebugCommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_solutils.v1.library.debug_command_plugin_manager",
                        member="DebugCommandPluginManager",
                        is_member_callable=True,
                    )
                )
                _FilesystemCommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_solutils.v1.library.filesystem_command_plugin_manager",
                        member="FilesystemCommandPluginManager",
                        is_member_callable=True,
                    )
                )
                _WorkflowCommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_solutils.v1.library.workflow_command_plugin_manager",
                        member="WorkflowCommandPluginManager",
                        is_member_callable=True,
                    )
                )
                _WorkspaceCommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_solutils.v1.library.workspace_command_plugin_manager",
                        member="WorkspaceCommandPluginManager",
                        is_member_callable=True,
                    )
                )
                _FooterCommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_solutils.v1.library.footer_command_plugin_manager",
                        member="FooterCommandPluginManager",
                        is_member_callable=True,
                    )
                )

            return True

        def run(self):
            plugin_manager = (
                _PluginManager()
                    .read_singleton()
            )
            filesystem_navigation_data_manager = (
                _FilesystemNavigationDataManager()
                    .read_singleton()
            )
            entry_executing_script_filesystem_path = (
                _pathlib().Path(
                    filesystem_navigation_data_manager
                        .read_entry_executing_script_filesystem_path()
                )
            )

            result = plugin_manager.run({
                "target_filesystem_paths": (
                    entry_executing_script_filesystem_path /
                        "qlogicae_solutils/v1/plugin",
                    "qlogicae/solutils/v1/private/plugin",
                    "qlogicae/solutils/v1/public/plugin",
                ),
                "internal_objects": (
                    _DebugPluginManager().read_singleton(),
                    _HardwarePluginManager().read_singleton(),
                    _BuildPluginManager().read_singleton(),
                    _TextEncodingPluginManager().read_singleton(),
                    _TimeZonePluginManager().read_singleton(),
                    _TimestampPluginManager().read_singleton(),
                    _FilesystemPluginManager().read_singleton(),
                    _FilesystemMetadataPluginManager().read_singleton(),
                    _FilesystemCompressionPluginManager().read_singleton(),
                    _FilesystemNavigationPluginManager().read_singleton(),
                    _FileLogPluginManager().read_singleton(),
                    _WorkflowPluginManager().read_singleton(),
                    _ConsoleDisplayPluginManager().read_singleton(),
                    _CommandPluginManager().read_singleton(),

                    _WorkflowCommandPluginManager().read_singleton(),
                    _WorkspaceCommandPluginManager().read_singleton(),
                    _FilesystemCommandPluginManager().read_singleton(),
                    _AboutCommandPluginManager().read_singleton(),
                    _DebugCommandPluginManager().read_singleton(),
                    _FooterCommandPluginManager().read_singleton(),
                ),
            })

            return (
                0 if result else 1
            )


    _ApplicationManager = __ApplicationManager
    _allocate = lambda: None


def ApplicationManager():
    if _ApplicationManager is None:
        _allocate()

    return _ApplicationManager


# ApplicationManager()
