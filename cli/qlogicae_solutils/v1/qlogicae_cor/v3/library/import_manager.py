__all__ = (
    "ImportManager",
)

_ImportTarget = None
_ImportManager = None

_InternalsConfigurationManager = None


def _allocate():
    global _allocate
    global _ImportManager

    class __ImportManager:
        __slots__ = (
            "_import_targets",
            "_is_pre_allocated",
        )

        def __init__(self):
            self.construct()

        def __exit__(self, exc_type, exc_value, traceback):
            self.shutdown()

        @property
        def is_pre_allocated(self):
            return self._is_pre_allocated

        @is_pre_allocated.setter
        def is_pre_allocated(self, value):
            self.throw_if_invalid_instance(value, (bool))

            self._is_pre_allocated = value

        @property
        def import_targets(self):
            return self._import_targets

        @import_targets.setter
        def import_targets(self, value):
            self.throw_if_invalid_instance(value, (dict))

            for name, target in value.items():
                self.throw_if_invalid_instance(name, (str))
                self.throw_if_invalid_instance(target, (_ImportTarget()))

            self._import_targets = value

        def construct(self):
            global _ImportTarget
            global _InternalsConfigurationManager

            self._import_targets = {}
            self._is_pre_allocated = False

            if not _ImportTarget:
                from qlogicae_cor.v3.library.import_target import ImportTarget

                _ImportTarget = (
                    ImportTarget
                )

                _InternalsConfigurationManager = (
                    self.import_module(
                        path="qlogicae_cor.v3.library.internals_configuration_manager",
                        member="InternalsConfigurationManager",
                        is_member_callable=True,
                    )
                )

            self._is_pre_allocated = (
                _InternalsConfigurationManager()
                    .read_singleton()
                    .read_import_is_pre_allocated()
            )

            return True

        @classmethod
        def read_singleton(cls):
            if cls.__dict__.get("_singleton") is None:
                cls._singleton = cls()

            return cls._singleton

        def setup(self, kwargs):
            self.throw_if_invalid_instance(kwargs, (dict))

            import_targets = kwargs.get("import_targets", ())

            self.throw_if_invalid_instance(import_targets, (list, tuple))

            is_pre_allocated = kwargs.get(
                "is_pre_allocated",
                self._is_pre_allocated,
            )

            self.throw_if_invalid_instance(is_pre_allocated, (bool))

            staged_targets = {}

            for target in import_targets:
                self.throw_if_invalid_instance(target, (dict))

            try:
                for target_kwargs in import_targets:
                    target_kwargs = dict(target_kwargs)
                    target_kwargs["is_pre_allocated"] = is_pre_allocated

                    target = _ImportTarget()(target_kwargs)

                    if target.name not in self._import_targets:
                        staged_targets.setdefault(target.name, target)
                    else:
                        target.deallocate()

            except Exception:
                for target in staged_targets.values():
                    target.deallocate()

                raise

            self._import_targets.update(staged_targets)
            self._is_pre_allocated = is_pre_allocated

            return True

        def shutdown(self):
            self.clear_modules()
            return True

        def import_entity(
            self,
            **kwargs,
        ):
            self.throw_if_invalid_instance(kwargs, (dict))

            target_key = (
                (kwargs.get("name", "") or "")
                if "name" in kwargs
                else (kwargs.get("path", "") or "")
            )

            self.throw_if_invalid_instance(target_key, (str))

            import_target = None
            if target_key not in self._import_targets:
                kwargs["is_pre_allocated"] = (
                    self._is_pre_allocated
                )

                import_target = _ImportTarget()(
                    kwargs
                )
                self.throw_if_undefined(import_target)

                self._import_targets[target_key] = (
                    import_target
                )

            else:
                import_target = (
                    self._import_targets.get(target_key)
                )

            import_target_allocate = (
                getattr(
                    import_target,
                    "allocate",
                    None
                ) or None
            )

            return (
                import_target_allocate
            )

        def import_modules(
            self,
            targets
        ):
            self.throw_if_invalid_instance(targets, (tuple, list))

            for target in targets:
                self.throw_if_invalid_instance(target, (dict))
                self.throw_if_undefined(target)

                self.import_module(
                    **target
                )

            return True

        def import_module(
            self,
            **kwargs,
        ):
            self.throw_if_invalid_instance(kwargs, (dict))

            target_key = (
                (kwargs.get("name", "") or "")
                if "name" in kwargs
                else (kwargs.get("path", "") or "")
            )
            self.throw_if_invalid_instance(target_key, (str))

            import_target = None
            if target_key not in self._import_targets:
                kwargs["is_pre_allocated"] = (
                    self._is_pre_allocated
                )

                import_target = _ImportTarget()(
                    kwargs
                )
                self.throw_if_undefined(import_target)

                self._import_targets[target_key] = (
                    import_target
                )

            else:
                import_target = (
                    self._import_targets.get(target_key)
                )

            import_target_allocate = (
                getattr(
                    import_target,
                    "allocate",
                    None
                ) or None
            )

            return (
                import_target_allocate
            )

        def pre_load_modules(self):
            for _key, import_target in self._import_targets.items():
                import_target.pre_allocate()

            return True

        def unload_modules(
            self,
            names,
        ):
            self.throw_if_invalid_instance(names, (tuple, list))

            for name in names:
                self.throw_if_invalid_instance(name, (str))
                self.throw_if_undefined(name)

                self.unload_module(
                    name
                )

            return True

        def unload_module(
            self,
            name,
        ):
            self.throw_if_invalid_instance(name, (str))
            self.throw_if_undefined(name)

            self.throw_if_not_collection_item(name, self._import_targets)

            self._import_targets[name].deallocate()

            del self._import_targets[name]

            return True

        def clear_modules(
            self,
        ):
            if not len(self._import_targets):
                return True

            self.unload_modules(
                tuple(self._import_targets.keys())
            )

            return True

        @classmethod
        def throw_if_undefined(
            cls,
            value,
        ):
            if not value:
                raise ValueError("'defined' type required")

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


    _ImportManager = __ImportManager
    _allocate = lambda: None


def ImportManager():
    if _ImportManager is None:
        _allocate()

    return _ImportManager

