from pathlib import Path

from modelchain.config import load_pipeline_from_file


def main():
    here = Path(__file__).parent
    pipeline = load_pipeline_from_file(here / "config_pipeline.json")

    result = pipeline.run(10, {})
    print("Result:", result.value)
    print("History:", result.history)


if __name__ == "__main__":
    main()

