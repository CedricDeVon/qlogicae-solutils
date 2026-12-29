__all__ = (
    "TextIoPluginManager",
)

_TextIoPluginManager = None
_ImportManager = None

_TextIoPluginataManager = None


def _allocate():
    global _allocate
    global _TextIoPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __TextIoPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _TextIoPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _TextIoPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.text_io_plugin_data_manager",
                            member="TextIoPluginataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _TextIoPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_text_encoding"
                },
            })

            return True


    _TextIoPluginManager = __TextIoPluginManager
    _allocate = lambda: None


def TextIoPluginManager():
    if _TextIoPluginManager is None:
        _allocate()

    return _TextIoPluginManager





