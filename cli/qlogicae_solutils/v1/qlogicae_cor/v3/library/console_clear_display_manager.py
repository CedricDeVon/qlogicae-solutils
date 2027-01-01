__all__ = (
    "ConsoleClearDisplayManager",
)

_ConsoleClearDisplayManager = None
_ImportManager = None

_AnsiPluginDataManager = None
_ScriptProcessPluginDataManager = None


def _allocate():
    global _allocate
    global _ConsoleClearDisplayManager

    from .abstract_manager import AbstractManager

    class __ConsoleClearDisplayManager(AbstractManager()):
        __slots__ = ()

        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _AnsiPluginDataManager
                global _ScriptProcessPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _AnsiPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.ansi_plugin_data_manager",
                        member="AnsiPluginDataManager",
                        is_member_callable=True,
                    )
                )
                _ScriptProcessPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.script_process_plugin_data_manager",
                        member="ScriptProcessPluginDataManager",
                        is_member_callable=True,
                    )
                )

            return True

        def clear_console_lines(self, count):
            self.throw_if_invalid_instance(count, (int))

            script_process_plugin_data_manager = (
                _ScriptProcessPluginDataManager()
                    .read_singleton()
            )
            if (
                not script_process_plugin_data_manager
                    .read_is_terminal_connection_enabled()
            ):
                return True

            ansi_plugin_data_manager = (
                _AnsiPluginDataManager()
                    .read_singleton()
            )

            for _ in range(0, count):
                print(
                    ansi_plugin_data_manager.read_special_clear_lines(),
                    end="", flush=True
                )

            return True

        def clear_console_screen(self):
            script_process_plugin_data_manager = (
                _ScriptProcessPluginDataManager()
                    .read_singleton()
            )
            if (
                not script_process_plugin_data_manager
                    .read_is_terminal_connection_enabled()
            ):
                return True

            ansi_plugin_data_manager = (
                _AnsiPluginDataManager()
                    .read_singleton()
            )

            print(
                ansi_plugin_data_manager.read_special_clear_screen(),
                end="", flush=True
            )

            return True


    _ConsoleClearDisplayManager = __ConsoleClearDisplayManager
    _allocate = lambda: None


def ConsoleClearDisplayManager():
    if _ConsoleClearDisplayManager is None:
        _allocate()

    return _ConsoleClearDisplayManager


# ConsoleClearDisplayManager().read_singleton()
