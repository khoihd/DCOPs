# Expression functions

Checks expression parsing, evaluation, partial application, and serialization. [test_utils_expressionfunction.py](test_utils_expressionfunction.py)

Run with `uv run python -m pytest tests/unit/test_utils_expressionfunction.py`.

## `TestExpressionFunction`

### [`test_callable`](test_utils_expressionfunction.py#L42)

Creates `f` with `ExpressionFunction('a / b ')`.

Checks that `f(a=4, b=2)` equals `2`.

### [`test_simple_math_expression`](test_utils_expressionfunction.py#L46)

Creates `f` with `ExpressionFunction('a + b ')`.

Checks that `f.expression` equals `'a + b '`.

### [`test_oneline_python_expression`](test_utils_expressionfunction.py#L50)

Creates `f` with `ExpressionFunction(' "ko" if a+b > 10 else a+b')`.

Checks that `f(a=2, b=3)` equals `5` and `f(a=4, b=8)` equals `'ko'`.

### [`test_complex_oneline_exp`](test_utils_expressionfunction.py#L56)

Creates `f` with `ExpressionFunction('0 if round(0.2*a + 0.5*b + 0.8*c) == M else 1000')`.

Checks that `f(a=10, b=10, c=10, M=15)` equals `0`, `f(a=10, b=10, c=10, M=13)` equals `1000`, and `f(a=5, b=2, c=3, M=4)` equals `0`.

### [`test_variable_names`](test_utils_expressionfunction.py#L66)

Creates `f` with `ExpressionFunction('a + b ')` and sets `names` from `f.variable_names`.

Checks that the length of `list(names)` equals `2`, `names` contains `'a'`, and `names` contains `'b'`.

### [`test_should_work_with_partial`](test_utils_expressionfunction.py#L74)

Creates `f` with `ExpressionFunction('a * (b -c)')` and captures `partial(f, c=2)` in `fp`.
Checks that `f(a=2, b=5, c=2)` equals `6` and `f(a=2, b=5, c=2)` equals `fp(a=2, b=5)`.

Captures `partial(f, c=1, a=3)` in `fp`.
Checks that `f(a=3, b=5, c=1)` equals `fp(b=5)`.

### [`test_non_numeric_variable`](test_utils_expressionfunction.py#L84)

Creates `f` with `ExpressionFunction("1 if a == 'A' else 2")`.

Checks that `f(a='A')` equals `1` and `f(a='B')` equals `2`.

### [`test_str_with_function_call`](test_utils_expressionfunction.py#L89)

Creates `r` with `ExpressionFunction('abs(s1 - s2)')`.

Checks that the length of `list(r.variable_names)` equals `2`, `r(s1=2, s2=3)` equals `1`, and `r(s1=3, s2=2)` equals `1`.

### [`test_raise_on_syntax_error`](test_utils_expressionfunction.py#L96)

Checks that `ExpressionFunction('(s1 - s2')` raises `SyntaxError`.

### [`test_simple_repr`](test_utils_expressionfunction.py#L99)

Creates `f` with `ExpressionFunction('a + b ')`.
Checks that `f.expression` equals `'a + b '`.

Converts `f` to its simple representation in `r`.
Checks that the `'expression'` entry in `r` equals `'a + b '`.

### [`test_from_simple_repr`](test_utils_expressionfunction.py#L107)

Creates `f` with `ExpressionFunction('a + b ')`.
Checks that `f.expression` equals `'a + b '`.

Converts `f` to its simple representation in `r` and reconstructs `f2` from `r`.
Checks that `f(a=2, b=3)` equals `f2(a=2, b=3)`, `f2(a=2, b=3)` equals `5`, and `f` equals `f2`.

### [`test_partial`](test_utils_expressionfunction.py#L118)

Creates `f` with `ExpressionFunction('a + b ')` and captures `f.partial(a=2)` in `fp`.

Checks that `fp(b=3)` equals `5` and `'a'` is absent from `fp.variable_names`.

### [`test_fixed_vars`](test_utils_expressionfunction.py#L125)

Creates `f` with `ExpressionFunction('a + b ', b=3)`.

Checks that `f(a=5)` equals `8` and `'b'` is absent from `f.variable_names`.

### [`test_simple_repr_on_partial`](test_utils_expressionfunction.py#L131)

Creates `f` with `ExpressionFunction('a + b')`, captures `f.partial(a=2)` in `fp`, and converts `fp` to its simple representation in `r`.

Checks that the `'expression'` entry in `r` equals `'a + b'`, `r['fixed_vars']` contains `'a'`, and the `'a'` entry in `r['fixed_vars']` equals `2`.

### [`test_from_repr_on_partial`](test_utils_expressionfunction.py#L142)

Creates `f` with `ExpressionFunction('a + b')`, captures `f.partial(a=2)` in `fp`, converts `fp` to its simple representation in `r`, and reconstructs `f1` from `r`.

