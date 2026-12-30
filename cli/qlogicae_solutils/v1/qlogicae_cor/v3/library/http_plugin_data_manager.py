__all__ = (
    "HttpPluginDataManager",
)

_HttpPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _HttpPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __HttpPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "hardware"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {}
                })
            )


    _HttpPluginDataManager = __HttpPluginDataManager
    _allocate = lambda: None


def HttpPluginDataManager():
    if _HttpPluginDataManager is None:
        _allocate()

    return _HttpPluginDataManager
