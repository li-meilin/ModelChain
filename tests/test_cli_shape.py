from modelchain.cli import main


def test_main_accepts_argv_argument():
    # Just make sure the callable signature does not explode.
    exit_code = main(["-v", "1", "-c", "non-existent.json"])
    assert isinstance(exit_code, int)

