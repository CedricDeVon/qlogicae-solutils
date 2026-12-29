__all__ = (
    "FilesystemPluginDataManager",
)

_ImportManager = None
_FilesystemPluginDataManager = None

_os = None
_pathlib = None


def _allocate():
    global _allocate
    global _FilesystemPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __FilesystemPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "filesystem"
            })

            self.construct()

        @AbstractPluginDataManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _os
                global _pathlib

                _ImportManager = (
                    ImportManager
                )
                _os = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="os",
                        )
                )
                _pathlib = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="pathlib",
                        )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "options": {
                            "default_remove_excluded_filesystem_paths": (
                                _pathlib().Path(_os().path.abspath(_os().fspath(
                                    _pathlib().Path.cwd()
                                ))),
                            ),
                        }
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_default_remove_excluded_filesystem_paths(self):
            value = (
                self.read_one_data(
                    ("options", "default_remove_excluded_filesystem_paths",),
                ) or (
                    _pathlib().Path(_os().path.abspath(_os().fspath(
                        _pathlib().Path.cwd()
                ))))
            )
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return value


    _FilesystemPluginDataManager = __FilesystemPluginDataManager
    _allocate = lambda: None


def FilesystemPluginDataManager():
    if _FilesystemPluginDataManager is None:
        _allocate()

    return _FilesystemPluginDataManager
