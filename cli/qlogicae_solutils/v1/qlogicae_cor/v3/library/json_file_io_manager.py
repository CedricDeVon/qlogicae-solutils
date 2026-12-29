__all__ = (
    "JsonFileIoManager",
)

_JsonFileIoManager = None
_ImportManager = None

_json = None
_pathlib = None
_JsonIoPluginDataManager = None
_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _JsonFileIoManager

    from .abstract_manager import AbstractManager

    class __JsonFileIoManager(AbstractManager()):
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
                global _pathlib
                global _JsonIoPluginDataManager
                global _TextEncodingPluginDataManager

                _ImportManager = (
                    ImportManager
                )

                _json = (
                    _ImportManager().read_singleton().import_module(
                        path="json",
                    )
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib",
                    )
                )
                _JsonIoPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.json_io_plugin_data_manager",
                        member="JsonIoPluginDataManager",
                        is_member_callable=True,
                    )
                )
                _TextEncodingPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.text_encoding_plugin_data_manager",
                        member="TextEncodingPluginDataManager",
                        is_member_callable=True,
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def read_file(self, file_path, encoding=None):
            self.throw_if_invalid_instance(file_path, (str, _pathlib().Path))

            path = _pathlib().Path(file_path)

            output_data = {}

            text_encoding_plugin_data_manager = (
                _TextEncodingPluginDataManager()
                    .read_singleton()
            )

            if not encoding:
                encoding = (
                    text_encoding_plugin_data_manager
                        .read_selected_encoding_type()
                )

            with path.open(
                mode="r",
                encoding=(
                    encoding
                ),
            ) as file:
                output_data = _json().load(file) or {}

            return output_data

        @AbstractManager().apply_method_decorator()
        def write_file(self, file_path, data, encoding=None):
            self.throw_if_invalid_instance(file_path, (str, _pathlib().Path))

            path = _pathlib().Path(file_path)

            path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            json_io_plugin_data_manager = (
                _JsonIoPluginDataManager()
                    .read_singleton()
            )
            text_encoding_plugin_data_manager = (
                _TextEncodingPluginDataManager()
                    .read_singleton()
            )

            if not encoding:
                encoding = (
                    text_encoding_plugin_data_manager
                        .read_selected_encoding_type()
                )

            with path.open(
                mode="w",
                encoding=(
                    encoding
                ),
            ) as file:
                _json().dump(
                    data,
                    file,
                    indent=(
                        json_io_plugin_data_manager
                            .read_indent_count()
                    ),
                    ensure_ascii=(
                        json_io_plugin_data_manager
                            .read_is_ascii_format_enabled()
                    ),
                    sort_keys=(
                        json_io_plugin_data_manager
                            .read_is_key_sortable()
                    ),
                )

            return True


    _JsonFileIoManager = __JsonFileIoManager
    _allocate = lambda: None


def JsonFileIoManager():
    if _JsonFileIoManager is None:
        _allocate()

    return _JsonFileIoManager


# JsonFileIoManager()












