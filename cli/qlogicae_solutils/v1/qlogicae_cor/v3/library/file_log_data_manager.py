__all__ = (
    "FileLogDataManager",
)

_FileLogDataManager = None
_ExternalDependencyManager = None

_FileLogFormat = None


def _allocate():
    global _allocate
    global _FileLogDataManager

    from .base_data_manager import BaseDataManager

    class __FileLogDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "file_log"
            })

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _FileLogFormat

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _FileLogFormat = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.file_log_format",
                            member="FileLogFormat",
                            is_member_callable=True,
                        )
                )

            return True

        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "format_class": (
                            _FileLogFormat()
                        ),
                        "options": {
                            "log_level": 10,
                            "stack_level": 3,
                            "is_enabled": False,
                            "is_verbose_enabled": True,
                            "target_filesystem_paths": [],
                        }
                    }
                })
            )

        def read_format_class(self):
            return (
                self.read_one_data(
                    ("format_class",),
                ) or _FileLogFormat()
            )

        def write_format_class(self, value):
            return (
                self.write_one_data(
                    ("format_class",),
                    value
                )
            )

        def read_options(self):
            return (
                self.read_one_data(
                    ("options",),
                ) or {}
            )

        def write_options(self, value):
            return (
                self.write_one_data(
                    ("options",),
                    value
                )
            )

        def read_is_enabled(self):
            return (
                self.read_one_data(
                    ("options", "is_enabled",),
                ) or False
            )

        def read_is_verbose_enabled(self):
            return (
                self.read_one_data(
                    ("options", "is_verbose_enabled",),
                )
            )

        def read_log_level(self):
            return (
                self.read_one_data(
                    ("options", "log_level",),
                ) or 10
            )

        def read_stack_level(self):
            return (
                self.read_one_data(
                    ("options", "stack_level",),
                ) or 3
            )

        def read_target_filesystem_paths(self):
            return (
                self.read_one_data(
                    ("options", "target_filesystem_paths",),
                ) or []
            )

        def write_is_enabled(self, value):
            return (
                self.write_one_data(
                    ("options", "is_enabled",),
                    value,
                )
            )

        def write_is_verbose_enabled(self, value):
            return (
                self.write_one_data(
                    ("options", "is_verbose_enabled",),
                    value,
                )
            )

        def write_log_level(self, value):
            return (
                self.write_one_data(
                    ("options", "log_level",),
                    value,
                )
            )

        def write_stack_level(self, value):
            return (
                self.write_one_data(
                    ("options", "stack_level",),
                    value,
                )
            )

        def write_target_filesystem_paths(self, value):
            return (
                self.write_one_data(
                    ("options", "target_filesystem_paths",),
                    value,
                )
            )


    _FileLogDataManager = __FileLogDataManager
    _allocate = lambda: None


def FileLogDataManager():
    if _FileLogDataManager is None:
        _allocate()

    return _FileLogDataManager
