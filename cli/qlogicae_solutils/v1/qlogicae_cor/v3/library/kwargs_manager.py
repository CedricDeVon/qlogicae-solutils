__all__ = (
    "KwargsManager",
)

_KwargsManager = None

def _allocate():
    global _allocate
    global _KwargsManager

    from .abstract_manager import AbstractManager

    class __KwargsManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

        @AbstractManager().apply_method_decorator()
        def format_data(
            self,
            kwargs,
            property_items,
        ):
            if not kwargs or not property_items:
                return {}

            data = {}
            for key, value in property_items.items():
                if not key:
                    continue

                data[key] = (
                    getattr(
                        kwargs,
                        key,
                        value,
                    ) or value
                )

            return data


    _KwargsManager = __KwargsManager
    _allocate = lambda: None


def KwargsManager():
    if _KwargsManager is None:
        _allocate()

    return _KwargsManager


# KwargsManager()



