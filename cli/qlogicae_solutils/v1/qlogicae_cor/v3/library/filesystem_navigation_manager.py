__all__ = (
    "FilesystemNavigationManager",
)

_FilesystemNavigationManager = None
_ImportManager = None

_os = None
_pathlib = None
_FilesystemNavigationPluginDataManager = None


def _allocate():
    global _allocate
    global _FilesystemNavigationManager

    from .abstract_manager import AbstractManager

    class __FilesystemNavigationManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _os
                global _pathlib
                global _FilesystemNavigationPluginDataManager

                _ImportManager = (
                    ImportManager()
                )

                _os = (
                    _ImportManager().read_singleton().import_module(
                        path="os"
                    )
                )
                _pathlib = (
                    _ImportManager().read_singleton().import_module(
                        path="pathlib"
                    )
                )
                _FilesystemNavigationPluginDataManager = (
                    _ImportManager().read_singleton().import_module(
                        path="qlogicae_cor.v3.library.filesystem_navigation_plugin_data_manager",
                        member="FilesystemNavigationPluginDataManager",
                        is_member_callable=True
                    )
                )

            return True

        def navigate(self, filesystem_path):
            if not isinstance(filesystem_path, (str, _pathlib().Path)):
                raise TypeError("")

            filesystem_navigation_plugin_data_manager = (
                _FilesystemNavigationPluginDataManager()
                    .read_singleton()
            )

            filesystem_current_executing_filesystem_path = (
                filesystem_navigation_plugin_data_manager
                    .read_current_executing_filesystem_path()
            )

            if (
                filesystem_path is
                filesystem_current_executing_filesystem_path
            ):
                return True

            filesystem_navigation_plugin_data_manager.write_previous_executing_filesystem_path(
                filesystem_current_executing_filesystem_path
            )

            filesystem_path = (
                _pathlib()
                    .Path(filesystem_path)
                    .expanduser()
                    .resolve()
            )

            filesystem_navigation_plugin_data_manager.write_current_executing_filesystem_path(
                filesystem_path
            )

            _os().chdir(
                filesystem_path
            )

            return True


    _FilesystemNavigationManager = __FilesystemNavigationManager
    _allocate = lambda: None


def FilesystemNavigationManager():
    if _FilesystemNavigationManager is None:
        _allocate()

    return _FilesystemNavigationManager

# FilesystemNavigationManager().read_singleton()
