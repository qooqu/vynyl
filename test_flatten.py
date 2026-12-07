import copy
import sys

import pytest

from flatten import flatten


@pytest.mark.parametrize(
    ("nested", "expected"),
    [
        ([[1, 2, [3]], 4], [1, 2, 3, 4]),
        ([], []),
        ([1, 2, 3], [1, 2, 3]),
        ([[[]], [], [[], []]], []),
        ([[[[[5]]]]], [5]),
        ([1, [2, [3, [4]], 5], 6], [1, 2, 3, 4, 5, 6]),
        ([3, [1, 2], 1], [3, 1, 2, 1]),
        ([-1, 0, [10**30]], [-1, 0, 10**30]),
    ],
    ids=[
        "example from spec",
        "empty",
        "already flat",
        "only empty lists",
        "single deeply nested value",
        "mixed depths",
        "keeps order and duplicates",
        "negative, zero and big ints",
    ],
)
def test_flatten(nested, expected):
    assert flatten(nested) == expected


def test_nesting_deeper_than_recursion_limit():
    depth = sys.getrecursionlimit() * 10
    nested = [7]
    for _ in range(depth):
        nested = [nested]

    assert flatten(nested) == [7]


def test_does_not_modify_input():
    nested = [[1, 2, [3]], 4]
    original = copy.deepcopy(nested)

    flatten(nested)

    assert nested == original


def test_same_sublist_used_twice_is_not_a_cycle():
    shared = [1, [2]]

    assert flatten([shared, shared]) == [1, 2, 1, 2]


@pytest.mark.parametrize(
    "bad_item",
    [1.5, "1", None, True, (1, 2), {1}],
    ids=["float", "str", "None", "bool", "tuple", "set"],
)
def test_rejects_non_int_items(bad_item):
    with pytest.raises(TypeError, match="expected int or list"):
        flatten([1, [2, bad_item]])


@pytest.mark.parametrize(
    "not_a_list",
    [None, 1, "123", (1, 2)],
    ids=["None", "int", "str", "tuple"],
)
def test_rejects_non_list_input(not_a_list):
    with pytest.raises(TypeError, match="expected a list"):
        flatten(not_a_list)


def test_rejects_list_that_contains_itself():
    nested = [1, [2]]
    nested[1].append(nested)

    with pytest.raises(ValueError, match="contains itself"):
        flatten(nested)
