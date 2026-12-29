__all__ = (
    "FilesystemTemplateManager",
)

_FilesystemTemplateManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _FilesystemTemplateManager

    from .abstract_manager import AbstractManager

    class __FilesystemTemplateManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                _ImportManager = (
                    ImportManager
                )

            return True


    _FilesystemTemplateManager = __FilesystemTemplateManager
    _allocate = lambda: None


def FilesystemTemplateManager():
    if _FilesystemTemplateManager is None:
        _allocate()

    return _FilesystemTemplateManager


# FilesystemTemplateManager()


