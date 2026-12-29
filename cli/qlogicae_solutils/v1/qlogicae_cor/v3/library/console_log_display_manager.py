__all__ = (
    "ConsoleLogDisplayManager",
)

_ConsoleLogDisplayManager = None
_ImportManager = None

_AnsiManager = None
_AnsiPluginDataManager = None
_ConsoleThemePluginDataManager = None
_ConsoleLogDisplayPluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleLogDisplayManager

    from .abstract_manager import AbstractManager

    class __ConsoleLogDisplayManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _AnsiManager
                global _AnsiPluginDataManager
                global _ConsoleThemePluginDataManager
                global _ConsoleLogDisplayPluginDataManager

                _ImportManager = (
                    ImportManager
                )

                _ConsoleThemePluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.console_theme_plugin_data_manager",
                        member="ConsoleThemePluginDataManager",
                        is_member_callable=True
                    )
                )
                _ConsoleLogDisplayPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.console_log_display_plugin_data_manager",
                        member="ConsoleLogDisplayPluginDataManager",
                        is_member_callable=True,
                    )
                )
                _AnsiManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.ansi_manager",
                        member="AnsiManager",
                        is_member_callable=True,
                    )
                )
                _AnsiPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.ansi_plugin_data_manager",
                        member="AnsiPluginDataManager",
                        is_member_callable=True,
                    )
                )

            return True

        def display_log(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))
            self.throw_if_undefined(kwargs)

            message = (
                kwargs.get("message", "") or ""
            )
            if not message:
                return True
            
            console_theme_plugin_data_manager = (
                _ConsoleThemePluginDataManager()
                    .read_singleton()
            )
            console_log_display_plugin_data_manager = (
                _ConsoleLogDisplayPluginDataManager()
                    .read_singleton()
            )
            theme_selection = (
                console_theme_plugin_data_manager.read_selection()
            )

            theme_name = (
                kwargs.get(
                    "theme_name",
                    theme_selection
                ) or theme_selection
            )
            self.throw_if_invalid_instance(theme_name, (str))
            self.throw_if_undefined(theme_name)

            log_level = (
                kwargs.get("log_level", "info") or "info"
            )
            self.throw_if_invalid_instance(log_level, (str))
            self.throw_if_undefined(log_level)        

            ansi_manager = (
                _AnsiManager()
                    .read_singleton()
            )
            ansi_plugin_data_manager = (
                _AnsiPluginDataManager()
                    .read_singleton()
            )
            options = (
                console_log_display_plugin_data_manager
                    .read_theme_option(
                        theme_name,
                        log_level,
                    )
            )
            log_format_callback = (
                console_log_display_plugin_data_manager
                    .read_component_log_property(
                        options,
                        "format_callback"
                    )
            )
            ansi_properties = (
                console_log_display_plugin_data_manager
                    .read_component_log_property(
                        options,
                        "ansi_properties"
                    )
            )

            log_text = (
                log_format_callback({
                    "log_level": log_level,
                    "message": message,
                    "ansi_properties": ansi_properties
                })
            )

            print(
                log_text
            )

            return True


    _ConsoleLogDisplayManager = __ConsoleLogDisplayManager
    _allocate = lambda: None


def ConsoleLogDisplayManager():
    if _ConsoleLogDisplayManager is None:
        _allocate()

    return _ConsoleLogDisplayManager


# ConsoleLogDisplayManager().read_singleton()
