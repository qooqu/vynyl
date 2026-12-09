"""Flatten arbitrarily nested lists of integers."""

type NestedList = list[int | NestedList]

_EXHAUSTED = object()


def flatten(nested: NestedList) -> list[int]:
    """Return the integers in ``nested`` as one flat list, in order.

    >>> flatten([[1, 2, [3]], 4])
    [1, 2, 3, 4]

    The input is walked iteratively, so nesting depth is not limited by
    Python's recursion limit. The input is not modified.

    Raises:
        TypeError: if ``nested`` is not a list, or contains anything other
            than ints and lists. Bools are rejected even though they are ints.
        ValueError: if a list contains itself, directly or indirectly.
    """
    if not isinstance(nested, list):
        raise TypeError(f"expected a list, got {type(nested).__name__}")

    flat = []
    # For each list being walked, innermost last: its id, and an iterator
    # over the items in it that haven't been reached yet.
    stack = [(id(nested), iter(nested))]
    # The ids of the lists on the stack. Finding one of them again means a
    # list contains itself, which would otherwise loop forever.
    open_ids = {id(nested)}

    while stack:
        list_id, remaining = stack[-1]
        item = next(remaining, _EXHAUSTED)

        if item is _EXHAUSTED:
            stack.pop()
            open_ids.remove(list_id)
        elif isinstance(item, list):
            if id(item) in open_ids:
                raise ValueError("cannot flatten a list that contains itself")
            stack.append((id(item), iter(item)))
            open_ids.add(id(item))
        elif isinstance(item, int) and not isinstance(item, bool):
            flat.append(item)
        else:
            raise TypeError(
                f"expected int or list, got {type(item).__name__}: {item!r}"
            )

    return flat
