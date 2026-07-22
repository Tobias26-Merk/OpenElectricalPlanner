from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Result(Generic[T]):
    is_success: bool
    value: T | None = None
    error: str | None = None

    def __post_init__(self) -> None:
        if self.is_success:
            if self.error is not None:
                raise ValueError(
                    "A successful result cannot contain an error."
                )
        else:
            if self.error is None:
                raise ValueError(
                    "A failed result must contain an error message."
                )

    @property
    def is_failure(self) -> bool:
        return not self.is_success

    @classmethod
    def success(cls, value: T) -> "Result[T]":
        return cls(is_success=True, value=value)

    @classmethod
    def failure(cls, error: str) -> "Result[T]":
        return cls(is_success=False, error=error)