__all__ = (
    "AboutCommandPluginManager",
)

_AboutCommandPluginManager = None

_AboutCommandPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _AboutCommandPluginManager

    from qlogicae_cor.v3.library.abstract_plugin_manager import AbstractPluginManager

    class __AboutCommandPluginManager(AbstractPluginManager()):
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
                global _AboutCommandPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _AboutCommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.about_command_plugin_data_manager",
                            member="AboutCommandPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _AboutCommandPluginDataManager
            })

            return True


    _AboutCommandPluginManager = __AboutCommandPluginManager
    _allocate = lambda: None


def AboutCommandPluginManager():
    if _AboutCommandPluginManager is None:
        _allocate()

    return _AboutCommandPluginManager




