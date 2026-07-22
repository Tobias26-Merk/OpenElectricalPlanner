from openep.foundation.result.result import Result


def test_success_result():
    result = Result.success(42)

    assert result.is_success
    assert not result.is_failure
    assert result.value == 42
    assert result.error is None


def test_failure_result():
    result = Result.failure("Something went wrong")

    assert result.is_failure
    assert not result.is_success
    assert result.value is None
    assert result.error == "Something went wrong"