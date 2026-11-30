__all__ = (
    "BuildDataManager",
)

_BuildDataManager = None

def _allocate():
    global _allocate
    global _BuildDataManager

    from .base_data_manager import (
        BaseDataManager
    )

    class __BuildDataManager(BaseDataManager()):
        def __init__(self):
            super().__init__({
                "sub_root_key_path": "build"
            })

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

        def read_properties(self):
            return (
                self.read_one_data(
                    ("properties",),
                ) or {}
            )

        def write_properties(self, value):
            return (
                self.write_one_data(
                    ("properties",),
                    value
                )
            )

        def read_property(self, key):
            return (
                self.read_one_data(
                    ("properties", key,),
                ) or ""
            )

        def write_property(self, key, value):
            return (
                self.write_one_data(
                    ("properties", key,),
                    value
                )
            )

        def read_company_name(self):
            return (
                self.read_one_data(
                    ("properties", "company_name",),
                ) or "QLogicae"
            )

        def read_project_name(self):
            return (            
                self.read_one_data(
                    ("properties", "project_name",),
                ) or "QLogicae Project"
            )

        def read_project_description(self):
            return (            
                self.read_one_data(
                    ("properties", "project_description",),
                ) or "A QLogicae Project"
            )

        def read_brand_base_name(self):
            return (            
                self.read_one_data(
                    ("properties", "brand_base_name",),
                ) or "qlogicae-project"
            )

        def read_brand_source_name(self):
            return (            
                self.read_one_data(
                    ("properties", "brand_source_name",),
                ) or "qlogicae_project"
            )

        def read_current_version_label(self):
            return (            
                self.read_one_data(
                    ("properties", "current_version_label",),
                ) or "v1.0.0"
            )

        def read_current_active_major_version_label(self):
            return (            
                self.read_one_data(
                    ("properties", "current_active_major_version_label",),
                ) or "v1"
            )

        def write_company_name(self, value):
            return (
                self.write_one_data(
                    ("properties", "company_name",),
                    value,
                )
            )

        def write_project_name(self, value):
            return (            
                self.write_one_data(
                    ("properties", "project_name",),
                    value,
                )
            )

        def write_project_description(self, value):
            return (            
                self.write_one_data(
                    ("properties", "project_description",),
                    value,
                )
            )

        def write_brand_base_name(self, value):
            return (            
                self.write_one_data(
                    ("properties", "brand_base_name",),
                    value,
                )
            )

        def write_brand_source_name(self, value):
            return (            
                self.write_one_data(
                    ("properties", "brand_source_name",),
                    value,
                )
            )

        def write_current_version_label(self, value):
            return (            
                self.write_one_data(
                    ("properties", "current_version_label",),
                    value,
                )
            )

        def write_current_active_major_version_label(self, value):
            return (            
                self.write_one_data(
                    ("properties", "current_active_major_version_label",),
                    value,
                )
            )


    _BuildDataManager = __BuildDataManager
    _allocate = lambda: None


def BuildDataManager():
    if _BuildDataManager is None:
        _allocate()

    return _BuildDataManager
