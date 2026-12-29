__all__ = (
    "PersistentCacheStoragePluginManager",
)

_ImportManager = None
_PersistentCacheStoragePluginManager = None

_PersistentCacheStorageManager = None
_PersistentCacheStoragePluginDataManager = None

def _allocate():
    global _allocate
    global _PersistentCacheStoragePluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __PersistentCacheStoragePluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _PersistentCacheStorageManager
                global _PersistentCacheStoragePluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _PersistentCacheStorageManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.persistent_cache_storage_manager",
                            member="PersistentCacheStorageManager",
                            is_member_callable=True,
                        )
                )
                _PersistentCacheStoragePluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.persistent_cache_storage_plugin_data_manager",
                            member="PersistentCacheStoragePluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _PersistentCacheStoragePluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_text_encoding"
                },
            })

            return True

        @AbstractPluginManager().apply_method_decorator()
        def on_run_plugin(self):
            persistent_cache_storage_manager = (
                _PersistentCacheStorageManager()
                    .read_singleton()
            )

            result = True
            result = (
                persistent_cache_storage_manager.open() and result
            )

            return result

        @AbstractPluginManager().apply_method_decorator()
        def on_shutdown_plugin(self):
            persistent_cache_storage_manager = (
                _PersistentCacheStorageManager()
                    .read_singleton()
            )

            result = True
            result = (
                persistent_cache_storage_manager.close() and result
            )

            return result


    _PersistentCacheStoragePluginManager = __PersistentCacheStoragePluginManager
    _allocate = lambda: None


def PersistentCacheStoragePluginManager():
    if _PersistentCacheStoragePluginManager is None:
        _allocate()

    return _PersistentCacheStoragePluginManager



