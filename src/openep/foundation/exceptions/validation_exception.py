"""
Raised when domain validation fails.
"""

from openep.foundation.exceptions.domain_exception import DomainException


class ValidationException(DomainException):
    """Raised when validation of a domain object fails."""

    pass