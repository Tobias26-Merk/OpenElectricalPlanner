"""
Raised when a planning rule is violated.
"""

from openep.foundation.exceptions.domain_exception import DomainException


class RuleException(DomainException):
    """Raised when a planning rule cannot be satisfied."""

    pass