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

## Design choices

- **Iterative, not recursive.** A recursive version is shorter, but it fails with `RecursionError` at about 1,000 levels of nesting. "Arbitrarily nested" rules that out, so the function walks the input with an explicit stack instead.
- **Strict about types.** Anything other than an `int` or a `list` raises `TypeError` and names the bad value. That includes `bool`, which Python treats as an `int` but is almost always a bug here. Silently skipping or converting bad values would hide problems upstream.
- **Catches lists that contain themselves.** A self-referencing list would otherwise loop forever, so it raises `ValueError`. The same sublist can still appear more than once, as long as it doesn't contain itself.
- **Returns a new list.** The input is never modified.
