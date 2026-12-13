__all__ = (
    "FilesystemCommandPluginManager",
)

_FilesystemCommandPluginManager = None

_FilesystemCommandPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _FilesystemCommandPluginManager

    from qlogicae_cor.v3.library.abstract_plugin_manager import AbstractPluginManager

    class __FilesystemCommandPluginManager(AbstractPluginManager()):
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
                global _FilesystemCommandPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _FilesystemCommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.filesystem_command_plugin_data_manager",
                            member="FilesystemCommandPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FilesystemCommandPluginDataManager
            })

            return True


    _FilesystemCommandPluginManager = __FilesystemCommandPluginManager
    _allocate = lambda: None


def FilesystemCommandPluginManager():
    if _FilesystemCommandPluginManager is None:
        _allocate()

    return _FilesystemCommandPluginManager



