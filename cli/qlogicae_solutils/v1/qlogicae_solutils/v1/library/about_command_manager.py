__all__ = (
    "AboutCommandManager",
)

_AboutCommandManager = None
_ImportManager = None

_KwargsManager = None
_BuildPluginDataManager = None


def _allocate():
    global _allocate
    global _AboutCommandManager

    from qlogicae_cor.v3.library.abstract_manager import AbstractManager
    from qlogicae_cor.v3.library.decorator_manager import DecoratorManager

    class __AboutCommandManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from qlogicae_cor.v3.library.import_manager import (
                    ImportManager,
                )

                global _KwargsManager
                global _BuildPluginDataManager

                _ImportManager = (
                    ImportManager()
                )
                _BuildPluginDataManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.build_plugin_data_manager",
                            member="BuildPluginDataManager",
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

        @DecoratorManager().read_singleton().application_method_wrapper({
            "file_reference": __file__
        })
        def run_about_show_properties_command(self, arguments):
            self.throw_if_invalid_instance(arguments, (dict, object))
            self.throw_if_undefined(arguments)

            kwargs_manager = (
                _KwargsManager()
                    .read_singleton()
            )

            kwargs = (
                kwargs_manager
                    .format_data(
                        arguments,
                        { "names": tuple() },
                    )
            )

            names = (
                kwargs.get("names")
            )

            build_plugin_data_manager = (
                _BuildPluginDataManager()
                    .read_singleton()
            )

            properties = (
                build_plugin_data_manager
                    .read_properties()
            )
            result = True
            if not names:
                for key, value in properties.items():
                    print(f"{key} - {value}")

            else:
                for name in names:
                    if not name or name not in properties:
                        continue

                    print(
                        build_plugin_data_manager.read_property(
                            name
                        )
                    )

            return result


    _AboutCommandManager = __AboutCommandManager
    _allocate = lambda: None


def AboutCommandManager():
    if _AboutCommandManager is None:
        _allocate()

    return _AboutCommandManager
