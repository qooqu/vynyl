"""Flatten arbitrarily nested lists of integers, recursively.

A recursive counterpart to ``flatten.flatten``, with the same behaviour
except that nesting deeper than Python's recursion limit (about 1,000
levels by default) raises ``RecursionError``.
"""

from flatten import NestedList


def recursive_flatten(nested: NestedList) -> list[int]:
    """Return the integers in ``nested`` as one flat list, in order.

    >>> recursive_flatten([[1, 2, [3]], 4])
    [1, 2, 3, 4]

    The input is not modified.

    Raises:
        TypeError: if ``nested`` is not a list, or contains anything other
            than ints and lists. Bools are rejected even though they are ints.
        ValueError: if a list contains itself, directly or indirectly.
        RecursionError: if nesting is deeper than Python's recursion limit.
    """
    if not isinstance(nested, list):
        raise TypeError(f"expected a list, got {type(nested).__name__}")

    flat = []
    # The ids of the lists currently being walked. Finding one of them again
    # means a list contains itself, which would otherwise recurse forever.
    open_ids = set()

    def walk(current: NestedList) -> None:
        if id(current) in open_ids:
            raise ValueError("cannot flatten a list that contains itself")
        open_ids.add(id(current))

        for item in current:
            if isinstance(item, list):
                walk(item)
            elif isinstance(item, int) and not isinstance(item, bool):
                flat.append(item)
            else:
                raise TypeError(
                    f"expected int or list, got {type(item).__name__}: {item!r}"
                )

        open_ids.remove(id(current))

    walk(nested)
    return flat
