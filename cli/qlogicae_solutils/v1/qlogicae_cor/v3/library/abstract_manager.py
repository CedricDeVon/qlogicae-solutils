__all__ = (
    "AbstractManager",
)

_functools = None
_DebugManager = None
_ImportManager = None
_AbstractManager = None
_InternalsConfigurationManager = None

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
                        .read_debug_is_enabled()
                ):
                    debug_manager = (
                        _DebugManager()
                            .read_singleton()
                    )
                    debug_manager.setup_decorator_checkpoint_state(
                        decorator_kwargs,
                        method_reference=method,
                    )

                    @_functools().wraps(method)
                    def wrapper(*args, **kwargs):
                        result = True
                        
                        try:
                            debug_manager.run_checkpoint(
                                checkpoint_type="start",
                                method_reference=method,
                            )

                            result = method(*args, **kwargs) and result

                            debug_manager.run_checkpoint(
                                checkpoint_type="end",
                                method_reference=method,
                            )

                        except Exception as exception:
                            debug_manager.apply_file_logs()
                            
                            cls.handle_decorator_try_catch_throw(
                                exception
                            )

                            return False

                        debug_manager.apply_file_logs()
                        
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
                        .read_debug_is_enabled()
                ):
                    debug_manager = (
                        _DebugManager()
                            .read_singleton()
                    )
                    debug_manager.setup_decorator_checkpoint_state(
                        decorator_kwargs,
                        method_reference=method,
                    )

                    @_functools().wraps(method)
                    def wrapper(*args, **kwargs):
                        debug_manager.run_checkpoint(
                            checkpoint_type="start",
                            method_reference=method,
                        )

                        result = method(*args, **kwargs)

                        debug_manager.run_checkpoint(
                            checkpoint_type="end",
                            method_reference=method,
                        )
                        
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
                target_filesystem_path = (
                    internals_configuration_manager
                        .read_target_filesystem_path()
                )
                valid_throw_output_types = (
                    internals_configuration_manager
                        .read_valid_throw_output_types()
                )

                match decorator_try_catch_throw_type:
                    case "exception":
                        print(exception)
                        return True

                    case "simplified":
                        print(
                            f"Something went wrong...\n\n"
                            "- To enabled full troubleshooting capabilities, "
                            f"please inspect '{target_filesystem_path}'.\n"
                            f"- Next, set the 'debug.is_enabled' property to 'true'.\n"
                            f"- Finally, relaunch the program."
                        )
                        return True

                    case _:
                        raise AttributeError(
                            "'try_catch_on_throw_output_type' "
                            f"property must either be: {valid_throw_output_types}"
                        )

            return True
              

    _AbstractManager = __AbstractManager
    _allocate = lambda: None


def AbstractManager():
    if _AbstractManager is None:
        _allocate()

    return _AbstractManager


# AbstractManager()


# def __init__(self):
#     self.construct()

# def __enter__(self):
#     return self

# def __exit__(self, exc_type, exc_value, traceback):
#     self.shutdown()

# def construct(self):
#     return True

# def shutdown(self):
#     return True

# def setup(self, kwargs):
#     if not isinstance(kwargs, (dict)):
#         return True

#     return True
