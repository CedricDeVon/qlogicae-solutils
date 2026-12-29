__all__ = (
    "TextEncodingPluginManager",
)

_TextEncodingPluginManager = None
_ImportManager = None

_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _TextEncodingPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __TextEncodingPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _TextEncodingPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _TextEncodingPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.text_encoding_plugin_data_manager",
                            member="TextEncodingPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _TextEncodingPluginDataManager
            })

            return True


    _TextEncodingPluginManager = __TextEncodingPluginManager
    _allocate = lambda: None


def TextEncodingPluginManager():
    if _TextEncodingPluginManager is None:
        _allocate()

    return _TextEncodingPluginManager



