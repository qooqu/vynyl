# flatten

`flatten(nested)` turns an arbitrarily nested list of integers into a flat list of integers.

```python
>>> from flatten import flatten
>>> flatten([[1, 2, [3]], 4])
[1, 2, 3, 4]
```

## Running the tests

Requires Python 3.12+.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install pytest
pytest
```

After the first time, just activate the virtual environment and run `pytest`. `pytest` also runs the examples in the docstrings.

## Spec

> Write some code to flatten an array of arbitrarily nested arrays of integers into a flat array of integers. e.g. `[[1,2,[3]],4]` -> `[1,2,3,4]`.
>
> Please submit your code as if it were intended for production. Details matter - please include tests and make your code simple and idiomatic.

## Design choices

- **Iterative, not recursive.** A recursive version is shorter, but it fails with `RecursionError` at about 1,000 levels of nesting. "Arbitrarily nested" rules that out, so the function walks the input with an explicit stack instead.
- **Strict about types.** Anything other than an `int` or a `list` raises `TypeError` and names the bad value. That includes `bool`, which Python treats as an `int` but is almost always a bug here. Silently skipping or converting bad values would hide problems upstream.
- **Catches lists that contain themselves.** A self-referencing list would otherwise loop forever, so it raises `ValueError`. The same sublist can still appear more than once, as long as it doesn't contain itself.
- **Returns a new list.** The input is never modified.

## How this was built

I used Claude Code, an AI coding assistant, on this project. I treated what it wrote as a draft to review, not as finished code:

- **Checked it against the brief.** An earlier version worked but was more complicated than "simple" allows, with a separate generator, a helper function and a long docstring. I had it cut down to one function, keeping only what deep nesting and cycle detection need.
- **Made sure I understand every line,** by stepping through the loop pass by pass on an example input.
- **Verified every change** by running the tests and doctests, and a linter, before committing.
- **Kept dependencies to a minimum.** There are no runtime dependencies. pytest is installed only in a virtual environment.
- **Kept the AI's part visible.** Commits it helped with end with a `Co-Authored-By` line.
