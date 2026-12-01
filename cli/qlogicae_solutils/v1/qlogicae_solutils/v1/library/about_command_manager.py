__all__ = (
    "AboutCommandManager",
)

_AboutCommandManager = None
_ExternalDependencyManager = None

_KwargsManager = None
_BuildDataManager = None


def _allocate():
    global _allocate
    global _AboutCommandManager

    from qlogicae_cor.v3.library.abstract_manager import (
        AbstractManager
    )
    from qlogicae_cor.v3.library.decorator_manager import (
        DecoratorManager
    )

    class __AboutCommandManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        @DecoratorManager().read_singleton().standard_method_wrapper({
            "file_reference": __file__
        })
        def construct(self):
            global _ExternalDependencyManager   

            if not _ExternalDependencyManager:                
                from qlogicae_cor.v3.library.external_dependency_manager import (
                    ExternalDependencyManager    
                )

                global _KwargsManager
                global _BuildDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )
                _BuildDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.build_data_manager",
                            member="BuildDataManager",
                            is_member_callable=True,
                        )
                )
                _KwargsManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(                    
                            path="qlogicae_cor.v3.library.kwargs_manager",
                            member="KwargsManager",
                            is_member_callable=True,
                        )
                )

            return True

        @DecoratorManager().read_singleton().standard_method_wrapper({
            "file_reference": __file__
        })
        def run_about_show_properties_command(self, arguments):
            if not isinstance(arguments, (dict, object)) or not arguments:
                raise TypeError("")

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

            build_data_manager = (
                _BuildDataManager()
                    .read_singleton()
            )

            properties = (
                build_data_manager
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
                        build_data_manager.read_one_data(
                            (name,)
                        )
                    )

            return result


    _AboutCommandManager = __AboutCommandManager
    _allocate = lambda: None


def AboutCommandManager():
    if _AboutCommandManager is None:
        _allocate()

    return _AboutCommandManager
