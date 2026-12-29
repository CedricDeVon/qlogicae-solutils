__all__ = (
    "JsonIoPluginManager",
)

_ImportManager = None
_JsonIoPluginManager = None

_JsonIoPluginDataManager = None


def _allocate():
    global _allocate
    global _JsonIoPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __JsonIoPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _JsonIoPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _JsonIoPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.json_io_plugin_data_manager",
                            member="JsonIoPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _JsonIoPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_text_encoding"
                },
            })

            return True


    _JsonIoPluginManager = __JsonIoPluginManager
    _allocate = lambda: None


def JsonIoPluginManager():
    if _JsonIoPluginManager is None:
        _allocate()

    return _JsonIoPluginManager



