import copy
import sys

import pytest

from flatten import flatten
from recursive_flatten import recursive_flatten
from recursive_generator_flatten import recursive_generator_flatten


@pytest.fixture(
    params=[flatten, recursive_flatten, recursive_generator_flatten],
    ids=["iterative", "recursive", "generator"],
)
def flatten_fn(request):
    return request.param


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
def test_flatten(nested, expected, flatten_fn):
    assert flatten_fn(nested) == expected


def _deeply_nested(value):
    nested = [value]
    for _ in range(sys.getrecursionlimit() * 10):
        nested = [nested]
    return nested


def test_nesting_deeper_than_recursion_limit():
    assert flatten(_deeply_nested(7)) == [7]


@pytest.mark.parametrize(
    "recursive_fn",
    [recursive_flatten, recursive_generator_flatten],
    ids=["recursive", "generator"],
)
def test_recursive_versions_are_limited_by_recursion_limit(recursive_fn):
    with pytest.raises(RecursionError):
        recursive_fn(_deeply_nested(7))


def test_does_not_modify_input(flatten_fn):
    nested = [[1, 2, [3]], 4]
    original = copy.deepcopy(nested)

    flatten_fn(nested)

    assert nested == original


def test_same_sublist_used_twice_is_not_a_cycle(flatten_fn):
    shared = [1, [2]]

    assert flatten_fn([shared, shared]) == [1, 2, 1, 2]


@pytest.mark.parametrize(
    "bad_item",
    [1.5, "1", None, True, (1, 2), {1}],
    ids=["float", "str", "None", "bool", "tuple", "set"],
)
def test_rejects_non_int_items(bad_item, flatten_fn):
    with pytest.raises(TypeError, match="expected int or list"):
        flatten_fn([1, [2, bad_item]])


@pytest.mark.parametrize(
    "not_a_list",
    [None, 1, "123", (1, 2)],
    ids=["None", "int", "str", "tuple"],
)
def test_rejects_non_list_input(not_a_list, flatten_fn):
    with pytest.raises(TypeError, match="expected a list"):
        flatten_fn(not_a_list)


def _contains_itself():
    nested = [1, [2]]
    nested[1].append(nested)
    return nested


@pytest.mark.parametrize(
    "flatten_fn", [flatten, recursive_flatten], ids=["iterative", "recursive"]
)
def test_rejects_list_that_contains_itself(flatten_fn):
    with pytest.raises(ValueError, match="contains itself"):
        flatten_fn(_contains_itself())


def test_generator_version_fails_on_list_that_contains_itself():
    with pytest.raises(RecursionError):
        recursive_generator_flatten(_contains_itself())
