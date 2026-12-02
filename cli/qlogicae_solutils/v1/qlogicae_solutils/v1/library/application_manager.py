__all__ = (
    "ApplicationManager",
)

_ApplicationManager = None
_ExternalDependencyManager = None

_PluginManager = None
_CommandManager = None


def _allocate():
    global _allocate
    global _ApplicationManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager
    from qlogicae_cor.v3.library.decorator_manager import DecoratorManager

    class __ApplicationManager(AbstractManager()):
        def __init__(self):
            self.construct()

        @DecoratorManager().read_singleton().application_entry_wrapper()
        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager,
                )

                global _PluginManager
                global _CommandManager                
                
                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )                
                _PluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.plugin_manager",
                        member="PluginManager",
                        is_member_callable=True,
                    )
                )
                _CommandManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.command_manager",
                        member="CommandManager",
                        is_member_callable=True,
                    )
                )                                                

            return True

        @DecoratorManager().read_singleton().application_entry_wrapper()
        def run(self):
            plugin_manager = (
                _PluginManager()
                    .read_singleton()
            )
            command_manager = (
                _CommandManager()
                    .read_singleton()
            )            

            result = plugin_manager.run({
                "internal_target_filesystem_paths": (
                    "qlogicae_solutils/v1/plugin",
                ),
                "external_target_filesystem_paths": (
                    "qlogicae/solutils/v1/private/plugin",
                    "qlogicae/solutils/v1/public/plugin",
                ),
                "internal_object_import_data": (
                    {
                        "path": "qlogicae_cor.v3.library.text_encoding_plugin_manager",
                        "member": "TextEncodingPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.hardware_plugin_manager",
                        "member": "HardwarePluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.build_plugin_manager",
                        "member": "BuildPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.filesystem_metadata_plugin_manager",
                        "member": "FilesystemMetadataPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.filesystem_compression_plugin_manager",
                        "member": "FilesystemCompressionPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.filesystem_navigation_plugin_manager",
                        "member": "FilesystemNavigationPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.time_zone_plugin_manager",
                        "member": "TimeZonePluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.console_display_plugin_manager",
                        "member": "ConsoleDisplayPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.command_plugin_manager",
                        "member": "CommandPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.script_process_plugin_manager",
                        "member": "ScriptProcessPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.timestamp_plugin_manager",
                        "member": "TimestampPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.filesystem_plugin_manager",
                        "member": "FilesystemPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.file_log_plugin_manager",
                        "member": "FileLogPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.debug_plugin_manager",
                        "member": "DebugPluginManager",
                    },
                    {
                        "path": "qlogicae_cor.v3.library.workflow_plugin_manager",
                        "member": "WorkflowPluginManager",
                    },
                    {
                        "path": "qlogicae_solutils.v1.library.workflow_command_plugin_manager",
                        "member": "WorkflowCommandPluginManager",
                    },
                    {
                        "path": "qlogicae_solutils.v1.library.workspace_command_plugin_manager",
                        "member": "WorkspaceCommandPluginManager",
                    },
                    {
                        "path": "qlogicae_solutils.v1.library.filesystem_command_plugin_manager",
                        "member": "FilesystemCommandPluginManager",
                    },
                    {
                        "path": "qlogicae_solutils.v1.library.about_command_plugin_manager",
                        "member": "AboutCommandPluginManager",
                    },
                    {
                        "path": "qlogicae_solutils.v1.library.debug_command_plugin_manager",
                        "member": "DebugCommandPluginManager",
                    },
                    {
                        "path": "qlogicae_solutils.v1.library.footer_command_plugin_manager",
                        "member": "FooterCommandPluginManager",
                    },  
                ),
            })

            return (
                command_manager
                    .convert_boolean_to_exit_code(
                        result
                    )
            )


    _ApplicationManager = __ApplicationManager
    _allocate = lambda: None


def ApplicationManager():
    if _ApplicationManager is None:
        _allocate()

    return _ApplicationManager


# ApplicationManager()
