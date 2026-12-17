__all__ = (
    "AbstractManager",
)

_functools = None
_DebugManager = None
_ImportManager = None
_AbstractManager = None
_InternalsConfigurationManager = None
_RedundantImplementationManager = None

def _allocate():
    global _allocate
    global _DebugManager
    global _ImportManager
    global _AbstractManager

    if not _ImportManager:
        from .import_manager import ImportManager

        _ImportManager = (
            ImportManager
        )
        _functools = (
            _ImportManager().read_singleton().import_module(
                path="functools"
            )
        )
        _RedundantImplementationManager = (
            _ImportManager().read_singleton().import_module(
                path="qlogicae_cor.v3.library.redundant_implementation_manager",
                member="RedundantImplementationManager",
                is_member_callable=True
            )
        )
        _InternalsConfigurationManager = (
            _ImportManager().read_singleton().import_module(
                path="qlogicae_cor.v3.library.internals_configuration_manager",
                member="InternalsConfigurationManager",
                is_member_callable=True
            )
        )
        _DebugManager = (
            _ImportManager().read_singleton().import_module(
                path="qlogicae_cor.v3.library.debug_manager",
                member="DebugManager",
                is_member_callable=True
            )
        )

    class __AbstractManager:
        __slots__ = ()

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        @classmethod
        def throw_if_undefined(
            cls,
            value,
        ):
            if not value:
                raise ValueError("'defined' type required")

            return False

        @classmethod
        def throw_if_empty(
            cls,
            value,
        ):
            if not value:
                raise ValueError("collection must contain at least 1 item")

            return False

        @classmethod
        def throw_if_empty_collection(
            cls,
            value,
        ):
            if not value:
                raise ValueError("collection must contain at least 1 item")

            return False

        @classmethod
        def throw_if_invalid_instance(
            cls,
            value,
            types,
        ):
            if not isinstance(value, types):
                raise TypeError(
                    f"'{type(value)}' type must match with '{types}' type(s)"
                )

            return False

        @classmethod
        def throw_if_unequal_collection_count(
            cls,
            collection_1,
            collection_2,
        ):
            if len(collection_1) != len(collection_2):
                raise ValueError(
                    f"unequal length"
                )

            return False

        @classmethod
        def throw_if_not_item(
            cls,
            value,
            types,
        ):
            if value not in types:
                raise AttributeError(
                    f"'{types}' options(s) required"
                )

            return False

        @classmethod
        def throw_if_not_collection_item(
            cls,
            value,
            types,
        ):
            if value not in types:
                raise AttributeError(
                    f"'{types}' options(s) required"
                )

            return False

        @classmethod
        def throw_if_invalid_callable(
            cls,
            value,
        ):
            if not callable(value):
                raise TypeError(
                    "'function' type required"
                )

            return False

        @classmethod
        def throw_if_invalid(
            cls,
            condition,
            message,
        ):
            if not condition:
                raise ValueError(
                    message
                )

            return False

        @classmethod
        def apply_entry_method_decorator(cls, decorator_kwargs={}):
            cls.throw_if_invalid_instance(
                decorator_kwargs,
                (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager()
                    .read_singleton()
            )

            def decorator(method):                
                if (
                    internals_configuration_manager
                        .is_debugging_enabled(
                            method
                        )
                ):
                    debug_manager = (
                        _DebugManager()
                            .read_singleton()
                    )
                    debug_manager.setup_decorator_checkpoint_state({
                        "decorator_kwargs": decorator_kwargs,
                        "checkpoint_reference": method,   
                    })

                    @_functools().wraps(method)
                    def wrapper(*args, **kwargs):
                        result = True
                        
                        try:
                            debug_manager.run_checkpoint({
                                "checkpoint_level": "debug",
                                "checkpoint_type": "start",
                                "checkpoint_reference": method,
                                "checkpoint_message": (
                                    decorator_kwargs.get(
                                        "checkpoint_message_start",
                                        "checkpoint reached"
                                    ) or "checkpoint reached"
                                )
                            })

                            result = method(*args, **kwargs)

                            debug_manager.run_checkpoint({
                                "checkpoint_level": "debug",
                                "checkpoint_type": "end",
                                "checkpoint_reference": method,
                                "checkpoint_message": (
                                    decorator_kwargs.get(
                                        "checkpoint_message_end",
                                        "checkpoint reached"
                                    ) or "checkpoint reached"
                                )
                            })

                        except Exception as exception:
                            debug_manager.run_checkpoint({
                                "checkpoint_level": "error",
                                "checkpoint_type": "error",
                                "checkpoint_reference": method,
                                "checkpoint_message": (
                                    f"{exception}"
                                )
                            })

                            debug_manager.handle_cached_checkpoint_logs()
                            
                            cls.handle_decorator_try_catch_throw(
                                exception
                            )

                            return False

                        debug_manager.handle_cached_checkpoint_logs()
                        
                        return result

                    return wrapper

                else:
                    @_functools().wraps(method)
                    def wrapper(*args, **kwargs):
                        result = True
                        
                        try:
                            result = method(*args, **kwargs) and result

                        except Exception as exception:
                            cls.handle_decorator_try_catch_throw(
                                exception
                            )

                            return False
                        
                        return result

                    return wrapper

            return decorator

        @classmethod
        def apply_method_decorator(cls, decorator_kwargs={}):
            cls.throw_if_invalid_instance(
                decorator_kwargs,
                (dict)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager()
                    .read_singleton()
            )

            def decorator(method):                
                if (
                    internals_configuration_manager
                        .is_debugging_enabled(
                            method
                        )
                ):
                    debug_manager = (
                        _DebugManager()
                            .read_singleton()
                    )
                    debug_manager.setup_decorator_checkpoint_state({
                        "decorator_kwargs": decorator_kwargs,
                        "checkpoint_reference": method,   
                    })

                    @_functools().wraps(method)
                    def wrapper(*args, **kwargs):
                        debug_manager.run_checkpoint({
                            "checkpoint_level": "debug",
                            "checkpoint_type": "start",
                            "checkpoint_reference": method,
                            "checkpoint_message": (
                                decorator_kwargs.get(
                                    "checkpoint_message_start",
                                    "checkpoint reached"
                                ) or "checkpoint reached"
                            )
                        })

                        result = method(*args, **kwargs)

                        debug_manager.run_checkpoint({
                            "checkpoint_level": "debug",
                            "checkpoint_type": "end",
                            "checkpoint_reference": method,
                            "checkpoint_message": (
                                decorator_kwargs.get(
                                    "checkpoint_message_end",
                                    "checkpoint reached"
                                ) or "checkpoint reached"
                            )
                        })

                        return result

                    return wrapper

                else:
                    @_functools().wraps(method)
                    def wrapper(*args, **kwargs):
                        return (
                            method(*args, **kwargs)
                        )

                    return wrapper

            return decorator

        @classmethod
        def handle_decorator_try_catch_throw(cls, exception):
            cls.throw_if_invalid_instance(
                exception, (Exception)
            )

            internals_configuration_manager = (
                _InternalsConfigurationManager()
                    .read_singleton()
            )
            redundant_implementation_manager = (
                _RedundantImplementationManager()
                    .read_singleton()
            )

            if (
                internals_configuration_manager
                    .read_decorator_try_catch_throw_is_enabled()
            ):
                raise exception

            else:
                decorator_try_catch_throw_type = (
                    internals_configuration_manager
                        .read_decorator_try_catch_throw_type()
                )
                internals_configuration_filesystem_path = (
                    internals_configuration_manager
                        .read_internals_configuration_filesystem_path()
                )
                internals_runtime_mode_configuration_filesystem_path = (
                    internals_configuration_manager
                        .read_internals_runtime_mode_configuration_filesystem_path()
                )
                valid_throw_output_types = (
                    internals_configuration_manager
                        .read_valid_throw_output_types()
                )
                is_styling_supported = (
                    redundant_implementation_manager
                        .is_styling_supported()
                )

                match decorator_try_catch_throw_type:
                    case "exception":
                        print(exception)
                        return True

                    case "help":
                        message = (
                            f"Error: Something went wrong ..."
                            f"\n\n"
                            f"- Inspect '{internals_configuration_filesystem_path}'.\n"
                            f"- Set 'runtime.mode' to 'debug'.\n"
                            f"- Inspect '{internals_runtime_mode_configuration_filesystem_path}'.\n"
                            f"- Set 'debug.is_enabled' and 'debug.log.is_enabled' to 'true'.\n"
                            f"- Relaunch the program.\n"
                        )

                        print(                            
                            f"\033[31m\n"
                            f"{message}"
                            f"\033[0m"
                            if is_styling_supported
                            else f"{message}"
                        )
                        return True

                    case _:
                        redundant_implementation_manager.throw_if_not_collection_item(
                            decorator_try_catch_throw_type,
                            valid_throw_output_types
                        )

            return True
              

    _AbstractManager = __AbstractManager
    _allocate = lambda: None


def AbstractManager():
    if _AbstractManager is None:
        _allocate()

    return _AbstractManager


# AbstractManager()
