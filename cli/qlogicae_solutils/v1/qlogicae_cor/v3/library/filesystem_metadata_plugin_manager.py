__all__ = (
    "FilesystemMetadataPluginManager",
)

_FilesystemMetadataPluginManager = None
_ImportManager = None

_FilesystemMetadataPluginDataManager = None


def _allocate():
    global _allocate
    global _FilesystemMetadataPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __FilesystemMetadataPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _FilesystemMetadataPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _FilesystemMetadataPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_metadata_plugin_data_manager",
                            member="FilesystemMetadataPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FilesystemMetadataPluginDataManager
            })

            return True


    _FilesystemMetadataPluginManager = __FilesystemMetadataPluginManager
    _allocate = lambda: None


def FilesystemMetadataPluginManager():
    if _FilesystemMetadataPluginManager is None:
        _allocate()

    return _FilesystemMetadataPluginManager



