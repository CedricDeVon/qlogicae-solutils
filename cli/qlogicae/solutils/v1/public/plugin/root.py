
__all__ = (
    "export_plugin"
)


def local_method(*args, **kwargs):
    print(args)
    print(kwargs)

    return True

def export_plugin():    
    data = (
        {
            "level": 2,
            "root_key_path": "qlogicae_cor_v3_debug",
            "data": {
                "options": {
                    "is_enabled": True,
                }
            }
        },   
        {
            "layer": 2,
            "root_key_path": "qlogicae_cor_v3_workflow",
            "data": {
                "selection": {
                    "main-workflow": {
                        "jobs": [                        
                            {
                                "run": "sub-workflow",
                            },
                        ],

                    },
                    "sub-workflow": {
                        "jobs": [
                            {
                                "run": "about-show-properties",
                                "arguments": {
                                    "kwargs": {
                                        "names": "current_version_label",
                                    },
                                },
                            },
                            {
                                "run": local_method,
                                "arguments": {
                                    "args": (
                                        "key",
                                        "value",
                                    ),
                                    "kwargs": {
                                        "key": "value",
                                    },
                                },
                            },
                            {
                                "run": "git status",
                                "is_enabled": True,
                                "platforms_included": set(),
                                "platforms_excluded": set(),
                                "is_failure_optional": False,
                                "delay": 0,
                                "process_type": "subprocess",
                                "encoding_type": "utf-8",
                                "is_output_visible": True,
                                "is_output_capturable": False,
                                "successful_return_codes": set(),
                                "unsuccessful_return_codes": set(),
                            },
                        ],
                        "is_enabled": True,
                        "platforms_included": set(),
                        "platforms_excluded": set(),
                        "filesystem_path": ".",
                        "is_failure_optional": False,
                        "delay": 0,
                    },
                }
            }
        }
    )

    return data
