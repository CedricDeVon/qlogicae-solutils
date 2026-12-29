__all__ = (
    "ObjectMergeManager",
)

_ObjectMergeManager = None
_ImportManager = None

_copy = None


def _allocate():
    global _allocate
    global _ObjectMergeManager

    from .abstract_manager import AbstractManager

    class __ObjectMergeManager(AbstractManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__()

            self.construct()

        @AbstractManager().apply_method_decorator()
        def construct(self):
            global _ImportManager

            if not _ImportManager:
                from .import_manager import ImportManager

                global _copy

                _ImportManager = (
                    ImportManager
                )
                _copy = (
                    _ImportManager().read_singleton()
                        .import_module(
                            path="copy"
                        )
                )

            return True

        @AbstractManager().apply_method_decorator()
        def deep_merge(
            self,
            left_object,
            right_object,
        ):
            if not left_object:
                return _copy().deepcopy(right_object)

            if not right_object:
                return _copy().deepcopy(left_object)

            if isinstance(left_object, dict) and isinstance(right_object, dict):
                result = _copy().deepcopy(left_object)

                for key, value in right_object.items():
                    if key in result:
                        result[key] = self.deep_merge(
                            result[key],
                            value,
                        )
                    else:
                        result[key] = _copy().deepcopy(value)

                return result

            if isinstance(left_object, list) and isinstance(right_object, list):
                return _copy().deepcopy(left_object) + _copy().deepcopy(right_object)

            return _copy().deepcopy(right_object)

        @AbstractManager().apply_method_decorator()
        def deep_merge_fragments(
            self,
            left_object,
            right_object,
        ):
            if not left_object:
                return _copy().deepcopy(right_object)

            if not right_object:
                return _copy().deepcopy(left_object)

            if isinstance(left_object, dict) and isinstance(right_object, dict):
                result = _copy().deepcopy(left_object)

                for key, value in right_object.items():
                    if key in result:
                        result[key] = self.deep_merge_fragments(
                            result[key],
                            value,
                        )
                    else:
                        result[key] = _copy().deepcopy(value)

                return result

            if isinstance(left_object, list) and isinstance(right_object, list):
                return _copy().deepcopy(right_object)

            return _copy().deepcopy(right_object)


    _ObjectMergeManager = __ObjectMergeManager
    _allocate = lambda: None


def ObjectMergeManager():
    if not _ObjectMergeManager:
        _allocate()

    return _ObjectMergeManager


# ObjectMergeManager()


