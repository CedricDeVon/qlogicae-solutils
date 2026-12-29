__all__ = (
    "FilesystemNavigationPluginDataManager",
)

_ImportManager = None
_FilesystemNavigationPluginDataManager = None

_os = None
_pathlib = None


def _allocate():
    global _allocate
    global _FilesystemNavigationPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __FilesystemNavigationPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "filesystem_navigation"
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
                    _ImportManager().read_singleton().import_module(
                        path="os"
                    )
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib"
                    )
                )

            return True

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "original_executing_filesystem_path": (
                            _pathlib().Path.cwd().resolve()
                        ),
                        "previous_executing_filesystem_path": (
                            ""
                        ),
                        "current_executing_filesystem_path": (
                            _pathlib().Path.cwd().resolve()
                        ),
                        "original_executing_script_filesystem_path": (
                            _pathlib().Path(__file__).parent.resolve()
                        ),
                        "entry_executing_script_filesystem_path": (
                            _pathlib().Path(__file__).parent.parent.parent.parent.resolve()
                        ),
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_original_executing_filesystem_path(self):
            value = (
                self.read_one_data(
                    ("original_executing_filesystem_path",),
                ) or _pathlib().Path.cwd().resolve()
            )
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_previous_executing_filesystem_path(self):
            value = (
                self.read_one_data(
                    ("previous_executing_filesystem_path",),
                ) or ""
            )
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_current_executing_filesystem_path(self):
            value = (
                self.read_one_data(
                    ("current_executing_filesystem_path",),
                ) or _pathlib().Path.cwd().resolve()
            )
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_original_executing_script_filesystem_path(self):
            value = (
                self.read_one_data(
                    ("original_executing_script_filesystem_path",),
                ) or _pathlib().Path(__file__).parent.resolve()
            )
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_entry_executing_script_filesystem_path(self):
            value = (
                self.read_one_data(
                    ("entry_executing_script_filesystem_path",),
                ) or _pathlib().Path(__file__).parent.parent.parent.parent.resolve()
            )
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_original_executing_filesystem_path(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return (
                self.write_one_data(
                    ("original_executing_filesystem_path",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_previous_executing_filesystem_path(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return (
                self.write_one_data(
                    ("previous_executing_filesystem_path",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_current_executing_filesystem_path(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return (
                self.write_one_data(
                    ("current_executing_filesystem_path",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_original_executing_script_filesystem_path(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return (
                self.write_one_data(
                    ("original_executing_script_filesystem_path",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_entry_executing_script_filesystem_path(self, value):
            self.throw_if_invalid_instance(value, (str, _pathlib().Path))

            return (
                self.write_one_data(
                    ("entry_executing_script_filesystem_path",),
                    value,
                )
            )


    _FilesystemNavigationPluginDataManager = __FilesystemNavigationPluginDataManager
    _allocate = lambda: None


def FilesystemNavigationPluginDataManager():
    if _FilesystemNavigationPluginDataManager is None:
        _allocate()

    return _FilesystemNavigationPluginDataManager
