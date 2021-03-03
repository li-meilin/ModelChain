from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List

from .core import Pipeline, Step


StepFactory = Callable[[Dict[str, Any]], Step]


@dataclass
class StepSpec:
    name: str
    kind: str
    params: Dict[str, Any]


@dataclass
class PipelineSpec:
    steps: List[StepSpec]


def _registry() -> Dict[str, StepFactory]:
    def multiply(config: Dict[str, Any]) -> Step:
        factor = config.get("factor", 1)

        def fn(value, ctx):
            return value * factor

        return Step(config.get("name", "multiply"), fn)

    def add(config: Dict[str, Any]) -> Step:
        offset = config.get("offset", 0)

        def fn(value, ctx):
            return value + offset

        return Step(config.get("name", "add"), fn)

    return {
        "multiply": multiply,
        "add": add,
    }


def load_pipeline_from_dict(data: Dict[str, Any]) -> Pipeline:
    steps_config = data.get("steps", [])
    registry = _registry()
    steps: List[Step] = []

    for raw in steps_config:
        kind = raw.get("type")
        factory = registry.get(kind)
        if not factory:
            raise ValueError(f"Unknown step type: {kind}")
        steps.append(factory(raw))

    return Pipeline(steps)


def load_pipeline_from_file(path: str | Path) -> Pipeline:
    import json

    raw = json.loads(Path(path).read_text(encoding="utf8"))
    return load_pipeline_from_dict(raw)

