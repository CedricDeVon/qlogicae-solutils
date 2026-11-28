__all__ = (
    "FilesystemNavigationPluginManager",
)

_FilesystemNavigationPluginManager = None

_FilesystemNavigationDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _FilesystemNavigationPluginManager

    from .base_plugin_manager import BasePluginManager

    class __FilesystemNavigationPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()        

        def construct(self):
            global _ExternalDependencyManager
            global _FilesystemNavigationDataManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager
                
                _ExternalDependencyManager = (
                    ExternalDependencyManager()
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

            self.base_construct({
                "data_manager": _FilesystemNavigationDataManager
            })        

            return True


    _FilesystemNavigationPluginManager = __FilesystemNavigationPluginManager
    _allocate = lambda: None


def FilesystemNavigationPluginManager():
    if _FilesystemNavigationPluginManager is None:
        _allocate()

    return _FilesystemNavigationPluginManager


