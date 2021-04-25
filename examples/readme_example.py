from modelchain import Pipeline, Step


def to_upper(value, ctx):
    return str(value).upper()


def add_suffix(value, ctx):
    suffix = ctx.get("suffix", "")
    return f"{value}{suffix}"


def main():
    pipeline = Pipeline(
        [
            Step("upper", to_upper),
            Step("suffix", add_suffix),
        ]
    )

    result = pipeline.run("hello", {"suffix": "!"})
    print(result.value)
    print(result.history)


if __name__ == "__main__":
    main()

