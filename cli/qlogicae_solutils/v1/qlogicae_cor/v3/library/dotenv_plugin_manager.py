__all__ = (
    "DotenvPluginManager",
)

_DotenvPluginManager = None

_DotenvManager = None
_DotenvPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _DotenvPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __DotenvPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _DotenvPluginDataManager
            global _DotenvManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )
                _DotenvPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.dotenv_plugin_data_manager",
                            member="DotenvPluginDataManager",
                            is_member_callable=True,
                        )
                )
                _DotenvManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.dotenv_manager",
                            member="DotenvManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _DotenvPluginDataManager
            })

            return True

        @AbstractPluginManager().apply_method_decorator()
        def on_setup_plugin(self):
            dotenv_manager = (
                _DotenvManager()
                    .read_singleton()
            )

            result = True
            result = (
                dotenv_manager
                    .setup() and result
            )

            return result


    _DotenvPluginManager = __DotenvPluginManager
    _allocate = lambda: None


def DotenvPluginManager():
    if _DotenvPluginManager is None:
        _allocate()

    return _DotenvPluginManager



