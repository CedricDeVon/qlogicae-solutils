
__all__ = (
    "export_plugin"
)

def now_time():
    import datetime

    return datetime.datetime.now()


def local_method(*args, **kwargs):
    print(args)
    print(kwargs)

    return True


def on_pre_run():
    print('on_pre_run()')

    return True
def on_post_run():
    print('on_post_run()')

    return True
def on_success():
    print('on_success()')

    return True
def on_failure():
    print('on_failure()')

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
                "delay": 0,
                "is_enabled": True,
                "is_failure_optional": False,
                "callbacks": {
                    "on_pre_run": on_pre_run,
                    "on_post_run": on_post_run,
                    "on_success": on_success,
                    "on_failure": on_failure,
                },
                "macros": {
                    "variable-d": now_time,
                },
                "selection": {
                    "sub-workflow": {
                        "delay": 0,
                        "is_enabled": True,
                        "platforms_included": set(),
                        "platforms_excluded": set(),
                        "is_failure_optional": False,
                        "filesystem_path": ".",
                        "callbacks": {
                            "on_pre_run": on_pre_run,
                            "on_post_run": on_post_run,
                            "on_success": on_success,
                            "on_failure": on_failure,
                        },
                        "macros": {},
                        "jobs": [
                            {
                                "delay": 0,
                                "is_enabled": True,
                                "platforms_included": set(),
                                "platforms_excluded": set(),
                                "is_failure_optional": False,
                                "process_type": "subprocess",
                                "encoding_type": "utf-8",
                                "is_output_visible": True,
                                "is_output_captured": False,
                                "successful_return_codes": set(),
                                "unsuccessful_return_codes": set(),
                                "callbacks": {
                                    "on_pre_run": on_pre_run,
                                    "on_post_run": on_post_run,
                                    "on_success": on_success,
                                    "on_failure": on_failure,
                                },
                                "macros": {},
                                "run": "git status -s",
                            },
                            {
                                "macros": {
                                    "variable-c": "${{ variable-a }}-${{ variable-b }}-${{ variable-d }}",
                                },
                                "run": "echo '${{ variable-c }}'",
                            },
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
                        ],
                    },
                    "main-workflow": {
                        "macros": {},  
                        "jobs": [                        
                            {
                                "macros": {
                                    "variable-a": "a",
                                    "variable-d": now_time,
                                    "variable-c": "${{ variable-a }}-${{ variable-b }}",
                                },
                                "run": "sub-workflow",
                            },
                            {
                                "macros": {
                                    "variable-b": "b",
                                    "variable-d": now_time,
                                    "variable-c": "${{ variable-b }}-${{ variable-a }}",
                                },
                                "run": "sub-workflow",
                            },
                        ],

                    },
                }
            }
        }
    )

    return data
