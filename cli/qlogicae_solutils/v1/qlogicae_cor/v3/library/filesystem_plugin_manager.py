__all__ = (
    "FilesystemPluginManager",
)

_FilesystemPluginManager = None
_ImportManager = None

_FilesystemPluginDataManager = None


def _allocate():
    global _allocate
    global _FilesystemPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __FilesystemPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _FilesystemPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _FilesystemPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_plugin_data_manager",
                            member="FilesystemPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FilesystemPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_text_encoding"
                },
                "required_plugins_before_on_run": {
                    "qlogicae_cor_v3_text_encoding"
                },
            })

            return True


    _FilesystemPluginManager = __FilesystemPluginManager
    _allocate = lambda: None


def FilesystemPluginManager():
    if _FilesystemPluginManager is None:
        _allocate()

    return _FilesystemPluginManager




