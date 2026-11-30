__all__ = (
    "RuntimePerformanceManager",
)

_RuntimePerformanceManager = None

def _allocate():
    global _allocate
    global _RuntimePerformanceManager

    from .abstract_manager import AbstractManager

    class __RuntimePerformanceManager(AbstractManager()):
        def __init__(self):
            super().__init__()

        


    _RuntimePerformanceManager = __RuntimePerformanceManager
    _allocate = lambda: None


def RuntimePerformanceManager():
    if _RuntimePerformanceManager is None:
        _allocate()

    return _RuntimePerformanceManager


# RuntimePerformanceManager()

