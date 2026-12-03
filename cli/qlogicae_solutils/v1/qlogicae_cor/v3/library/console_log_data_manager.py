__all__ = (
    "ConsoleLogDataManager",
)

_ConsoleLogDataManager = None
_ExternalDependencyManager = None

_ConsoleLogFormat = None


def _allocate():
    global _allocate
    global _ConsoleLogDataManager

    from .base_data_manager import BaseDataManager

    class __ConsoleLogDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "console_log"
            })

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _ConsoleLogFormat

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _ConsoleLogFormat = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_log_format",
                            member="ConsoleLogFormat",
                            is_member_callable=True,
                        )
                )

            return True


        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "format_class": (
                            _ConsoleLogFormat()
                        ),
                        "options": {
                            "is_enabled": False,
                            "is_verbose_enabled": True,
                            "log_level": 10,
                            "stack_level": 3,
                        }
                    }
                })
            )

        def read_format_class(self):
            return (
                self.read_one_data(
                    ("format_class",),
                ) or _ConsoleLogFormat()
            )

        def write_format_class(self, value):
            return (
                self.write_one_data(
                    ("format_class",),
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


    _ConsoleLogDataManager = __ConsoleLogDataManager
    _allocate = lambda: None


def ConsoleLogDataManager():
    if _ConsoleLogDataManager is None:
        _allocate()

    return _ConsoleLogDataManager
