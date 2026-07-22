import pytest

from openep.foundation.exceptions.domain_exception import DomainException


def test_domain_exception_is_exception():
    with pytest.raises(DomainException):
        raise DomainException("Example error")