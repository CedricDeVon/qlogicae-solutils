__all__ = (
    "WorkspaceCommandPluginManager",
)

_WorkspaceCommandPluginManager = None

_WorkspaceCommandDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _WorkspaceCommandPluginManager

    from qlogicae_cor.v3.library.base_plugin_manager import (
        BasePluginManager
    )

    class __WorkspaceCommandPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()        

        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )
                global _WorkspaceCommandDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _WorkspaceCommandDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.workspace_command_data_manager",
                            member="WorkspaceCommandDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _WorkspaceCommandDataManager
            })        

            return True


    _WorkspaceCommandPluginManager = __WorkspaceCommandPluginManager
    _allocate = lambda: None


def WorkspaceCommandPluginManager():
    if _WorkspaceCommandPluginManager is None:
        _allocate()

    return _WorkspaceCommandPluginManager
