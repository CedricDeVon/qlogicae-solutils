__all__ = (
    "HttpPluginManager",
)

_HttpPluginManager = None

_HttpPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _HttpPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __HttpPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _HttpPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _HttpPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.http_plugin_data_manager",
                            member="HttpPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _HttpPluginDataManager
            })

            return True


    _HttpPluginManager = __HttpPluginManager
    _allocate = lambda: None


def HttpPluginManager():
    if _HttpPluginManager is None:
        _allocate()

    return _HttpPluginManager


