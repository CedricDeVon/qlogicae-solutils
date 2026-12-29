__all__ = (
    "ScriptProcessPluginManager",
)

_ImportManager = None
_ScriptProcessPluginManager = None

_ScriptProcessPluginDataManager = None


def _allocate():
    global _allocate
    global _ScriptProcessPluginManager

    from .abstract_plugin_manager import AbstractPluginManager

    class __ScriptProcessPluginManager(AbstractPluginManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractPluginManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _ScriptProcessPluginDataManager

                _ImportManager = (
                    ImportManager
                )
                _ScriptProcessPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.script_process_plugin_data_manager",
                            member="ScriptProcessPluginDataManager",
                            is_member_callable=True,
                        )
                )

            self.base_construct({
                "data_manager": _ScriptProcessPluginDataManager,
                "required_plugins_before_on_setup": {
                    "qlogicae_cor_v3_build",
                    "qlogicae_cor_v3_text_encoding",
                },
            })

            return True


    _ScriptProcessPluginManager = __ScriptProcessPluginManager
    _allocate = lambda: None


def ScriptProcessPluginManager():
    if _ScriptProcessPluginManager is None:
        _allocate()

    return _ScriptProcessPluginManager




