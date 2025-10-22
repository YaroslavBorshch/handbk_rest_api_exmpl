import importlib
import pkgutil

from loguru import logger
from dependency_injector.containers import WiringConfiguration, copy

from src.dependency.use_case_container import UseCaseContainer


def discover_modules(package_name: str) -> list[str]:
    package = importlib.import_module(package_name)
    modules = [package_name]
    if hasattr(package, "__path__"):
        for finder, modname, ispkg in pkgutil.walk_packages(
            package.__path__, package_name + "."
        ):
            modules.append(modname)
    return modules


modules_to_scan = [
    "src.core.fastapi.middleware",
    "src.modules",
]
dynamic_modules = []

for pkg in modules_to_scan:
    try:
        dynamic_modules.extend(discover_modules(pkg))
    except Exception as e:
        logger.error(f"Ошибка при обработке пакета {pkg}: {e}")


@copy(UseCaseContainer)
class Container(UseCaseContainer):
    wiring_config = WiringConfiguration(
        modules=dynamic_modules,
    )
