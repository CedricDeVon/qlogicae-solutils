__all__ = (
    "FilesystemCommandPluginManager",
)

_FilesystemCommandPluginManager = None

_FilesystemCommandDataManager = None
_ExternalDependencyManager = None


def _allocate():
    global _allocate
    global _FilesystemCommandPluginManager

    from qlogicae_cor.v3.library.base_plugin_manager import (
        BasePluginManager
    )

    class __FilesystemCommandPluginManager(BasePluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()        

        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )
                global _FilesystemCommandDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _FilesystemCommandDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_solutils.v1.library.filesystem_command_data_manager",
                            member="FilesystemCommandDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FilesystemCommandDataManager
            })        

            return True


    _FilesystemCommandPluginManager = __FilesystemCommandPluginManager
    _allocate = lambda: None


def FilesystemCommandPluginManager():
    if _FilesystemCommandPluginManager is None:
        _allocate()

    return _FilesystemCommandPluginManager
