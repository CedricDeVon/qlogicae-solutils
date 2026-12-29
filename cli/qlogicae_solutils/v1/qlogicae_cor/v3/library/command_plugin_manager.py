__all__ = (
    "CommandPluginManager",
)

_CommandPluginManager = None
_ImportManager = None

_CommandManager = None
_CommandPluginDataManager = None


def _allocate():
    global _allocate
    global _CommandPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __CommandPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _CommandPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _CommandManager

                _ImportManager = (
                    ImportManager
                )
                _CommandManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.command_manager",
                            member="CommandManager",
                            is_member_callable=True,
                        )
                )
                _CommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.command_plugin_data_manager",
                            member="CommandPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _CommandPluginDataManager
            })

            return True

        @AbstractPluginManager().apply_method_decorator()
        def on_setup_plugin(self):
            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )
            command_manager = (
                _CommandManager()
                    .read_singleton()
            )

            result = True
            result = (
                command_manager
                    .setup(
                        command_plugin_data_manager.read_all_data()

                    ) and result
            )

            return result

        @AbstractPluginManager().apply_method_decorator()
        def on_run_plugin(self):
            command_plugin_data_manager = (
                _CommandPluginDataManager()
                    .read_singleton()
            )
            command_manager = (
                _CommandManager()
                    .read_singleton()
            )

            result = True
            result = (
                command_manager
                    .run(
                        command_plugin_data_manager.read_all_data()
                    ) and result
            )

            return result


    _CommandPluginManager = __CommandPluginManager
    _allocate = lambda: None


def CommandPluginManager():
    if _CommandPluginManager is None:
        _allocate()

    return _CommandPluginManager




