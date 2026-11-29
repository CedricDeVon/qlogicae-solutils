__all__ = (
    "ApplicationManager",
)

_ApplicationManager = None
_ExternalDependencyManager = None

_pathlib = None
_PluginManager = None
_BuildPluginManager = None
_CommandPluginManager = None
_HardwarePluginManager = None
_TextEncodingPluginManager = None
_FilesystemPluginManager = None
_FilesystemMetadataPluginManager = None
_FilesystemCompressionPluginManager = None
_FilesystemNavigationPluginManager = None
_WorkflowPluginManager = None
_FilesystemNavigationDataManager = None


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
                from qlogicae_cor.v3.library.external_dependency_manager import ExternalDependencyManager

                global _pathlib
                global _PluginManager
                global _BuildPluginManager
                global _CommandPluginManager
                global _HardwarePluginManager
                global _FilesystemPluginManager
                global _FilesystemMetadataPluginManager
                global _FilesystemCompressionPluginManager
                global _FilesystemNavigationPluginManager
                global _TextEncodingPluginManager
                global _WorkflowPluginManager
                global _FilesystemNavigationDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _pathlib = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="pathlib",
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
                _CommandPluginManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.command_plugin_manager",
                        member="CommandPluginManager",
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
                    entry_executing_script_filesystem_path / "qlogicae_solutils/v1/plugin",
                ),
                "internal_objects": (
                    _HardwarePluginManager().read_singleton(),
                    _BuildPluginManager().read_singleton(),
                    _TextEncodingPluginManager().read_singleton(),
                    _FilesystemPluginManager().read_singleton(),
                    _FilesystemMetadataPluginManager().read_singleton(),
                    _FilesystemCompressionPluginManager().read_singleton(),
                    _FilesystemNavigationPluginManager().read_singleton(),
                    _WorkflowPluginManager().read_singleton(),
                    _CommandPluginManager().read_singleton(),
                ),
                "is_setup_enabled": True,
                "is_run_enabled": True,
                "is_shutdown_enabled": True,
            })

            from qlogicae_cor.v3.library.value_cache_storage_manager import (
                ValueCacheStorageManager,
            )

            ValueCacheStorageManager().read_singleton().display_all_data()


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






# def main():
#     from qlogicae_cor.v3.library.build_plugin_manager import BuildPluginManager
#     from qlogicae_cor.v3.library.command_plugin_manager import CommandPluginManager
#     from qlogicae_cor.v3.library.console_log_plugin_manager import (
#         ConsoleLogPluginManager,
#     )
#     from qlogicae_cor.v3.library.console_navigation_plugin_manager import (
#         ConsoleNavigationPluginManager,
#     )
#     from qlogicae_cor.v3.library.file_log_plugin_manager import (
#         FileLogPluginManager,
#     )
#     from qlogicae_cor.v3.library.filesystem_compression_plugin_manager import (
#         FilesystemCompressionPluginManager,
#     )
#     from qlogicae_cor.v3.library.filesystem_metadata_plugin_manager import (
#         FilesystemMetadataPluginManager,
#     )
#     from qlogicae_cor.v3.library.filesystem_plugin_manager import (
#         FilesystemPluginManager,
#     )
#     from qlogicae_cor.v3.library.hardware_plugin_manager import HardwarePluginManager
#     from qlogicae_cor.v3.library.json_io_plugin_manager import JsonIoPluginManager
#     from qlogicae_cor.v3.library.macros_plugin_manager import MacrosPluginManager
#     from qlogicae_cor.v3.library.persistent_cache_storage_plugin_manager import (
#         PersistentCacheStoragePluginManager,
#     )
#     from qlogicae_cor.v3.library.placeholder_plugin_manager import (
#         PlaceholderPluginManager,
#     )
#     from qlogicae_cor.v3.library.plugin_manager import PluginManager
#     from qlogicae_cor.v3.library.script_process_plugin_manager import (
#         ScriptProcessPluginManager,
#     )
#     from qlogicae_cor.v3.library.text_encoding_plugin_manager import (
#         TextEncodingPluginManager,
#     )
#     from qlogicae_cor.v3.library.text_io_plugin_manager import TextIoPluginManager
#     from qlogicae_cor.v3.library.time_zone_plugin_manager import TimeZonePluginManager
#     from qlogicae_cor.v3.library.timestamp_plugin_manager import TimestampPluginManager
    
#     from qlogicae_cor.v3.library.workflow_plugin_manager import (
#         WorkflowPluginManager,
#     )

#     PluginManager().read_singleton().run({
#         "internal_objects": (
#             HardwarePluginManager().read_singleton(),
#             ConsoleNavigationPluginManager().read_singleton(),
#             BuildPluginManager().read_singleton(),
#             TimestampPluginManager().read_singleton(),
#             TimeZonePluginManager().read_singleton(),
#             PlaceholderPluginManager().read_singleton(),
#             TextEncodingPluginManager().read_singleton(),
#             ScriptProcessPluginManager().read_singleton(),
#             MacrosPluginManager().read_singleton(),
#             JsonIoPluginManager().read_singleton(),
#             TextIoPluginManager().read_singleton(),
#             FilesystemPluginManager().read_singleton(),
#             FilesystemMetadataPluginManager().read_singleton(),
#             FilesystemCompressionPluginManager().read_singleton(),
#             PersistentCacheStoragePluginManager().read_singleton(),
#             WorkflowPluginManager().read_singleton(),
#             ConsoleLogPluginManager().read_singleton(),
#             FileLogPluginManager().read_singleton(),
#             CommandPluginManager().read_singleton(),
#         ),
#         "is_setup_enabled": True,
#         "is_run_enabled": True,
#         "is_shutdown_enabled": True,
#     })

    

# if __name__ == "__main__":
#     raise SystemExit(main())



