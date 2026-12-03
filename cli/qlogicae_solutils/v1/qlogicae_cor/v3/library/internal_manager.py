__all__ = (
    "InternalManager",
)

_InternalManager = None

def _allocate():
    global _allocate
    global _InternalManager

    from .abstract_manager import AbstractManager

    class __InternalManager(AbstractManager()):
        __slots__ = (
            "_is_import_pre_allocated",
            "_is_debug_console_log_enabled",
            "_is_debug_file_log_enabled",
            "_is_application_entry_method_try_catch_throw_enabled",
        )

        def __init__(self):
            super().__init__()

            self.construct()

        @property
        def is_import_pre_allocated(self):
            return self._is_import_pre_allocated

        @is_import_pre_allocated.setter
        def is_import_pre_allocated(self, value):
            if not isinstance(value, bool):
                raise TypeError("")

            self._is_import_pre_allocated = value

        @property
        def is_debug_console_log_enabled(self):
            return self._is_debug_console_log_enabled

        @is_debug_console_log_enabled.setter
        def is_debug_console_log_enabled(self, value):
            if not isinstance(value, bool):
                raise TypeError("")

            self._is_debug_console_log_enabled = value

        @property
        def is_debug_file_log_enabled(self):
            return self._is_debug_file_log_enabled

        @is_debug_file_log_enabled.setter
        def is_debug_file_log_enabled(self, value):
            if not isinstance(value, bool):
                raise TypeError("")

            self._is_debug_file_log_enabled = value

        @property
        def is_application_entry_method_try_catch_throw_enabled(self):
            return self._is_application_entry_method_try_catch_throw_enabled

        @is_application_entry_method_try_catch_throw_enabled.setter
        def is_application_entry_method_try_catch_throw_enabled(self, value):
            if not isinstance(value, bool):
                raise TypeError("")

            self._is_application_entry_method_try_catch_throw_enabled = value

        def construct(self):
            self._is_import_pre_allocated = False
            self._is_debug_console_log_enabled = False
            self._is_debug_file_log_enabled = False
            self._is_application_entry_method_try_catch_throw_enabled = True

            return True

        def read_is_import_pre_allocated(self):
            return self._is_import_pre_allocated

        def read_is_debug_console_log_enabled(self):
            return self._is_debug_console_log_enabled

        def read_is_debug_file_log_enabled(self):
            return self._is_debug_file_log_enabled

        def read_is_application_entry_method_try_catch_throw_enabled(self):
            return self._is_application_entry_method_try_catch_throw_enabled


    _InternalManager = __InternalManager
    _allocate = lambda: None


def InternalManager():
    if _InternalManager is None:
        _allocate()

    return _InternalManager


# InternalManager()

