__all__ = (
    "TextIoPluginDataManager",
)

_TextIoPluginDataManager = None


def _allocate():
    global _allocate
    global _TextIoPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __TextIoPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "text_io"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "valid_file_extensions": {".txt",},
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_valid_file_extensions(self):
            value = (
                self.read_one_data(
                    ("valid_file_extensions",),
                ) or {".txt",}
            )
            self.self.throw_if_invalid_instance(value, (set))

            return value


    _TextIoPluginDataManager = __TextIoPluginDataManager
    _allocate = lambda: None


def TextIoPluginDataManager():
    if _TextIoPluginDataManager is None:
        _allocate()

    return _TextIoPluginDataManager
