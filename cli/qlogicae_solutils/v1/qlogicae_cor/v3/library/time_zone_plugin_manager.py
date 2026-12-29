__all__ = (
    "TimeZonePluginManager",
)

_TimeZonePluginManager = None
_ImportManager = None

_TimeZonePluginDataManager = None


def _allocate():
    global _allocate
    global _TimeZonePluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __TimeZonePluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _TimeZonePluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _TimeZonePluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.time_zone_plugin_data_manager",
                            member="TimeZonePluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _TimeZonePluginDataManager
            })

            return True


    _TimeZonePluginManager = __TimeZonePluginManager
    _allocate = lambda: None


def TimeZonePluginManager():
    if _TimeZonePluginManager is None:
        _allocate()

    return _TimeZonePluginManager



