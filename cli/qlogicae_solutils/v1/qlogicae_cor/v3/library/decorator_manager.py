__all__ = (
    "DecoratorManager",
)

_DecoratorManager = None
_ExternalDependencyManager = None

_functools = None
_DebugManager = None
_DebugDataManager = None


def _allocate():
    global _allocate
    global _DecoratorManager

    from .abstract_manager import AbstractManager

    class __DecoratorManager(AbstractManager()):
        def __init__(self):
            super().__init__()

            self.construct()

        def construct(self):
            global _ExternalDependencyManager

            if not _ExternalDependencyManager:
                from .external_dependency_manager import ExternalDependencyManager
                global _functools
                global _DebugManager
                global _DebugDataManager

                _ExternalDependencyManager = (
                    ExternalDependencyManager()
                )

                _functools = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="functools"
                        )
                )
                _DebugManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.debug_manager",
                            member="DebugManager",
                            is_member_callable=True,
                        )
                )
                _DebugDataManager = (
                    _ExternalDependencyManager()
                        .read_singleton()
                        .import_module(
                            path="qlogicae_cor.v3.library.debug_data_manager",
                            member="DebugDataManager",
                            is_member_callable=True,
                        )
                )

            return True

        @classmethod
        def manager_method_wrapper(cls, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            file_reference = (
                kwargs.get(
                    "file_reference",
                    None
                ) or None
            )

            debug_data_manager = (
                _DebugDataManager()
                    .read_singleton()
            )

            def decorator(method):
                @_functools().wraps(method)
                def wrapper(*args, **kwargs):
                    class_reference = (
                        type(args[0])
                        if args
                        else None
                    )

                    is_debugging_checkpoint_enabled = (
                        debug_data_manager
                            .read_is_enabled()
                    )
                    result = None
                    try:
                        if is_debugging_checkpoint_enabled:
                            debug_manager = (
                                _DebugManager().read_singleton()
                            )
                            debug_manager.run_checkpoint({
                                "method_reference": method,
                                "file_reference": file_reference,
                                "class_reference": class_reference,
                                "decorator_reference": cls.manager_method_wrapper,
                                "log_level": "debug",
                                "message": "Start",
                            })

                        result = method(*args, **kwargs)

                        if is_debugging_checkpoint_enabled:
                            debug_manager = (
                                _DebugManager().read_singleton()
                            )
                            debug_manager.run_checkpoint({
                                "method_reference": method,
                                "file_reference": file_reference,
                                "class_reference": class_reference,
                                "decorator_reference": cls.manager_method_wrapper,
                                "log_level": "debug",
                                "message": "End",
                            })

                    except Exception as exception:
                        if is_debugging_checkpoint_enabled:
                            debug_manager = (
                                _DebugManager().read_singleton()
                            )
                            debug_manager.run_checkpoint({
                                "method_reference": method,
                                "file_reference": file_reference,
                                "class_reference": class_reference,
                                "decorator_reference": cls.manager_method_wrapper,
                                "log_level": "error",
                                "message": (
                                    f"{type(exception).__name__} "
                                    f"{type(exception)} "
                                    f"{exception.args} "
                                    f"{repr(exception)}"
                                ),
                            })

                        raise exception

                    return result

                return wrapper

            return decorator

        @classmethod
        def application_method_wrapper(cls, kwargs):
            if not isinstance(kwargs, (dict)):
                raise TypeError("")

            file_reference = (
                kwargs.get(
                    "file_reference",
                    None
                ) or None
            )

            debug_data_manager = (
                _DebugDataManager()
                    .read_singleton()
            )

            def decorator(method):
                @_functools().wraps(method)
                def wrapper(*args, **kwargs):
                    class_reference = (
                        type(args[0])
                        if args
                        else None
                    )

                    is_debugging_checkpoint_enabled = (
                        debug_data_manager
                            .read_is_enabled()
                    )
                    result = None
                    try:
                        if is_debugging_checkpoint_enabled:
                            debug_manager = (
                                _DebugManager().read_singleton()
                            )
                            debug_manager.run_checkpoint({
                                "method_reference": method,
                                "file_reference": file_reference,
                                "class_reference": class_reference,
                                "decorator_reference": cls.application_method_wrapper,
                                "log_level": "debug",
                                "message": "Start",
                            })

                        result = method(*args, **kwargs)

                        if is_debugging_checkpoint_enabled:
                            debug_manager = (
                                _DebugManager().read_singleton()
                            )
                            debug_manager.run_checkpoint({
                                "method_reference": method,
                                "file_reference": file_reference,
                                "class_reference": class_reference,
                                "decorator_reference": cls.application_method_wrapper,
                                "log_level": "debug",
                                "message": "End",
                            })

                    except Exception as exception:
                        if is_debugging_checkpoint_enabled:
                            debug_manager = (
                                _DebugManager().read_singleton()
                            )
                            debug_manager.run_checkpoint({
                                "method_reference": method,
                                "file_reference": file_reference,
                                "class_reference": class_reference,
                                "decorator_reference": cls.application_method_wrapper,
                                "log_level": "error",
                                "message": (
                                    f"{type(exception).__name__} "
                                    f"{type(exception)} "
                                    f"{exception.args} "
                                    f"{repr(exception)}"
                                ),
                            })

                        raise exception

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
