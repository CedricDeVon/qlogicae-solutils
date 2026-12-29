__all__ = (
    "BuildPluginDataManager",
)

_BuildPluginDataManager = None


def _allocate():
    global _allocate
    global _BuildPluginDataManager

    from .abstract_plugin_data_manager import AbstractPluginDataManager

    class __BuildPluginDataManager(AbstractPluginDataManager()):
        __slots__ = ()
        
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "build"
            })

        @AbstractPluginDataManager().apply_method_decorator()
        def setup_plugin_data(self):
            return (
                self.base_setup_plugin_data({
                    "data": {
                        "properties": {
                            "company_name": "QLogicae",
                            "project_name": "QLogicae Project",
                            "project_description": "A QLogicae Project",
                            "brand_base_name": "qlogicae-project",
                            "brand_source_name": "qlogicae_project",
                            "current_version_label": "v1.0.0",
                            "current_active_major_version_label": "v1",
                        }
                    }
                })
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def read_properties(self):
            value = (
                self.read_one_data(
                    ("properties",),
                ) or {}
            )

            self.throw_if_invalid_instance(value, (dict))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_property(self, key):
            value = (
                self.read_one_data(
                    ("properties", key,),
                ) or ""
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_company_name(self):
            value = (
                self.read_one_data(
                    ("properties", "company_name",),
                ) or "QLogicae"
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_project_name(self):
            value = (
                self.read_one_data(
                    ("properties", "project_name",),
                ) or "QLogicae Project"
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_project_description(self):
            value = (
                self.read_one_data(
                    ("properties", "project_description",),
                ) or "A QLogicae Project"
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_brand_base_name(self):
            value = (
                self.read_one_data(
                    ("properties", "brand_base_name",),
                ) or "qlogicae-project"
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_brand_source_name(self):
            value = (
                self.read_one_data(
                    ("properties", "brand_source_name",),
                ) or "qlogicae_project"
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_current_version_label(self):
            value = (
                self.read_one_data(
                    ("properties", "current_version_label",),
                ) or "v1.0.0"
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def read_current_active_major_version_label(self):
            value = (
                self.read_one_data(
                    ("properties", "current_active_major_version_label",),
                ) or "v1"
            )

            self.throw_if_invalid_instance(value, (str))
            return value

        @AbstractPluginDataManager().apply_method_decorator()
        def write_properties(self, value):
            self.throw_if_invalid_instance(value, (dict))

            return (
                self.write_one_data(
                    ("properties",),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_property(self, key, value):
            self.throw_if_invalid_instance(key, (str))
            self.throw_if_invalid_instance(value, (dict))

            return (
                self.write_one_data(
                    ("properties", key,),
                    value
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_company_name(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("properties", "company_name",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_project_name(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("properties", "project_name",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_project_description(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("properties", "project_description",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_brand_base_name(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("properties", "brand_base_name",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_brand_source_name(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("properties", "brand_source_name",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_current_version_label(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("properties", "current_version_label",),
                    value,
                )
            )

        @AbstractPluginDataManager().apply_method_decorator()
        def write_current_active_major_version_label(self, value):
            self.throw_if_invalid_instance(value, (str))

            return (
                self.write_one_data(
                    ("properties", "current_active_major_version_label",),
                    value,
                )
            )


    _BuildPluginDataManager = __BuildPluginDataManager
    _allocate = lambda: None


def BuildPluginDataManager():
    if _BuildPluginDataManager is None:
        _allocate()

    return _BuildPluginDataManager
