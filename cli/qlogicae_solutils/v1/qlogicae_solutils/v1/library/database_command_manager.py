__all__ = (
    "DatabaseCommandManager",
)

_DatabaseCommandManager = None
_ImportManager = None

_KwargsManager = None
_ValueCacheStorageManager = None
_ConsoleTreeDisplayManager = None


def _allocate():
    global _allocate
    global _DatabaseCommandManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager

    class __DatabaseCommandManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from qlogicae_cor.v3.library.import_manager import (
                    ImportManager,
                )

                global _KwargsManager
                global _ValueCacheStorageManager
                global _ConsoleTreeDisplayManager

                _ImportManager = (
                    ImportManager()
                )
                _ValueCacheStorageManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.value_cache_storage_manager",
                            member="ValueCacheStorageManager",
                            is_member_callable=True,
                        )
                )
                _ConsoleTreeDisplayManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.console_tree_display_manager",
                            member="ConsoleTreeDisplayManager",
                            is_member_callable=True,
                        )
                )
                _KwargsManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.kwargs_manager",
                            member="KwargsManager",
                            is_member_callable=True,
                        )
                )
            return True

        @AbstractManager().apply_method_decorator()
        def run_database_view_value_cache_command(self, arguments):
            self.throw_if_invalid_instance(arguments, (dict, object))
            self.throw_if_undefined(arguments)

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )
            console_tree_display_manager = (
                _ConsoleTreeDisplayManager()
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
            data = {}
            if key_path:
                data = (
                    console_tree_display_manager
                        .display_tree({
                            "data": (
                                value_cache_storage_manager
                                    .read_one_data(
                                        key_path=key_path
                                    )
                            )
                        })                          
                )

            else:
                data = (
                    console_tree_display_manager
                        .display_tree({
                            "data": (
                                value_cache_storage_manager
                                    .read_all_data()
                            )
                        })                    
                )

            return data


    _DatabaseCommandManager = __DatabaseCommandManager
    _allocate = lambda: None


def DatabaseCommandManager():
    if _DatabaseCommandManager is None:
        _allocate()

    return _DatabaseCommandManager
