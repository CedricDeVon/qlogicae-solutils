__all__ = (
    "ScriptProcessDelayManager",
)

_ScriptProcessDelayManager = None
_ImportManager = None

_time = None


def _allocate():
    global _allocate
    global _ScriptProcessDelayManager

    from .abstract_manager import AbstractManager

    class __ScriptProcessDelayManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _time

                _ImportManager = (
                    ImportManager
                )
                _time = (
                    _ImportManager().read_singleton().import_module(
                        path="time",
                    )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def delay_process(
            self,
            value,
        ):
            self.throw_if_invalid_instance(value, (int, float))
            self.throw_if_invalid(value < 0, "'value' must be lesser than 0")

            time = (
                _time()
            )

            time.sleep(value)

            return True


    _ScriptProcessDelayManager = __ScriptProcessDelayManager
    _allocate = lambda: None


def ScriptProcessDelayManager():
    if _ScriptProcessDelayManager is None:
        _allocate()

    return _ScriptProcessDelayManager


# ScriptProcessDelayManager()
