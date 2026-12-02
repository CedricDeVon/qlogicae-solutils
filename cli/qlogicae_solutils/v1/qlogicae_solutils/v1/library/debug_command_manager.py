__all__ = (
    "DebugCommandManager",
)

_DebugCommandManager = None
_ExternalDependencyManager = None

_KwargsManager = None
_ConsoleDisplayManager = None
_ValueCacheStorageManager = None


def _allocate():
    global _allocate
    global _DebugCommandManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager
    from qlogicae_cor.v3.library.decorator_manager import DecoratorManager

    class __DebugCommandManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager,
                )

                global _KwargsManager
                global _ConsoleDisplayManager
                global _ValueCacheStorageManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _ValueCacheStorageManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.value_cache_storage_manager",
                            member="ValueCacheStorageManager",
                            is_member_callable=True,
                        )
                )
                _KwargsManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.kwargs_manager",
                            member="KwargsManager",
                            is_member_callable=True,
                        )
                )
                _ConsoleDisplayManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_display_manager",
                            member="ConsoleDisplayManager",
                            is_member_callable=True,
                        )
                )

            return True

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_debug_view_value_cache_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        { "key_path": tuple() },
                    )
            )

            key_path = (
                kwargs.get("key_path")
            )

            value_cache_storage_manager = (
                _ValueCacheStorageManager()
                    .read_singleton()
            )
            # console_display_manager = (
            #     _ConsoleDisplayManager()
            #         .read_singleton()
            # )

            data = {}
            if key_path:
                data = (
                    value_cache_storage_manager
                        .read_one_data(
                            key_path=key_path
                        )
                )

            else:
                data = (
                    value_cache_storage_manager
                        .read_all_data()
                )

            print(
                data
            )
            # console_display_manager.display_object_tree({
            #     "data": data
            # })

            return True


    _DebugCommandManager = __DebugCommandManager
    _allocate = lambda: None


def DebugCommandManager():
    if _DebugCommandManager is None:
        _allocate()

    return _DebugCommandManager
