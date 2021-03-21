from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict

from .config import load_pipeline_from_dict, load_pipeline_from_file


def _load_from_stdin() -> Dict[str, Any]:
    data = json.loads(_read_all())
    return data


def _read_all() -> str:
    import sys

    return sys.stdin.read()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Run a ModelChain pipeline.")
    parser.add_argument(
        "--config",
        "-c",
        type=str,
        help="Path to a JSON pipeline config file. If omitted, config is read from stdin.",
    )
    parser.add_argument(
        "--value",
        "-v",
        type=float,
        required=True,
        help="Initial numeric value to feed into the pipeline.",
    )

    args = parser.parse_args(argv)

    if args.config:
        pipeline = load_pipeline_from_file(Path(args.config))
    else:
        data = _load_from_stdin()
        pipeline = load_pipeline_from_dict(data)

    result = pipeline.run(args.value, {})
    print(result.value)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

