__all__ = (
    "ConsoleClearDisplayPluginDataManager",
)

_ConsoleClearDisplayPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _ConsoleClearDisplayPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __ConsoleClearDisplayPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()

        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_clear_display"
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


    _ConsoleClearDisplayPluginDataManager = __ConsoleClearDisplayPluginDataManager
    _allocate = lambda: None


def ConsoleClearDisplayPluginDataManager():
    if _ConsoleClearDisplayPluginDataManager is None:
        _allocate()

    return _ConsoleClearDisplayPluginDataManager
