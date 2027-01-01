__all__ = (
    "FilesystemTreeManager",
)

_FilesystemTreeManager = None
_ImportManager = None

_pathlib = None
_FileEntityFilesystemTreeSetupOptions = None
_FolderEntityFilesystemTreeSetupOptions = None


def _allocate():
    global _allocate
    global _FilesystemTreeManager

    from .abstract_manager import AbstractManager

    class __FilesystemTreeManager(AbstractManager()):
        __slots__ = ()

        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _pathlib
                global _FileEntityFilesystemTreeSetupOptions
                global _FolderEntityFilesystemTreeSetupOptions

                _ImportManager = (
                    ImportManager
                )

                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib",
                    )
                )
                _FileEntityFilesystemTreeSetupOptions = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.file_entity_filesystem_tree_setup_options",
                        member="FileEntityFilesystemTreeSetupOptions",
                        is_member_callable=True,
                    )
                )
                _FolderEntityFilesystemTreeSetupOptions = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.folder_entity_filesystem_tree_setup_options",
                        member="FolderEntityFilesystemTreeSetupOptions",
                        is_member_callable=True,
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def setup_filesystem_tree(
            self,
            parent_path,
            entities,
        ):
            self.throw_if_invalid_instance(parent_path, (str, _pathlib().Path))
            self.throw_if_invalid_instance(entities, (tuple, list))

            path = _pathlib().Path(parent_path)

            self.throw_if_invalid(not path.exists(), f"path '{path}' does not exist")

            path.mkdir(
                parents=True,
                exist_ok=True,
            )

            for entity in entities:
                if entity is None:
                    continue

                entity_path = path / entity.name

                if isinstance(
                    entity,
                    _FolderEntityFilesystemTreeSetupOptions(),
                ):
                    entity_path.mkdir(
                        parents=True,
                        exist_ok=True,
                    )

                    self._setup_filesystem_tree(
                        entity_path,
                        entity,
                    )

                elif isinstance(
                    entity,
                    _FileEntityFilesystemTreeSetupOptions(),
                ):
                    if not entity_path.exists():
                        entity_path.write_text(
                            entity.content,
                            encoding=entity.encoding,
                        )

                else:
                    raise ValueError("")

            return True

        @AbstractManager().apply_method_decorator()
        def _setup_filesystem_tree(
            self,
            parent_path,
            options,
        ):
            self.throw_if_invalid_instance(
                parent_path,
                (str, _pathlib().Path)
            )
            self.throw_if_invalid_instance(
                options,
                (_FolderEntityFilesystemTreeSetupOptions())
            )

            path = _pathlib().Path(parent_path)

            self.throw_if_invalid(
                not path.exists(),
                f"path '{path}' does not exist"
            )

            path.mkdir(
                parents=True,
                exist_ok=True,
            )

            for entity in options.entities or []:
                entity_path = path / entity.name

                if isinstance(
                    entity,
                    _FolderEntityFilesystemTreeSetupOptions(),
                ):
                    entity_path.mkdir(
                        parents=True,
                        exist_ok=True,
                    )

                    self._setup_filesystem_tree(
                        entity_path,
                        entity,
                    )

                elif isinstance(
                    entity,
                    _FileEntityFilesystemTreeSetupOptions(),
                ):
                    if not entity_path.exists():
                        entity_path.write_text(
                            entity.content,
                            encoding=entity.encoding,
                        )


    _FilesystemTreeManager = __FilesystemTreeManager
    _allocate = lambda: None


def FilesystemTreeManager():
    if _FilesystemTreeManager is None:
        _allocate()

    return _FilesystemTreeManager


# FilesystemTreeManager()
