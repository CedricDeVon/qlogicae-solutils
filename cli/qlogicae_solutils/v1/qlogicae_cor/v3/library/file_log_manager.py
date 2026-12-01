__all__ = (
    "FileLogManager",
)

_FileLogManager = None
_ExternalDependencyManager = None

_queue = None
_logging = None
_pathlib = None
_LogFormat = None
_LogOptions = None
_logging_handlers = None
_LogOptionsManager = None
_EnumConversionValue = None
_LogLevelEnumManager = None
_TextEncodingDataManager = None


def _allocate():
    global _allocate
    global _FileLogManager

    from .abstract_manager import AbstractManager

    class __FileLogManager(AbstractManager()):
        __slots__ = (
            "logger",
            "_cache",
            "listener",
            "_options",
            "log_queue",
            "file_handlers",
            "queue_handler",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        def __exit__(self, exc_type, exc_value, traceback):
            self.shutdown()

        @property
        def options(self):
            return self._options

        @options.setter
        def options(self, value):
            self._options = value

        def log_with_options(self, message, options):
            if not options.is_enabled:
                return message

            if options.is_verbose_enabled:
                self.logger.log(
                    options.log_level,
                    str(message).strip(),
                    stacklevel=options.stack_level,
                )
            else:
                for current_file_path in self.file_handlers:
                    with _pathlib().Path.open(
                        current_file_path,
                        "a",
                        encoding=_TextEncodingDataManager().selected_encoding,
                    ) as file:
                        file.write(
                            f"{str(message).strip()}\n"
                        )

            return message

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _queue
                global _logging
                global _pathlib
                global _LogFormat
                global _LogOptions
                global _logging_handlers
                global _LogOptionsManager
                global _EnumConversionValue
                global _LogLevelEnumManager
                global _TextEncodingDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )

                _logging = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="logging",
                    )
                )
                _queue = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="queue",
                    )
                )
                _logging_handlers = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="logging.handlers",
                    )
                )
                _pathlib = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="pathlib",
                    )
                )
                _TextEncodingDataManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.text_encoding_data_manager",
                        member="TextEncodingDataManager",
                        is_member_callable=True,
                    )
                )
                _LogFormat = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.log_format",
                        member="LogFormat",
                        is_member_callable=True,
                    )
                )
                _LogOptions = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.log_options",
                        member="LogOptions",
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
                _LogLevelEnumManager = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.log_level_enum_manager",
                        member="LogLevelEnumManager",
                        is_member_callable=True,
                    )
                )
                _EnumConversionValue = (
                    _ExternalDependencyManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.enum_conversion_value",
                        member="EnumConversionValue",
                        is_member_callable=True,
                    )
                )

            self.logger = _logging().getLogger("file-logger")
            self.logger.setLevel(_logging().DEBUG)
            self.logger.propagate = False
            self.logger.handlers.clear()

            self.file_handlers = {}

            self.log_queue = _queue().Queue()

            self.queue_handler = _logging_handlers().QueueHandler(
                self.log_queue,
            )

            self.logger.addHandler(
                self.queue_handler,
            )

            self.listener = _logging_handlers().QueueListener(
                self.log_queue,
            )

            self.listener.start()

            self._options = _LogOptions()()
            self._cache = []

            return True

        def setup(self, kwargs):
            if not isinstance(kwargs, (dict)):
                return True

            self._options = (
                kwargs.get(
                    "options",
                    _LogOptions()()
                ) or _LogOptions()()
            )


            target_filesystem_paths = (
                self._options.target_filesystem_paths or tuple()
            )
            for target_filesystem_path in target_filesystem_paths:
                if not target_filesystem_path:
                    continue

                self.add_file_output(
                    target_filesystem_path
                )

            return True

        def shutdown(self):
            self.log_cached()

            self.listener.stop()

            for handler in self.file_handlers.values():
                handler.close()

            self.file_handlers.clear()

            return True

        def cache_log(self, message, log_level):
            log_level_enum_manager = (
                _LogLevelEnumManager()
                    .read_singleton()
            )
            EnumConversionValue = (
                _EnumConversionValue()
            )

            self._cache.append(
                (
                    message,
                    _LogOptionsManager().read_singleton().generate_modified_defaults(
                        self._options,
                        log_level=(
                            log_level_enum_manager
                                .convert_value(
                                    log_level,
                                    EnumConversionValue.CUSTOM
                                )
                        ),
                    ),
                )
            )

            return message

        def log_cached(self):
            for message, options in self._cache:
                self.log_with_options(
                    message,
                    options,
                )

            self._cache.clear()

            return True

        def log(self, message, log_level):
            log_level_enum_manager = (
                _LogLevelEnumManager()
                    .read_singleton()
            )
            EnumConversionValue = (
                _EnumConversionValue()
            )

            return self.log_with_options(
                message,
                _LogOptionsManager().read_singleton().generate_modified_defaults(
                    self._options,
                    log_level=(
                        log_level_enum_manager
                            .convert_value(
                                log_level,
                                EnumConversionValue.CUSTOM
                            )
                    ),
                ),
            )

        def log_debug(self, message):
            return self.log_with_options(
                message,
                _LogOptionsManager().read_singleton().generate_modified_defaults(
                    self._options,
                    log_level=_logging().DEBUG,
                ),
            )

        def log_info(self, message):
            return self.log_with_options(
                message,
                _LogOptionsManager().read_singleton().generate_modified_defaults(
                    self._options,
                    log_level=_logging().INFO,
                ),
            )

        def log_warning(self, message):
            return self.log_with_options(
                message,
                _LogOptionsManager().read_singleton().generate_modified_defaults(
                    self._options,
                    log_level=_logging().WARNING,
                ),
            )

        def log_error(self, message):
            return self.log_with_options(
                message,
                _LogOptionsManager().read_singleton().generate_modified_defaults(
                    self._options,
                    log_level=_logging().ERROR,
                ),
            )

        def log_critical(self, message):
            return self.log_with_options(
                message,
                _LogOptionsManager().read_singleton().generate_modified_defaults(
                    self._options,
                    log_level=_logging().CRITICAL,
                ),
            )

        def rebuild_listener(self):
            self.listener.stop()

            self.listener = _logging_handlers().QueueListener(
                self.log_queue,
                *self.file_handlers.values(),
            )

            self.listener.start()

            return True

        def add_file_output(self, file_path):
            path = _pathlib().Path(file_path).resolve()

            if path in self.file_handlers:
                return False

            path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            handler = _logging().FileHandler(
                path,
                encoding=(
                    _TextEncodingDataManager()
                        .read_singleton()
                        .read_selected_encoding_type()
                ),
            )

            handler.setFormatter(
                _LogFormat()(),
            )

            self.file_handlers[path] = handler
            self.rebuild_listener()

            return True

        def remove_file_output(self, file_path):
            path = _pathlib().Path(file_path).resolve()

            handler = self.file_handlers.get(path)

            if handler is None:
                return False

            handler.close()

            del self.file_handlers[path]

            self.rebuild_listener()

            return True

        def clear_file_outputs(self):
            for handler in self.file_handlers.values():
                handler.close()

            self.file_handlers.clear()

            self.rebuild_listener()

            self._cache.clear()

            return True


    _FileLogManager = __FileLogManager
    _allocate = lambda: None


def FileLogManager():
    if _FileLogManager is None:
        _allocate()

    return _FileLogManager


# FileLogManager()
