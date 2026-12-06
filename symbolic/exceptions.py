"""
Custom exceptions for symbolic operations.
"""


class SymbolicError(Exception):
    """Base class for symbolic errors."""


class ParsingError(SymbolicError):
    """Raised when an expression cannot be parsed."""