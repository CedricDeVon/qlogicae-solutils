
def main():    
    print("qlogicae_solutils.v1 | test_somke_pre_allocated_imports | qlogicae_cor.v3 | Start")

    from qlogicae_cor.v3.library.import_manager import ImportManager

    ImportManager().read_singleton().setup({
        "is_pre_allocated": True
    })

    from qlogicae_cor.v3.library.ansi_manager import AnsiManager
    from qlogicae_cor.v3.library.ansi_plugin_data_manager import AnsiPluginDataManager
    from qlogicae_cor.v3.library.ansi_plugin_manager import AnsiPluginManager
    from qlogicae_cor.v3.library.asynchronous_manager import AsynchronousManager
    from qlogicae_cor.v3.library.build_plugin_data_manager import BuildPluginDataManager
    from qlogicae_cor.v3.library.build_plugin_manager import BuildPluginManager
    from qlogicae_cor.v3.library.command_function_manager import CommandFunctionManager
    from qlogicae_cor.v3.library.command_manager import CommandManager
    from qlogicae_cor.v3.library.command_plugin_data_manager import CommandPluginDataManager
    from qlogicae_cor.v3.library.command_plugin_manager import CommandPluginManager
    from qlogicae_cor.v3.library.console_clear_display_manager import ConsoleClearDisplayManager
    from qlogicae_cor.v3.library.console_clear_display_plugin_data_manager import ConsoleClearDisplayPluginDataManager
    from qlogicae_cor.v3.library.console_clear_display_plugin_manager import ConsoleClearDisplayPluginManager
    from qlogicae_cor.v3.library.console_log_display_manager import ConsoleLogDisplayManager
    from qlogicae_cor.v3.library.console_log_display_plugin_data_manager import ConsoleLogDisplayPluginDataManager
    from qlogicae_cor.v3.library.console_log_display_plugin_manager import ConsoleLogDisplayPluginManager
    from qlogicae_cor.v3.library.console_theme_plugin_data_manager import ConsoleThemePluginDataManager
    from qlogicae_cor.v3.library.console_theme_plugin_manager import ConsoleThemePluginManager
    from qlogicae_cor.v3.library.console_tree_display_manager import ConsoleTreeDisplayManager
    from qlogicae_cor.v3.library.console_tree_display_plugin_data_manager import ConsoleTreeDisplayPluginDataManager
    from qlogicae_cor.v3.library.console_tree_display_plugin_manager import ConsoleTreeDisplayPluginManager
    from qlogicae_cor.v3.library.debug_manager import DebugManager
    from qlogicae_cor.v3.library.dotenv_manager import DotenvManager
    from qlogicae_cor.v3.library.dotenv_plugin_data_manager import DotenvPluginDataManager
    from qlogicae_cor.v3.library.dotenv_plugin_manager import DotenvPluginManager
    from qlogicae_cor.v3.library.enum_conversion_value_enum_manager import EnumConversionValueEnumManager
    from qlogicae_cor.v3.library.file_io_manager import FileIoManager
    from qlogicae_cor.v3.library.filesystem_compression_manager import FilesystemCompressionManager
    from qlogicae_cor.v3.library.filesystem_compression_plugin_data_manager import FilesystemCompressionPluginDataManager
    from qlogicae_cor.v3.library.filesystem_compression_plugin_manager import FilesystemCompressionPluginManager
    from qlogicae_cor.v3.library.filesystem_manager import FilesystemManager
    from qlogicae_cor.v3.library.filesystem_metadata_manager import FilesystemMetadataManager
    from qlogicae_cor.v3.library.filesystem_metadata_plugin_data_manager import FilesystemMetadataPluginDataManager
    from qlogicae_cor.v3.library.filesystem_metadata_plugin_manager import FilesystemMetadataPluginManager
    from qlogicae_cor.v3.library.filesystem_navigation_manager import FilesystemNavigationManager
    from qlogicae_cor.v3.library.filesystem_navigation_plugin_data_manager import FilesystemNavigationPluginDataManager
    from qlogicae_cor.v3.library.filesystem_navigation_plugin_manager import FilesystemNavigationPluginManager
    from qlogicae_cor.v3.library.filesystem_plugin_data_manager import FilesystemPluginDataManager
    from qlogicae_cor.v3.library.filesystem_plugin_manager import FilesystemPluginManager
    from qlogicae_cor.v3.library.filesystem_template_manager import FilesystemTemplateManager
    from qlogicae_cor.v3.library.filesystem_template_plugin_data_manager import FilesystemTemplatePluginDataManager
    from qlogicae_cor.v3.library.filesystem_template_plugin_manager import FilesystemTemplatePluginManager
    from qlogicae_cor.v3.library.filesystem_tree_manager import FilesystemTreeManager
    from qlogicae_cor.v3.library.group_selection_manager import GroupSelectionManager
    from qlogicae_cor.v3.library.hardware_plugin_data_manager import HardwarePluginDataManager
    from qlogicae_cor.v3.library.hardware_plugin_manager import HardwarePluginManager
    from qlogicae_cor.v3.library.http_manager import HttpManager
    from qlogicae_cor.v3.library.http_plugin_data_manager import HttpPluginDataManager
    from qlogicae_cor.v3.library.http_plugin_manager import HttpPluginManager
    from qlogicae_cor.v3.library.internals_configuration_manager import InternalsConfigurationManager
    from qlogicae_cor.v3.library.json_file_io_manager import JsonFileIoManager
    from qlogicae_cor.v3.library.json_io_plugin_data_manager import JsonIoPluginDataManager
    from qlogicae_cor.v3.library.json_io_plugin_manager import JsonIoPluginManager
    from qlogicae_cor.v3.library.json_text_manager import JsonTextManager
    from qlogicae_cor.v3.library.kwargs_manager import KwargsManager
    from qlogicae_cor.v3.library.log_level_enum_manager import LogLevelEnumManager
    from qlogicae_cor.v3.library.macros_manager import MacrosManager
    from qlogicae_cor.v3.library.macros_plugin_data_manager import MacrosPluginDataManager
    from qlogicae_cor.v3.library.macros_plugin_manager import MacrosPluginManager
    from qlogicae_cor.v3.library.object_merge_manager import ObjectMergeManager
    from qlogicae_cor.v3.library.persistent_cache_storage_manager import PersistentCacheStorageManager
    from qlogicae_cor.v3.library.persistent_cache_storage_plugin_data_manager import PersistentCacheStoragePluginDataManager
    from qlogicae_cor.v3.library.persistent_cache_storage_plugin_manager import PersistentCacheStoragePluginManager
    from qlogicae_cor.v3.library.placeholder_plugin_data_manager import PlaceholderPluginDataManager
    from qlogicae_cor.v3.library.placeholder_plugin_manager import PlaceholderPluginManager
    from qlogicae_cor.v3.library.plugin_data_manager import PluginDataManager
    from qlogicae_cor.v3.library.plugin_manager import PluginManager
    from qlogicae_cor.v3.library.python_module_manager import PythonModuleManager
    from qlogicae_cor.v3.library.redundant_implementation_manager import RedundantImplementationManager
    from qlogicae_cor.v3.library.script_process_delay_manager import ScriptProcessDelayManager
    from qlogicae_cor.v3.library.script_process_enum_manager import ScriptProcessEnumManager
    from qlogicae_cor.v3.library.script_process_manager import ScriptProcessManager
    from qlogicae_cor.v3.library.script_process_plugin_data_manager import ScriptProcessPluginDataManager
    from qlogicae_cor.v3.library.script_process_plugin_manager import ScriptProcessPluginManager
    from qlogicae_cor.v3.library.singleton_manager import SingletonManager
    from qlogicae_cor.v3.library.text_encoding_plugin_data_manager import TextEncodingPluginDataManager
    from qlogicae_cor.v3.library.text_encoding_plugin_manager import TextEncodingPluginManager
    from qlogicae_cor.v3.library.text_file_io_manager import TextFileIoManager
    from qlogicae_cor.v3.library.text_io_plugin_data_manager import TextIoPluginDataManager
    from qlogicae_cor.v3.library.text_io_plugin_manager import TextIoPluginManager
    from qlogicae_cor.v3.library.time_manager import TimeManager
    from qlogicae_cor.v3.library.time_unit_enum_manager import TimeUnitEnumManager
    from qlogicae_cor.v3.library.time_zone_enum_manager import TimeZoneEnumManager
    from qlogicae_cor.v3.library.time_zone_plugin_data_manager import TimeZonePluginDataManager
    from qlogicae_cor.v3.library.time_zone_plugin_manager import TimeZonePluginManager
    from qlogicae_cor.v3.library.timer_manager import TimerManager
    from qlogicae_cor.v3.library.timestamp_enum_manager import TimestampEnumManager
    from qlogicae_cor.v3.library.timestamp_manager import TimestampManager
    from qlogicae_cor.v3.library.timestamp_plugin_data_manager import TimestampPluginDataManager
    from qlogicae_cor.v3.library.timestamp_plugin_manager import TimestampPluginManager
    from qlogicae_cor.v3.library.value_cache_storage_manager import ValueCacheStorageManager
    from qlogicae_cor.v3.library.workflow_manager import WorkflowManager
    from qlogicae_cor.v3.library.workflow_plugin_data_manager import WorkflowPluginDataManager
    from qlogicae_cor.v3.library.workflow_plugin_manager import WorkflowPluginManager

    AnsiManager().read_singleton()
    AnsiPluginDataManager().read_singleton()
    AnsiPluginManager().read_singleton()
    AsynchronousManager().read_singleton()
    BuildPluginDataManager().read_singleton()
    BuildPluginManager().read_singleton()
    CommandFunctionManager().read_singleton()
    CommandManager().read_singleton()
    CommandPluginDataManager().read_singleton()
    CommandPluginManager().read_singleton()
    ConsoleClearDisplayManager().read_singleton()
    ConsoleClearDisplayPluginDataManager().read_singleton()
    ConsoleClearDisplayPluginManager().read_singleton()
    ConsoleLogDisplayManager().read_singleton()
    ConsoleLogDisplayPluginDataManager().read_singleton()
    ConsoleLogDisplayPluginManager().read_singleton()
    ConsoleThemePluginDataManager().read_singleton()
    ConsoleThemePluginManager().read_singleton()
    ConsoleTreeDisplayManager().read_singleton()
    ConsoleTreeDisplayPluginDataManager().read_singleton()
    ConsoleTreeDisplayPluginManager().read_singleton()
    DebugManager().read_singleton()
    DotenvManager().read_singleton()
    DotenvPluginDataManager().read_singleton()
    DotenvPluginManager().read_singleton()
    EnumConversionValueEnumManager().read_singleton()
    FileIoManager().read_singleton()
    FilesystemCompressionManager().read_singleton()
    FilesystemCompressionPluginDataManager().read_singleton()
    FilesystemCompressionPluginManager().read_singleton()
    FilesystemManager().read_singleton()
    FilesystemMetadataManager().read_singleton()
    FilesystemMetadataPluginDataManager().read_singleton()
    FilesystemMetadataPluginManager().read_singleton()
    FilesystemNavigationManager().read_singleton()
    FilesystemNavigationPluginDataManager().read_singleton()
    FilesystemNavigationPluginManager().read_singleton()
    FilesystemPluginDataManager().read_singleton()
    FilesystemPluginManager().read_singleton()
    FilesystemTemplateManager().read_singleton()
    FilesystemTemplatePluginDataManager().read_singleton()
    FilesystemTemplatePluginManager().read_singleton()
    FilesystemTreeManager().read_singleton()
    GroupSelectionManager().read_singleton()
    HardwarePluginDataManager().read_singleton()
    HardwarePluginManager().read_singleton()
    HttpManager().read_singleton()
    HttpPluginDataManager().read_singleton()
    HttpPluginManager().read_singleton()
    ImportManager().read_singleton()
    InternalsConfigurationManager().read_singleton()
    JsonFileIoManager().read_singleton()
    JsonIoPluginDataManager().read_singleton()
    JsonIoPluginManager().read_singleton()
    JsonTextManager().read_singleton()
    KwargsManager().read_singleton()
    LogLevelEnumManager().read_singleton()
    MacrosManager().read_singleton()
    MacrosPluginDataManager().read_singleton()
    MacrosPluginManager().read_singleton()
    ObjectMergeManager().read_singleton()
    PersistentCacheStorageManager().read_singleton()
    PersistentCacheStoragePluginDataManager().read_singleton()
    PersistentCacheStoragePluginManager().read_singleton()
    PlaceholderPluginDataManager().read_singleton()
    PlaceholderPluginManager().read_singleton()
    PluginDataManager().read_singleton()
    PluginManager().read_singleton()
    PythonModuleManager().read_singleton()
    RedundantImplementationManager().read_singleton()
    ScriptProcessDelayManager().read_singleton()
    ScriptProcessEnumManager().read_singleton()
    ScriptProcessManager().read_singleton()
    ScriptProcessPluginDataManager().read_singleton()
    ScriptProcessPluginManager().read_singleton()
    SingletonManager().read_singleton(SingletonManager())
    TextEncodingPluginDataManager().read_singleton()
    TextEncodingPluginManager().read_singleton()
    TextFileIoManager().read_singleton()
    TextIoPluginDataManager().read_singleton()
    TextIoPluginManager().read_singleton()
    TimeManager().read_singleton()
    TimeUnitEnumManager().read_singleton()
    TimeZoneEnumManager().read_singleton()
    TimeZonePluginDataManager().read_singleton()
    TimeZonePluginManager().read_singleton()
    TimerManager().read_singleton()
    TimestampEnumManager().read_singleton()
    TimestampManager().read_singleton()
    TimestampPluginDataManager().read_singleton()
    TimestampPluginManager().read_singleton()
    ValueCacheStorageManager().read_singleton()
    WorkflowManager().read_singleton()
    WorkflowPluginDataManager().read_singleton()
    WorkflowPluginManager().read_singleton()

    print("qlogicae_solutils.v1 | test_somke_pre_allocated_imports | qlogicae_cor.v3 | Complete")

    return True

if __name__ == "__main__":
    main()
