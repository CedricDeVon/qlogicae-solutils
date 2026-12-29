__all__ = (
    "TextEncodingPluginDataManager",
)

_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _TextEncodingPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __TextEncodingPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "text_encoding"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "selected_encoding_type": "utf-8",
                        }
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_selected_encoding_type(self):
            value = (
                self.read_one_data(
                    ("options", "selected_encoding_type",)
                ) or "utf-8"
            )
            self.throw_if_invalid_instance(value, (str))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_selected_encoding_type(self, value):
            self.throw_if_invalid_instance(value, (str))
            
            return (
                self.write_one_data(
                    ("options", "selected_encoding_type",),
                    value
                )
            )


    _TextEncodingPluginDataManager = __TextEncodingPluginDataManager
    _allocate = lambda: None


def TextEncodingPluginDataManager():
    if _TextEncodingPluginDataManager is None:
        _allocate()

    return _TextEncodingPluginDataManager