Checks that `f1(b=3)` equals `5` and `f1(b=5)` equals `f(a=2, b=5)`.

### [`test_hash`](test_utils_expressionfunction.py#L153)

Creates `f` with `ExpressionFunction('a + b')` and captures `hash(f)` in `h`.

Checks that `h` equals `hash(ExpressionFunction('a + b'))` and `h` differs from `hash(ExpressionFunction('a + c'))`.

### [`test_hash_fixed_vars`](test_utils_expressionfunction.py#L160)

Creates `f1` with `ExpressionFunction('a + b', b=1)`, creates `f2` with `ExpressionFunction('a + b', b=2)`, and creates `f3` with `ExpressionFunction('a + b')`.

Checks that the hash of `f1` differs from `hash(f2)` and the hash of `f1` differs from `hash(f3)`.

## Standalone tests

### [`test_type_error_on_incomplete_assignment`](test_utils_expressionfunction.py#L169)

Creates `f` with `ExpressionFunction('a / b ')`.

Checks that `f(a=4)` raises `TypeError`.

### [`test_type_error_on_excessive_assignment`](test_utils_expressionfunction.py#L176)

Creates `f` with `ExpressionFunction('a / b ')`.

Checks that `f(a=4, b=3, c=2)` raises `TypeError`.

### [`test_analyse_ast_simple_expr_no_variable`](test_utils_expressionfunction.py#L183)

Captures `_analyse_ast('3 ')` in `(has_return, exp_vars)`.

Checks that `has_return` evaluates to false and `exp_vars` equals an empty set.

### [`test_analyse_ast_simple_expr_one_variable`](test_utils_expressionfunction.py#L189)

Captures `_analyse_ast('a + 3 ')` in `(has_return, exp_vars)`.

Checks that `has_return` evaluates to false and `exp_vars` equals `{'a'}`.

### [`test_analyse_ast_simple_expr_two_variable`](test_utils_expressionfunction.py#L195)

Captures `_analyse_ast('a + b ')` in `(has_return, exp_vars)`.

Checks that `has_return` evaluates to false and `exp_vars` equals `{'a', 'b'}`.

### [`test_analyse_ast_simple_if_expr`](test_utils_expressionfunction.py#L201)

Captures `_analyse_ast('10 if a == b  else 0')` in `(has_return, exp_vars)`.

Checks that `has_return` evaluates to false and `exp_vars` equals `{'a', 'b'}`.

### [`test_analyse_ast_func_no_variable`](test_utils_expressionfunction.py#L207)

Captures `_analyse_ast('\na = 3\nreturn a\n')` in `(has_return, exp_vars)`.

Checks that `has_return` evaluates to true and `exp_vars` equals an empty set.

### [`test_analyse_ast_func_one_variable`](test_utils_expressionfunction.py#L216)

Captures `_analyse_ast('\na = 3\nreturn a + b\n')` in `(has_return, exp_vars)`.

Checks that `has_return` evaluates to true and `exp_vars` equals `{'b'}`.

### [`test_analyse_ast_func_two_variable`](test_utils_expressionfunction.py#L225)

Captures `_analyse_ast('\nc = 10 *a + 5 * b\nreturn c\n')` in `(has_return, exp_vars)`.

Checks that `has_return` evaluates to true and `exp_vars` equals `{'a', 'b'}`.

### [`test_multiline_expression_starting_with_newline`](test_utils_expressionfunction.py#L234)

Creates `exp` with `ExpressionFunction('\na=3\nreturn a')`.

Checks that `exp()` equals `3`.

### [`test_multiline_expression_no_newline_at_start`](test_utils_expressionfunction.py#L242)

Creates `exp` with `ExpressionFunction('a=3\nreturn a + 2')`.

The test checks the following.

- `exp()` equals `5`.
- `exp(a=4, b=3, c=2)` raises `TypeError`.
- `exp(a=4)` raises `TypeError`.
- `exp(4)` raises `TypeError`.

### [`test_multiline_expression_one_var`](test_utils_expressionfunction.py#L257)

Creates `exp` with `ExpressionFunction('a=3\nreturn a * b')`.

The test checks the following.

- `exp(b=2)` equals `6`.
- `exp()` raises `TypeError`.
- `str(exception.value)` contains `'Missing named argument(s)'`.
- `exp(4)` raises `TypeError`.
- `str(exception.value)` contains `'takes 1 positional argument but 2 were given'`.

### [`test_multiline_expression_with_import`](test_utils_expressionfunction.py#L272)

Creates `exp` with `ExpressionFunction('import math\nreturn math.pi + a')`.

Checks that `exp(a=2)` equals `math.pi + 2` and `exp(2)` raises `TypeError`.

### [`test_multiline_expression_with_fromimport`](test_utils_expressionfunction.py#L283)

Creates `exp` with `ExpressionFunction('from math import pi\nreturn pi + a')`.

Checks that `exp(a=2)` equals `math.pi + 2` and `exp(2)` raises `TypeError`.
