__all__ = (
    "DecoratorManager",
)

_DecoratorManager = None
_ImportManager = None

_functools = None
_InternalPackageConfigurationManager = None


def _allocate():
    global _allocate
    global _DecoratorManager

    from .abstract_manager import AbstractManager

    class __DecoratorManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager
                
                global _functools
                global _InternalPackageConfigurationManager

                _ImportManager = (
                    ImportManager()
                )

                _functools = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="functools"
                        )
                )
                _InternalPackageConfigurationManager = (
                    _ImportManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.internal_package_configuration_manager",
                            member="InternalPackageConfigurationManager",
                            is_member_callable=True,
                        )
                )

            return True

        @classmethod
        def application_entry_wrapper(cls, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            internal_package_configuration_manager = (
                _InternalPackageConfigurationManager()
                    .read_singleton()
            )

            def decorator(method):
                @_functools().wraps(method)
                def wrapper(*args, **kwargs):
                    result = True
                    
                    try:
                        result = method(*args, **kwargs) and result

                    except Exception as exception:
                        if (
                            internal_package_configuration_manager
                                .read_is_try_catch_throw_enabled()
                        ):
                            raise exception

                        else:
                            internal_package_configuration_manager.display_on_throw_output(
                                exception
                            )

                        return 1
                    
                    return result

                return wrapper

            return decorator

        @classmethod
        def application_method_wrapper(cls, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            def decorator(method):
                @_functools().wraps(method)
                def wrapper(*args, **kwargs):
                    result = None
                    result = method(*args, **kwargs)
                    return result

                return wrapper

            return decorator


    _DecoratorManager = __DecoratorManager
    _allocate = lambda: None


def DecoratorManager():
    if _DecoratorManager is None:
        _allocate()

    return _DecoratorManager

# DecoratorManager().read_singleton()
