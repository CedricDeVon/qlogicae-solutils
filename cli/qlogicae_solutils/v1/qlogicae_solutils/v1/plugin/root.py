__all__ = (
    "export_plugin"
)


_data = None

def _allocate():
    global _allocate
    global _data


    description = (
        "A local, OS-independent, CI/CD workflow execution tool for QLogicae projects"
    )

    _data = (
        {
            "level": 1,
            "root_key_path": "qlogicae_cor_v3_build",
            "data": {
                "properties": {
                    "company_name": "qlogicae",
                    "project_name": "solutils",
                    "brand_base_name": "qlogicae-solutils",
                    "brand_source_name": "qlogicae_solutils",
                    "project_description": (
                        description
                    ),
                    "current_version_label": "v1.0.0a1",
                    "current_active_major_version_label": "v1",
                }
            },
        },
        {
            "level": 1,
            "root_key_path": "qlogicae_cor_v3_debug",
            "data": {
                "options": {
                    "is_enabled": False,
                }
            }
        },
        {
            "level": 1,
            "root_key_path": "qlogicae_cor_v3_text_encoding",
            "data": {
                "options": {
                    "selected_encoding_type": "utf-8",  
                }
            },
        },
        {
            "level": 1,
            "root_key_path": "qlogicae_cor_v3_command",
            "data": {
                "is_parser_enabled": True,
                "parser_options": {
                    "kwargs": {
                        "prog": (
                            "qlogicae-solutils"
                        ),
                        "description": (
                            description
                        )
                    },
                    "commands": [],
                },
            }
        },
        {
            "level": 1,
            "root_key_path": "qlogicae_cor_v3_file_log",
            "data": {
                "options": {
                    "is_enabled": True,
                    "target_filesystem_paths": [
                        "qlogicae/solutils/v1/private/log/all.log"
                    ]
                }
            }
        },
    )
    

    _allocate = lambda: None


def export_plugin():
    if not _data:
        _allocate()

    return _data
