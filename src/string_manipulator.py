"""Utilities for basic string manipulation."""


def reverse(text: str) -> str:
    """Return *text* with its characters in reverse order.

    :param text: The string to reverse.
    :return: A new string in reverse order.
    """
    return text[::-1]