__all__ = (
    "FileIoManager",
)

_TextEncodingPluginDataManager = None
_ImportManager = None

_pathlib = None
_FileIoManager = None


def _allocate():
    global _allocate
    global _FileIoManager

    from .abstract_manager import AbstractManager

    class __FileIoManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _pathlib
                global _TextEncodingPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib",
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

            if not encoding:
                encoding = (
                    _TextEncodingPluginDataManager()
                        .read_singleton()
                        .read_selected_encoding_type()
                )

            with path.open(
                mode="r",
                encoding=encoding,
            ) as file:
                return file.read() or ""

        @AbstractManager().apply_method_decorator()
        def write_file(self, file_path, data, encoding=None):
            self.throw_if_invalid_instance(file_path, (str, _pathlib().Path))
            
            path = _pathlib().Path(file_path)

            path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            if not encoding:
                encoding = (
                    _TextEncodingPluginDataManager()
                        .read_singleton()
                        .read_selected_encoding_type()
                )

            with path.open(
                mode="w",
                encoding=encoding,
            ) as file:
                file.write(str(data))

            return True


    _FileIoManager = __FileIoManager
    _allocate = lambda: None


def FileIoManager():
    if _FileIoManager is None:
        _allocate()

    return _FileIoManager


# FileIoManager()
