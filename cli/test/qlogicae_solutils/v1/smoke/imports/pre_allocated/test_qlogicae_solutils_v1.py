
def main():    
    print("qlogicae_solutils.v1 | test_somke_pre_allocated_imports | qlogicae_solutils.v1 | Start")

    from qlogicae_cor.v3.library.import_manager import ImportManager

    ImportManager().read_singleton().setup({
        "is_pre_allocated": True
    })

    from qlogicae_solutils.v1.library.about_command_manager import AboutCommandManager
    from qlogicae_solutils.v1.library.about_command_plugin_data_manager import AboutCommandPluginDataManager
    from qlogicae_solutils.v1.library.about_command_plugin_manager import AboutCommandPluginManager
    from qlogicae_solutils.v1.library.application_manager import ApplicationManager
    from qlogicae_solutils.v1.library.database_command_manager import DatabaseCommandManager
    from qlogicae_solutils.v1.library.database_command_plugin_data_manager import DatabaseCommandPluginDataManager
    from qlogicae_solutils.v1.library.database_command_plugin_manager import DatabaseCommandPluginManager
    from qlogicae_solutils.v1.library.filesystem_command_manager import FilesystemCommandManager
    from qlogicae_solutils.v1.library.filesystem_command_plugin_data_manager import FilesystemCommandPluginDataManager
    from qlogicae_solutils.v1.library.filesystem_command_plugin_manager import FilesystemCommandPluginManager
    from qlogicae_solutils.v1.library.footer_command_plugin_data_manager import FooterCommandPluginDataManager
    from qlogicae_solutils.v1.library.footer_command_plugin_manager import FooterCommandPluginManager
    from qlogicae_solutils.v1.library.workflow_command_manager import WorkflowCommandManager
    from qlogicae_solutils.v1.library.workflow_command_plugin_data_manager import WorkflowCommandPluginDataManager
    from qlogicae_solutils.v1.library.workflow_command_plugin_manager import WorkflowCommandPluginManager
    from qlogicae_solutils.v1.library.workspace_command_manager import WorkspaceCommandManager
    from qlogicae_solutils.v1.library.workspace_command_plugin_data_manager import WorkspaceCommandPluginDataManager
    from qlogicae_solutils.v1.library.workspace_command_plugin_manager import WorkspaceCommandPluginManager

    AboutCommandManager().read_singleton()
    AboutCommandPluginDataManager().read_singleton()
    AboutCommandPluginManager().read_singleton()
    ApplicationManager().read_singleton()
    DatabaseCommandManager().read_singleton()
    DatabaseCommandPluginDataManager().read_singleton()
    DatabaseCommandPluginManager().read_singleton()
    FilesystemCommandManager().read_singleton()
    FilesystemCommandPluginDataManager().read_singleton()
    FilesystemCommandPluginManager().read_singleton()
    FooterCommandPluginDataManager().read_singleton()
    FooterCommandPluginManager().read_singleton()
    WorkflowCommandManager().read_singleton()
    WorkflowCommandPluginDataManager().read_singleton()
    WorkflowCommandPluginManager().read_singleton()
    WorkspaceCommandManager().read_singleton()
    WorkspaceCommandPluginDataManager().read_singleton()
    WorkspaceCommandPluginManager().read_singleton()

    print("qlogicae_solutils.v1 | test_somke_pre_allocated_imports | qlogicae_solutils.v1 | Complete")

    return True

if __name__ == "__main__":
    main()
