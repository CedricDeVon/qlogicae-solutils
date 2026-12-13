__all__ = (
    "WorkspaceCommandPluginManager",
)

_WorkspaceCommandPluginManager = None

_WorkspaceCommandPluginDataManager = None
_ImportManager = None


def _allocate():
    global _allocate
    global _WorkspaceCommandPluginManager

    from qlogicae_cor.v3.library.abstract_plugin_manager import AbstractPluginManager

    class __WorkspaceCommandPluginManager(AbstractPluginManager()):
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
                global _WorkspaceCommandPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _WorkspaceCommandPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_solutils.v1.library.workspace_command_plugin_data_manager",
                            member="WorkspaceCommandPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _WorkspaceCommandPluginDataManager
            })

            return True


    _WorkspaceCommandPluginManager = __WorkspaceCommandPluginManager
    _allocate = lambda: None


def WorkspaceCommandPluginManager():
    if _WorkspaceCommandPluginManager is None:
        _allocate()

    return _WorkspaceCommandPluginManager



