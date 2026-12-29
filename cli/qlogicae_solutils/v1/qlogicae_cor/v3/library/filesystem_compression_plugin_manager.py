__all__ = (
    "FilesystemCompressionPluginManager",
)

_FilesystemCompressionPluginManager = None
_ImportManager = None

_FilesystemCompressionPluginDataManager = None


def _allocate():
    global _allocate
    global _FilesystemCompressionPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __FilesystemCompressionPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _FilesystemCompressionPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _FilesystemCompressionPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_compression_plugin_data_manager",
                            member="FilesystemCompressionPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FilesystemCompressionPluginDataManager
            })

            return True


    _FilesystemCompressionPluginManager = __FilesystemCompressionPluginManager
    _allocate = lambda: None


def FilesystemCompressionPluginManager():
    if _FilesystemCompressionPluginManager is None:
        _allocate()

    return _FilesystemCompressionPluginManager



