
def test_should_import_all_public_components():
    import importlib
    import pkgutil


    def import_recursive(package_name):
        package = importlib.import_module(package_name)

        imported_modules = {
            package.__name__: package
        }

        if not hasattr(package, "__path__"):
            return imported_modules

        for module_info in pkgutil.walk_packages(
            package.__path__,
            prefix=f"{package.__name__}."
        ):
            module = importlib.import_module(module_info.name)

            imported_modules[module_info.name] = module

        return imported_modules


    import_recursive("qlogicae_solutils")    

