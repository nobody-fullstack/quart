from __future__ import annotations

import importlib
import inspect
import pkgutil
from types import NoneType
from typing import get_args
from typing import get_type_hints

import quart


def test_aexit_parameters_are_optional() -> None:
    checked: list[str] = []
    for module_info in pkgutil.walk_packages(quart.__path__, "quart."):
        module = importlib.import_module(module_info.name)
        for name, obj in vars(module).items():
            if (
                inspect.isclass(obj)
                and obj.__module__ == module.__name__
                and "__aexit__" in obj.__dict__
            ):
                hints = get_type_hints(obj.__dict__["__aexit__"])
                for param in ("exc_type", "exc_value", "tb"):
                    assert NoneType in get_args(hints[param]), (
                        f"{module.__name__}.{name}.__aexit__ {param} must allow None"
                    )
                checked.append(f"{module.__name__}.{name}")
    assert checked
