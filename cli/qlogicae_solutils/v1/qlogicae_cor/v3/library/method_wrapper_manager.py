__all__ = (
    "MethodWrapperManager",
)

_MethodWrapperManager = None
_ExternalDependencyManager = None

_functools = None
_DebugManager = None


def _allocate():
    global _allocate
    global _MethodWrapperManager
    global _ExternalDependencyManager

    from .abstract_manager import AbstractManager

    if not _ExternalDependencyManager:
        from .external_dependency_manager import (
            ExternalDependencyManager
        )
        global _functools
        global _DebugManager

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

    class __MethodWrapperManager(AbstractManager()):
        def __init__(self):
            super().__init__()

        @staticmethod
        def standard_method_wrapper(method):
            @_functools().wraps(method)
            def wrapper(*args, **kwargs):
                debug_manager = (
                    _DebugManager().read_singleton()
                )

                result = None
                try:
                    debug_manager.handle_checkpoint({
                        "method_reference": method,
                        "log_level": "debug",
                        "message": "Start",
                    })

                    result = method(*args, **kwargs)
                    
                    debug_manager.handle_checkpoint({
                        "method_reference": method,
                        "log_level": "debug",
                        "message": "End",
                    })

                except Exception as exception:
                    debug_manager.handle_checkpoint({
                        "method_reference": method,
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


    _MethodWrapperManager = __MethodWrapperManager
    _allocate = lambda: None


def MethodWrapperManager():
    if _MethodWrapperManager is None:
        _allocate()

    return _MethodWrapperManager

# MethodWrapperManager().read_singleton()
