__all__ = (
    "DatabaseCommandPluginManager",
)

_DatabaseCommandPluginManager = None

_DatabaseCommandPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _DatabaseCommandPluginManager

    from qlogicae_cor.v3.library.abstract_plugin_manager import AbstractPluginManager

    class __DatabaseCommandPluginManager(AbstractPluginManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from qlogicae_cor.v3.library.import_manager import (
                    ImportManager,
                )
                global _DatabaseCommandPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _DatabaseCommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.database_command_plugin_data_manager",
                            member="DatabaseCommandPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _DatabaseCommandPluginDataManager
            })

            return True


    _DatabaseCommandPluginManager = __DatabaseCommandPluginManager
    _allocate = lambda: None


def DatabaseCommandPluginManager():
    if _DatabaseCommandPluginManager is None:
        _allocate()

    return _DatabaseCommandPluginManager




