__all__ = (
    "JsonTextManager",
)

_JsonTextManager = None
_ImportManager = None

_json = None
_JsonIoPluginDataManager = None


def _allocate():
    global _allocate
    global _JsonTextManager

    from .abstract_manager import AbstractManager

    class __JsonTextManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _json
                global _JsonIoPluginDataManager

                _ImportManager = (
                    ImportManager
                )

                _json = (
                    _ImportManager().read_singleton().import_module(
                        path="json",
                    )
                )
                _JsonIoPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.json_io_plugin_data_manager",
                        member="JsonIoPluginDataManager",
                        is_member_callable=True,
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def is_valid(self, value):
            _json().loads(value)

            return True

        @AbstractManager().apply_method_decorator()
        def convert_to_object(self, value):
            return _json().loads(value)

        @AbstractManager().apply_method_decorator()
        def convert_to_string(self, value):
            json_io_plugin_data_manager = (
                _JsonIoPluginDataManager().read_singleton()
            )

            result = _json().dumps(
                value,
                indent=(
                    json_io_plugin_data_manager
                        .read_indent_count()
                ),
                ensure_ascii=(
                    json_io_plugin_data_manager
                        .read_is_ascii_format_enabled()
                ),
            )

            return result

    _JsonTextManager = __JsonTextManager
    _allocate = lambda: None


def JsonTextManager():
    if _JsonTextManager is None:
        _allocate()

    return _JsonTextManager


# JsonTextManager()


