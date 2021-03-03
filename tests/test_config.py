from pathlib import Path

from modelchain.config import load_pipeline_from_dict, load_pipeline_from_file


def test_load_pipeline_from_dict_basic():
    data = {
        "steps": [
            {"type": "multiply", "name": "double", "factor": 2},
            {"type": "add", "name": "shift", "offset": 3},
        ]
    }

    pipeline = load_pipeline_from_dict(data)
    result = pipeline.run(4, {})

    assert result.value == 11
    assert result.history == ["double", "shift"]


def test_load_pipeline_from_file(tmp_path: Path):
    content = {
        "steps": [
            {"type": "add", "name": "shift", "offset": 10},
        ]
    }

    file_path = tmp_path / "pipeline.json"
    file_path.write_text('{"steps":[{"type":"add","name":"shift","offset":10}]}', encoding="utf8")

    pipeline = load_pipeline_from_file(str(file_path))
    result = pipeline.run(1, {})

    assert result.value == 11
    assert result.history == ["shift"]

