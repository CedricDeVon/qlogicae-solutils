__all__ = (
    "HttpManager",
)

_HttpManager = None

def _allocate():
    global _allocate
    global _HttpManager

    from .abstract_manager import AbstractManager

    class __HttpManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

        @AbstractManager().apply_method_decorator()
        def flatten_group(
            self,
            target,
            data,
        ):
            self.throw_if_undefined(target)
            self.throw_if_undefined(data)

            resolved = []
            visited = set()
            stack = [target]

            while stack:
                value = stack.pop()

                if value in visited:
                    continue

                visited.add(value)

                if value not in data:
                    resolved.append(value)
                    continue

                stack.extend(reversed(data[value]))

            return tuple(resolved)


    _HttpManager = __HttpManager
    _allocate = lambda: None


def HttpManager():
    if _HttpManager is None:
        _allocate()

    return _HttpManager


# HttpManager()

