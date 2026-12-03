__all__ = (
    "FileLogFormat",
)

_FileLogFormat = None
_ExternalDependencyManager = None

_logging = None
_TimestampManager = None


def _allocate():
    global _allocate
    global _logging
    global _FileLogFormat
    global _TimestampManager
    global _ExternalDependencyManager

    from .external_dependency_manager import ExternalDependencyManager

    if not _ExternalDependencyManager:
        _ExternalDependencyManager = (
            ExternalDependencyManager()
        )
        _logging = (
            _ExternalDependencyManager()
                .read_singleton()
                .import_module(
                    path="logging",
                )
        )
        _TimestampManager = (
            _ExternalDependencyManager()
                .read_singleton()
                .import_module(
                    path="qlogicae_cor.v3.library.timestamp_manager",
                    member="TimestampManager",
                    is_member_callable=True,
                )
        )

    class __FileLogFormat(_logging().Formatter):
        def __init__(self):
            super().__init__()

        def format(self, record):
            timestamp = (
                _TimestampManager()
                    .read_singleton()
                    .generate_current_timestamp()
            )

            return (
                {
                    "timestamp": timestamp,
                    "level_name": record.levelname,
                    "message": record.getMessage(),
                }
            )

    _FileLogFormat = __FileLogFormat
    _allocate = lambda: None


def FileLogFormat():
    if _FileLogFormat is None:
        _allocate()

    return _FileLogFormat


# FileLogFormat()
