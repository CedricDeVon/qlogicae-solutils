__all__ = (
    "TimestampPluginManager",
)

_ImportManager = None
_TimestampPluginManager = None

_TimestampPluginDataManager = None


def _allocate():
    global _allocate
    global _TimestampPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __TimestampPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _TimestampPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _TimestampPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.timestamp_plugin_data_manager",
                            member="TimestampPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _TimestampPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_time_zone"
                },
            })

            return True


    _TimestampPluginManager = __TimestampPluginManager
    _allocate = lambda: None


def TimestampPluginManager():
    if _TimestampPluginManager is None:
        _allocate()

    return _TimestampPluginManager


