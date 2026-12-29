__all__ = (
    "FilesystemNavigationPluginManager",
)

_FilesystemNavigationPluginManager = None

_FilesystemNavigationPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _FilesystemNavigationPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __FilesystemNavigationPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _FilesystemNavigationPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )
                _FilesystemNavigationPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_navigation_plugin_data_manager",
                            member="FilesystemNavigationPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FilesystemNavigationPluginDataManager
            })

            return True


    _FilesystemNavigationPluginManager = __FilesystemNavigationPluginManager
    _allocate = lambda: None


def FilesystemNavigationPluginManager():
    if _FilesystemNavigationPluginManager is None:
        _allocate()

    return _FilesystemNavigationPluginManager




