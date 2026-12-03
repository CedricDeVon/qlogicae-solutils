__all__ = (
    "DebugManager",
)

_DebugManager = None
_ExternalDependencyManager = None

_FileLogManager = None
_DebugDataManager = None


def _allocate():
    global _allocate
    global _DebugManager

    from .abstract_manager import AbstractManager

    class __DebugManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager

                global _FileLogManager
                global _DebugDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                # _FileLogManager = (
                #     _ExternalDependencyManager()
                #         .read_singleton()
                #         .import_module(
                #             path="qlogicae_cor.v3.library.file_log_manager",
                #             member="FileLogManager",
                #             is_member_callable=True,
                #         )
                # )
                # _DebugDataManager = (
                #     _ExternalDependencyManager()
                #         .read_singleton()
                #         .import_module(
                #             path="qlogicae_cor.v3.library.debug_data_manager",
                #             member="DebugDataManager",
                #             is_member_callable=True,
                #         )
                # )

            return True

        def shutdown(self):
            return True
            # file_log_manager = (
            #     _FileLogManager()
            #         .read_singleton()
            # )
            # result = (
            #     file_log_manager.shutdown()
            # )

            # return (
            #     result
            # )

        def run_checkpoint(self, kwargs):
            return True
            # if not isinstance(kwargs, (dict)):
            #     raise TypeError("")

            # debug_data_manager = (
            #     _DebugDataManager()
            #         .read_singleton()
            # )
            # if (
            #     not debug_data_manager
            #         .read_is_enabled()
            # ):
            #     return True

            # file_log_manager = (
            #     _FileLogManager()
            #         .read_singleton()
            # )

            # log_level = (
            #     kwargs.get(
            #         "log_level",
            #         "debug",
            #     ) or "debug"
            # )

            # result = True
            # result = file_log_manager.cache_log(
            #     self.write_file_log_message(kwargs),
            #     log_level,
            # )

            # return result

        def write_file_log_message(self, kwargs):
            return {}
            # if not isinstance(kwargs, (dict)):
            #     raise TypeError("")

            # message = (
            #     kwargs.get(
            #         "message",
            #         "",
            #     ) or ""
            # )
            # method_reference = (
            #     kwargs.get(
            #         "method_reference",
            #         None,
            #     ) or None
            # )
            # decorator_reference = (
            #     kwargs.get(
            #         "decorator_reference",
            #         None,
            #     ) or None
            # )
            # class_reference = (
            #     kwargs.get(
            #         "class_reference",
            #         None,
            #     ) or None
            # )
            # file_reference = (
            #     kwargs.get(
            #         "file_reference",
            #         None,
            #     ) or None
            # )

            # return (
            #     f"{f"{message} | " if message else ""}"
            #     f"{f"{method_reference} | " if method_reference else ""}"
            #     f"{f"{decorator_reference} | " if decorator_reference else ""}"
            #     f"{f"{class_reference} | " if class_reference else ""}"
            #     f"{f"{file_reference}" if file_reference else ""}"
            # )



    _DebugManager = __DebugManager
    _allocate = lambda: None


def DebugManager():
    if _DebugManager is None:
        _allocate()

    return _DebugManager


# DebugManager()

# Requirements
# - nanosecond start and end
# - readable start and end
# - nanosecond duration
# - readable duration
# - RSS peak during checkpoint
# - RSS change during checkpoint

# _TimestampManager = (
#     _ExternalDependencyManager()
#         .read_singleton()
#         .import_module(
#             path="qlogicae_cor.v3.library.timestamp_manager",
#             member="TimestampManager",
#             is_member_callable=True,
#         )
# )
# _RuntimeMemoryManager = (
#     _ExternalDependencyManager()
#         .read_singleton()
#         .import_module(
#             path="qlogicae_cor.v3.library.runtime_memory_manager",
#             member="RuntimeMemoryManager",
#             is_member_callable=True,
#         )
# )
