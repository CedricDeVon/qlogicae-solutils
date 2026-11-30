__all__ = (
    "LogManager",
)

_LogManager = None
_ExternalDependencyManager = None

_logging = None
_FileLogManager = None
_ConsoleLogManager = None
_LogOptionsManager = None


def _allocate():
    global _allocate
    global _LogManager

    from .abstract_manager import AbstractManager

    class __LogManager:
        def __init__(self):
            super().__init__()

            self.construct()

        def __exit__(self, exc_type, exc_value, traceback):
            self.shutdown()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager
                
                global _logging
                global _FileLogManager
                global _ConsoleLogManager
                global _LogOptionsManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )

                _logging = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="logging",
                    )
                )
                _ConsoleLogManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.console_log_manager",
                        member="ConsoleLogManager",
                        is_member_callable=True,
                    )
                )
                _FileLogManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.file_log_manager",
                        member="FileLogManager",
                        is_member_callable=True,
                    )
                )
                _LogOptionsManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.log_options_manager",
                        member="LogOptionsManager",
                        is_member_callable=True,
                    )
                )

            return True

        def shutdown(self):
            _ConsoleLogManager().read_singleton().shutdown()
            _FileLogManager().read_singleton().shutdown()

            return True

        def log(
            self,
            message,
            console_options,
            file_options,
        ):
            _ConsoleLogManager().read_singleton().log(
                message,
                console_options,
            )

            _FileLogManager().read_singleton().log(
                message,
                file_options,
            )

            return message

        def log_debug(self, message):
            log_options_manager = (
                _LogOptionsManager()
                    .read_singleton()
            )
            console_log_manager = (
                _ConsoleLogManager()
                    .read_singleton()
            )
            file_log_manager = (
                _FileLogManager()
                    .read_singleton()
            )

            return self.log(
                message,
                log_options_manager.generate_modified_defaults(
                    console_log_manager.options,
                    log_level=_logging().DEBUG,
                ),
                log_options_manager.generate_modified_defaults(
                    file_log_manager.options,
                    log_level=_logging().DEBUG,
                ),
            )

        def log_info(self, message):
            log_options_manager = (
                _LogOptionsManager()
                    .read_singleton()
            )
            console_log_manager = (
                _ConsoleLogManager()
                    .read_singleton()
            )
            file_log_manager = (
                _FileLogManager()
                    .read_singleton()
            )

            return self.log(
                message,
                log_options_manager.generate_modified_defaults(
                    console_log_manager.options,
                    log_level=_logging().INFO,
                ),
                log_options_manager.generate_modified_defaults(
                    file_log_manager.options,
                    log_level=_logging().INFO,
                ),
            )

        def log_warning(self, message):
            log_options_manager = (
                _LogOptionsManager()
                    .read_singleton()
            )
            console_log_manager = (
                _ConsoleLogManager()
                    .read_singleton()
            )
            file_log_manager = (
                _FileLogManager()
                    .read_singleton()
            )
            
            return self.log(
                message,
                log_options_manager.generate_modified_defaults(
                    console_log_manager.options,
                    log_level=_logging().WARNING,
                ),
                log_options_manager.generate_modified_defaults(
                    file_log_manager.options,
                    log_level=_logging().WARNING,
                ),
            )

        def log_error(self, message):
            log_options_manager = (
                _LogOptionsManager()
                    .read_singleton()
            )
            console_log_manager = (
                _ConsoleLogManager()
                    .read_singleton()
            )
            file_log_manager = (
                _FileLogManager()
                    .read_singleton()
            )

            return self.log(
                message,
                log_options_manager.generate_modified_defaults(
                    console_log_manager.options,
                    log_level=_logging().ERROR,
                ),
                log_options_manager.generate_modified_defaults(
                    file_log_manager.options,
                    log_level=_logging().ERROR,
                ),
            )

        def log_critical(self, message):
            log_options_manager = (
                _LogOptionsManager()
                    .read_singleton()
            )
            console_log_manager = (
                _ConsoleLogManager()
                    .read_singleton()
            )
            file_log_manager = (
                _FileLogManager()
                    .read_singleton()
            )

            return self.log(
                message,
                log_options_manager.generate_modified_defaults(
                    console_log_manager.options,
                    log_level=_logging().CRITICAL,
                ),
                log_options_manager.generate_modified_defaults(
                    file_log_manager.options,
                    log_level=_logging().CRITICAL,
                ),
            )

    _LogManager = __LogManager
    _allocate = lambda: None


def LogManager():
    if _LogManager is None:
        _allocate()

    return _LogManager


# LogManager()
