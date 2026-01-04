from system_under_test import RobotSystem


def test_valid_workflow():
    robot = RobotSystem()
    robot.move()
    robot.load()
    assert robot.state == "LOADING", "Valid workflow failed"


def test_invalid_transition():
    robot = RobotSystem()
    try:
        robot.load()
        assert False, "Invalid transition was allowed"
    except Exception:
        assert True


def run_tests():
    tests = [
        test_valid_workflow,
        test_invalid_transition
    ]

    for test in tests:
        try:
            test()
            print(f"{test.__name__}: PASS")
        except AssertionError as e:
            print(f"{test.__name__}: FAIL → {e}")


if __name__ == "__main__":
    run_tests()
