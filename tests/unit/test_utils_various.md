# Callable argument utilities

Checks how function arguments are discovered for ordinary functions, lambdas, expressions, and partial functions. [test_utils_various.py](test_utils_various.py)

Run with `uv run python -m pytest tests/unit/test_utils_various.py`.

## `FuncArgsTests`

### [`test_one_arg`](test_utils_various.py#L39)

Captures `func_args(f)` in `var_list`.

Checks that `var_list` equals `['a']`.

### [`test_two_arg`](test_utils_various.py#L46)

Captures `func_args(f)` in `var_list`.

Checks that `var_list` equals `['a', 'b']`.

### [`test_one_partial`](test_utils_various.py#L53)

Captures `func_args(f)` in `var_list`.
Checks that `var_list` equals `['a', 'b', 'c']`.

Captures `partial(f, b=2)` in `f2` and captures `func_args(f2)` in `var_list`.
Checks that `var_list` equals `['a', 'c']`.

### [`test_one_partial_twice`](test_utils_various.py#L66)

Captures `func_args(f)` in `var_list`.
Checks that `var_list` equals `['a', 'b', 'c']`.

Captures `partial(f, b=2)` in `f2`, captures `partial(f2, a=2)` in `f3`, and captures `func_args(f3)` in `var_list`.
Checks that `var_list` equals `['c']`.

### [`test_lambda`](test_utils_various.py#L80)

Captures `func_args(f)` in `var_list`.

Checks that `var_list` equals `['a', 'b']`.

### [`test_expression_function`](test_utils_various.py#L88)

Creates `f` with `ExpressionFunction('a + b + v1')` and captures `func_args(f)` in `var_list`.

The test checks the following.

- `var_list` contains `'a'`.
- `var_list` contains `'b'`.
- `var_list` contains `'v1'`.
- The length of `var_list` equals `3`.
