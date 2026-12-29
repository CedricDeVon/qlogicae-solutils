__all__ = (
    "ConsoleThemePluginDataManager",
)

_ConsoleThemePluginDataManager = None
_AnsiManager = None
_ImportManager = None
_TimestampManager = None
_InternalsConfigurationManager = None


def _allocate():
    global _allocate
    global _ConsoleThemePluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __ConsoleThemePluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()

        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_theme"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {                                    
                        "selection": "default"        
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_selection(self):
            value = (
                self.read_one_data(
                    ("selection",),
                ) or "default"
            )

            self.throw_if_invalid_instance(value, (str))
            return value


    _ConsoleThemePluginDataManager = __ConsoleThemePluginDataManager
    _allocate = lambda: None


def ConsoleThemePluginDataManager():
    if _ConsoleThemePluginDataManager is None:
        _allocate()

    return _ConsoleThemePluginDataManager

