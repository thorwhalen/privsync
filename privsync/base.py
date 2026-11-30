"""The error every privsync function raises for an expected failure."""

__all__ = ["PrivsyncError"]


class PrivsyncError(Exception):
    """An expected failure with a message meant for the person or agent that asked."""
