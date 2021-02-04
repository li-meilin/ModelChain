from modelchain import Pipeline, Step


def multiply_by_two(x, ctx):
    return x * 2


def add_offset(x, ctx):
    return x + ctx.get("offset", 0)


def main():
    pipeline = Pipeline(
        [
            Step("double", multiply_by_two),
            Step("offset", add_offset),
        ]
    )

    result = pipeline.run(10, {"offset": 3})
    print("Result:", result.value)
    print("Steps:", " -> ".join(result.history))


if __name__ == "__main__":
    main()

