__all__ = (
    "TextFileIoManager",
)

_TextFileIoManager = None
_ImportManager = None

_pathlib = None
_TextEncodingPluginDataManager = None


def _allocate():
    global _allocate
    global _TextFileIoManager

    from .abstract_manager import AbstractManager

    class __TextFileIoManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def read_file(self, file_path):
            path = _pathlib().Path(file_path)

            output_data = ""

            with path.open(
                mode="r",
                encoding=_TextEncodingPluginDataManager().read_selected_encoding_type(),
            ) as file:
                output_data = file.read() or ""

            return output_data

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
                        member="TextEncodingPluginManager",
                        is_member_callable=True,
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def write_file(
            self,
            file_path,
            data,
            encoding=None,
        ):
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

    _TextFileIoManager = __TextFileIoManager
    _allocate = lambda: None


def TextFileIoManager():
    if _TextFileIoManager is None:
        _allocate()

    return _TextFileIoManager


# TextFileIoManager()


