from modelchain import Pipeline, Step


def test_simple_pipeline_runs_in_order():
    calls = []

    def first(x, ctx):
        calls.append("first")
        return x + 1

    def second(x, ctx):
        calls.append("second")
        return x * 2

    pipeline = Pipeline([Step("first", first), Step("second", second)])

    result = pipeline.run(1, {})

    assert result.value == 4
    assert result.history == ["first", "second"]
    assert calls == ["first", "second"]


def test_summary_reports_steps():
    pipeline = Pipeline(
        [
            Step("a", lambda x, ctx: x),
            Step("b", lambda x, ctx: x),
        ]
    )

    count, names = pipeline.summary()

    assert count == 2
    assert names == ["a", "b"]

