__all__ = (
    "RuntimeMemoeryManager",
)

_RuntimeMemoeryManager = None

def _allocate():
    global _allocate
    global _RuntimeMemoeryManager

    from .abstract_manager import AbstractManager

    class __RuntimeMemoeryManager(AbstractManager()):
        def __init__(self):
            super().__init__()

        


    _RuntimeMemoeryManager = __RuntimeMemoeryManager
    _allocate = lambda: None


def RuntimeMemoeryManager():
    if _RuntimeMemoeryManager is None:
        _allocate()

    return _RuntimeMemoeryManager


# RuntimeMemoeryManager()

