# ModelChain

ModelChain is a small experimental Python library for chaining together simple predictive models.

The goal is to make it easy to stitch multiple lightweight models into a processing pipeline without pulling in a large framework.

This is a personal side project, so the API may change as I experiment with different ideas.

## Ideas

- Define a minimal `Step` interface
- Support sequential pipelines
- Add simple branching and fallback strategies
- Provide a tiny CLI for running pipelines from a config file

## Quick example

```python
from modelchain import Pipeline, Step


def to_upper(value, ctx):
    return str(value).upper()


def add_suffix(value, ctx):
    suffix = ctx.get("suffix", "")
    return f"{value}{suffix}"


pipeline = Pipeline(
    [
        Step("upper", to_upper),
        Step("suffix", add_suffix),
    ]
)

result = pipeline.run("hello", {"suffix": "!"})
print(result.value)   # HELLO!
print(result.history) # ["upper", "suffix"]
```

## Status

Work in progress. The API may change as I tweak the design.
