__all__ = (
    "PlaceholderPluginManager",
)

_PlaceholderPluginManager = None
_ImportManager = None

_PlaceholderPluginDataManager = None


def _allocate():
    global _allocate
    global _PlaceholderPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __PlaceholderPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _PlaceholderPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _PlaceholderPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.placeholder_plugin_data_manager",
                            member="PlaceholderPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _PlaceholderPluginDataManager
            })

            return True


    _PlaceholderPluginManager = __PlaceholderPluginManager
    _allocate = lambda: None


def PlaceholderPluginManager():
    if _PlaceholderPluginManager is None:
        _allocate()

    return _PlaceholderPluginManager




