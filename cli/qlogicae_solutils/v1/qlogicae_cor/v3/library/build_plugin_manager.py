__all__ = (
    "BuildPluginManager",
)

_BuildPluginManager = None

_BuildPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _BuildPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __BuildPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager
            global _BuildPluginDataManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )
                _BuildPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.build_plugin_data_manager",
                            member="BuildPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _BuildPluginDataManager
            })

            return True


    _BuildPluginManager = __BuildPluginManager
    _allocate = lambda: None


def BuildPluginManager():
    if _BuildPluginManager is None:
        _allocate()

    return _BuildPluginManager





