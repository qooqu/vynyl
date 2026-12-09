"""Flatten arbitrarily nested lists of integers, with a recursive generator.

Behaves like ``flatten.flatten``, except that nesting deeper than Python's
recursion limit raises ``RecursionError``, and so does a list that contains
itself, since walking it recurses forever.
"""

from collections.abc import Iterator

from flatten import NestedList


def recursive_generator_flatten(nested: NestedList) -> list[int]:
    """Return the integers in ``nested`` as one flat list, in order.

    >>> recursive_generator_flatten([[1, 2, [3]], 4])
    [1, 2, 3, 4]

    The input is not modified.

    Raises:
        TypeError: if ``nested`` is not a list, or contains anything other
            than ints and lists. Bools are rejected even though they are ints.
        RecursionError: if nesting is deeper than Python's recursion limit,
            or a list contains itself.
    """
    if not isinstance(nested, list):
        raise TypeError(f"expected a list, got {type(nested).__name__}")
    return list(_flatten(nested))


def _flatten(nested: NestedList) -> Iterator[int]:
    for item in nested:
        if isinstance(item, list):
            yield from _flatten(item)
        elif isinstance(item, int) and not isinstance(item, bool):
            yield item
        else:
            raise TypeError(
                f"expected int or list, got {type(item).__name__}: {item!r}"
            )
