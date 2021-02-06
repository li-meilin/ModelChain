from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple


class Step:
    def __init__(self, name: str, fn: Callable[[Any, Dict[str, Any]], Any]):
        self.name = name
        self.fn = fn

    def run(self, value: Any, context: Optional[Dict[str, Any]] = None) -> Any:
        ctx = context or {}
        return self.fn(value, ctx)


@dataclass
class PipelineResult:
    value: Any
    history: List[str]


class Pipeline:
    def __init__(self, steps: Iterable[Step]):
        self._steps = list(steps)

    def run(self, initial: Any, context: Optional[Dict[str, Any]] = None) -> PipelineResult:
        ctx = context or {}
        value = initial
        history: List[str] = []

        for step in self._steps:
            value = step.run(value, ctx)
            history.append(step.name)

        return PipelineResult(value=value, history=history)

    def summary(self) -> Tuple[int, List[str]]:
        names = [step.name for step in self._steps]
        return len(names), names

