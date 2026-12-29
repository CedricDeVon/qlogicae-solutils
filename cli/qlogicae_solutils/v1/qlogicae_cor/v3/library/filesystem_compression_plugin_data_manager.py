__all__ = (
    "FilesystemCompressionPluginDataManager",
)

_ImportManager = None
_FilesystemCompressionPluginDataManager = None

_zipfile = None


def _allocate():
    global _allocate
    global _FilesystemCompressionPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __FilesystemCompressionPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "filesystem_compression"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _zipfile

                _ImportManager = (
                    ImportManager
                )
                _zipfile = (
                    _ImportManager().read_singleton().import_module(
                        path="zipfile",
                    )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "types": {
                            "store": _zipfile().ZIP_STORED,
                            "stored": _zipfile().ZIP_STORED,
                            "none": _zipfile().ZIP_STORED,
                            "deflate": _zipfile().ZIP_DEFLATED,
                            "deflated": _zipfile().ZIP_DEFLATED,
                            "bz2": _zipfile().ZIP_BZIP2,
                            "bzip2": _zipfile().ZIP_BZIP2,
                            "lzma": _zipfile().ZIP_LZMA,
                            "xz": _zipfile().ZIP_LZMA,
                        }
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_types(self):
            value = (
                self.read_one_data(
                    ("types",),
                ) or {}
            )
            self.throw_if_invalid_instance(
                value, (dict)
            )

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_type(self, key):
            self.throw_if_invalid_instance(
                key, (str)
            )

            value = (
                self.read_one_data(
                    ("types", key,),
                ) or None
            )
            self.throw_if_invalid_instance(
                value, (_zipfile())
            )

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_type(self, key, value):
            self.throw_if_invalid_instance(
                key, (str)
            )
            self.throw_if_invalid_instance(
                value, (_zipfile())
            )
            return (
                self.write_one_data(
                    ("types", key,),
                    value
                )
            )


    _FilesystemCompressionPluginDataManager = __FilesystemCompressionPluginDataManager
    _allocate = lambda: None


def FilesystemCompressionPluginDataManager():
    if _FilesystemCompressionPluginDataManager is None:
        _allocate()

    return _FilesystemCompressionPluginDataManager
