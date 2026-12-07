"""Flatten arbitrarily nested lists of integers."""

from collections.abc import Iterator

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

    The same sublist may appear more than once, as long as it is not
    inside itself:

    >>> shared = [2, 3]
    >>> flatten([shared, [shared], 1])
    [2, 3, 2, 3, 1]

    Deep nesting does not hit the recursion limit:

    >>> deep = [5]
    >>> for _ in range(5000): deep = [deep]
    >>> flatten(deep)
    [5]

    A list that contains itself is rejected:

    >>> loop = [1]
    >>> loop.append(loop)
    >>> flatten(loop)
    Traceback (most recent call last):
        ...
    ValueError: cannot flatten a list that contains itself

    Bools are rejected:

    >>> flatten([1, True])
    Traceback (most recent call last):
        ...
    TypeError: expected int or list, got bool: True
    """
    if not isinstance(nested, list):
        raise TypeError(f"expected a list, got {type(nested).__name__}")
    return list(_iter_ints(nested))


def _iter_ints(root: NestedList) -> Iterator[int]:
    # Each stack entry is a list being walked and an iterator over it.
    # `open_ids` holds the ids of those lists, so a list that contains
    # itself is caught instead of looping forever.
    stack: list[tuple[int, Iterator[int | NestedList]]] = []
    open_ids: set[int] = set()

    def push(lst: NestedList) -> None:
        open_ids.add(id(lst))
        stack.append((id(lst), iter(lst)))

    push(root)
    while stack:
        list_id, items = stack[-1]
        item = next(items, _EXHAUSTED)

        if item is _EXHAUSTED:
            stack.pop()
            open_ids.remove(list_id)
        elif isinstance(item, list):
            if id(item) in open_ids:
                raise ValueError("cannot flatten a list that contains itself")
            push(item)
        elif isinstance(item, int) and not isinstance(item, bool):
            yield item
        else:
            raise TypeError(
                f"expected int or list, got {type(item).__name__}: {item!r}"
            )
