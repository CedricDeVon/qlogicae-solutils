__all__ = (
    "FilesystemTemplatePluginManager",
)

_FilesystemTemplatePluginManager = None

_FilesystemTemplatePluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _FilesystemTemplatePluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __FilesystemTemplatePluginManager(AbstractPluginManager()):
        __slots__ = ()

        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _FilesystemTemplatePluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _FilesystemTemplatePluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.filesystem_template_plugin_data_manager",
                            member="FilesystemTemplatePluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _FilesystemTemplatePluginDataManager
            })

            return True


    _FilesystemTemplatePluginManager = __FilesystemTemplatePluginManager
    _allocate = lambda: None


def FilesystemTemplatePluginManager():
    if _FilesystemTemplatePluginManager is None:
        _allocate()

    return _FilesystemTemplatePluginManager


