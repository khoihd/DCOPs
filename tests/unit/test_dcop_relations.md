# DCOP relation types and operations

Covers relation arity and scope, lookup, slicing, equality, serialization, and utility operations on assignments and relations. [test_dcop_relations.py](test_dcop_relations.py)

Run with `uv run python -m pytest tests/unit/test_dcop_relations.py`.

Run the performance cases with `uv run python -m pytest tests/unit/test_dcop_relations.py -m perf`.

## `ZeroAryRelationTest`

In the shared setup, `self.r0` comes from `ZeroAryRelation('r0', 42)`.

### [`test_properties`](test_dcop_relations.py#L76)

Inspects a constant relation named `r0`. Arity zero means the relation has no variables, so the scope is empty and the shape is the empty tuple.

### [`test_get_value`](test_dcop_relations.py#L82)

Reads the constant `42` both by calling the relation with no arguments and by passing an empty assignment to the lookup method. Adding any assignment entries must raise `ValueError`.

### [`test_set_value`](test_dcop_relations.py#L93)

Sets value `21` in `self.r0` for assignment `{}` and stores the returned relation as `r1`.

Checks that `r1()` equals `21`.

### [`test_slicing_on_no_var_is_ok`](test_dcop_relations.py#L97)

Slices `self.r0` using `{}` and saves the result as `r1`.

Checks that `r1()` equals `42`.

### [`test_slicing_on_variable_raises_valueerror`](test_dcop_relations.py#L101)

Checks that `self.r0.slice({'x1': 'a'})` raises `ValueError`.

### [`test_set_value_for_assignement`](test_dcop_relations.py#L105)

Sets the scalar result to `4` for the only possible assignment, the empty one. The returned relation evaluates to the new value and has a different identity and hash from the original.

### [`test_simple_repr`](test_dcop_relations.py#L112)

Converts `self.r0` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'r0'` and the `'value'` entry in `r` equals `42`.

### [`test_from_repr`](test_dcop_relations.py#L118)

Converts `self.r0` to its simple representation in `r` and reconstructs `r1` from `r`.

Checks that `r1` equals `self.r0`.

### [`test_hash`](test_dcop_relations.py#L125)

Captures `hash(self.r0)` in `h`.

The test checks the following.

- `h` is a non-`None` value.
- `h` equals `hash(ZeroAryRelation('r0', 42))`.
- `h` differs from `hash(ZeroAryRelation('r1', 42))`.
- `h` differs from `hash(ZeroAryRelation('r0', 43))`.

## `UnaryFunctionRelationTest`

In the shared setup, `self.x1` comes from `Variable('x1', [1, 3, 5])` and `self.r0` comes from `UnaryFunctionRelation('r0', self.x1, lambda x: x * 2)`.

### [`test_properties`](test_dcop_relations.py#L139)

The test checks the following.

- The arity of `self.r0` equals `1`.
- The name of `self.r0` equals `'r0'`.
- The ordered scope of `self.r0` equals `[self.x1]` as an ordered sequence.
- The shape of `self.r0` equals `(3,)`.

### [`test_slicing_on_no_var_is_ok`](test_dcop_relations.py#L145)

Slices `self.r0` using `{}` and saves the result as `r1`.

Checks that the arity of `r1` equals `1` and `r1(3)` equals `6`.

### [`test_slicing_on_existing_var_is_ok`](test_dcop_relations.py#L151)

Fixes the only variable at `3` in a relation that doubles its input. The slice becomes a constant relation of arity zero whose value is `6`.

### [`test_slicing_on_unknown_var_raises_valueerror`](test_dcop_relations.py#L157)

Checks that `self.r0.slice({'unknown': 3})` raises `ValueError`.

### [`test_slicing_on_more_than_one_var_raises_valueerror`](test_dcop_relations.py#L160)

Checks that `self.r0.slice({'x1': 3, 'x2': 5})` raises `ValueError` and `self.r0.slice({'x1': 3, 'x2': 5, 'x3': 7})` raises `ValueError`.

### [`test_get_value`](test_dcop_relations.py#L164)

Checks that `self.r0(3)` equals `6` and `self.r0(3, 4)` raises `ValueError`.

### [`test_get_value_dict`](test_dcop_relations.py#L168)

Checks that `self.r0(**{'x1': 3})` equals `6`.

### [`test_eq`](test_dcop_relations.py#L171)

Creates `f1` with `UnaryFunctionRelation('f1', self.x1, ExpressionFunction('x1 * 0.8'))` and creates `f2` with `UnaryFunctionRelation('f1', self.x1, ExpressionFunction('x1 * 0.8'))`.

Checks that `f1` equals `f2`.

### [`test_not_eq`](test_dcop_relations.py#L177)

Creates `f1` with `UnaryFunctionRelation('f1', self.x1, ExpressionFunction('x1 * 0.8'))` and creates `f2` with `UnaryFunctionRelation('f2', self.x1, ExpressionFunction('x1 * 0.8'))`.

Checks that `f1` differs from `f2`.

### [`test_raise_on_simple_repr_witharbitrary_function`](test_dcop_relations.py#L183)

Checks that `simple_repr(self.r0)` raises `SimpleReprException`.

### [`test_simple_repr_with_expression_function`](test_dcop_relations.py#L186)

Creates `f1` with `UnaryFunctionRelation('f1', self.x1, ExpressionFunction('x1 * 0.8'))` and converts `f1` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'f1'`, the `'name'` entry in `r['variable']` equals `'x1'`, and the `'expression'` entry in `r['rel_function']` equals `'x1 * 0.8'`.

### [`test_from_repr_with_expression_function`](test_dcop_relations.py#L194)

Creates `f1` with `UnaryFunctionRelation('f1', self.x1, ExpressionFunction('x1 * 0.8'))`, converts `f1` to its simple representation in `r`, and reconstructs `f2` from `r`.

The test checks the following.

- The name of `f2` equals `'f1'`.
- The ordered scope of `f2` equals `[self.x1]` as an ordered sequence.
- `f1.expression` equals `f2.expression`.
- `f1` equals `f2`.

### [`test_hash`](test_dcop_relations.py#L205)

Captures `hash(self.r0)` in `h`.

Checks that `h` is a non-`None` value and `h` differs from `hash(UnaryFunctionRelation('r0', self.x1, lambda x: x * 2))`.

### [`test_hash_expression`](test_dcop_relations.py#L214)

Creates `r0` with `UnaryFunctionRelation('r0', self.x1, ExpressionFunction('x * 2'))` and captures `hash(r0)` in `h`.
Checks that `h` is a non-`None` value, `h` equals `hash(UnaryFunctionRelation('r0', self.x1, ExpressionFunction('x * 2')))`, and `h` differs from `hash(UnaryFunctionRelation('r1', self.x1, ExpressionFunction('x * 2')))`.

Creates `x2` with `Variable('x2', [1, 3, 5])`.
Checks that `h` differs from `hash(UnaryFunctionRelation('r0', x2, ExpressionFunction('x * 2')))`.

## `UnaryBooleanRelationTest`

In the shared setup, `self.x1` comes from `Variable('x1', [0, 3, False, True])` and `self.r0` comes from `UnaryBooleanRelation('r0', self.x1)`.

### [`test_properties`](test_dcop_relations.py#L238)

The test checks the following.

- The arity of `self.r0` equals `1`.
- The name of `self.r0` equals `'r0'`.
- The ordered scope of `self.r0` equals `[self.x1]`.
- The shape of `self.r0` equals `(4,)`.

### [`test_slice_on_known_var_is_ok`](test_dcop_relations.py#L244)

Slices `self.r0` using `{self.x1.name: 3}` and saves the result as `r1`.
Checks that the arity of `r1` equals `0` and `r1()` is exactly `True`.

Slices `self.r0` using `{self.x1.name: 0}` and saves the result as `r1`.
Checks that the arity of `r1` equals `0` and `r1()` is exactly `False`.

Slices `self.r0` using `{self.x1.name: False}` and saves the result as `r1`.
Checks that the arity of `r1` equals `0` and `r1()` is exactly `False`.

Slices `self.r0` using `{self.x1.name: True}` and saves the result as `r1`.
Checks that the arity of `r1` equals `0` and `r1()` is exactly `True`.

### [`test_slice_on_unknown_var_raises`](test_dcop_relations.py#L262)

Checks that `self.r0.slice({'unknown': 4})` raises `ValueError`.

### [`test_slice_on_more_than_one_var_raises`](test_dcop_relations.py#L265)

Checks that `self.r0.slice({'u1': 4, 'u2': 8})` raises `ValueError`.

### [`test_get_value`](test_dcop_relations.py#L268)

The test checks the following.

- `self.r0(3)` is exactly `True`.
- `self.r0(True)` is exactly `True`.
- `self.r0(0)` is exactly `False`.
- `self.r0(False)` is exactly `False`.
- `self.r0(3, 4)` raises `ValueError`.
- The value of `self.r0` for assignment `[0]` is exactly `False`.
- The value of `self.r0` for assignment `{'x1': 3}` is exactly `True`.

### [`test_simple_repr`](test_dcop_relations.py#L278)

Converts `self.r0` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'r0'` and the `'name'` entry in `r['var']` equals `'x1'`.

### [`test_from_repr`](test_dcop_relations.py#L284)

Converts `self.r0` to its simple representation in `r` and reconstructs `r1` from `r`.

Checks that `r1` equals `self.r0` and `r1(3)` is exactly `True`.

### [`test_hash`](test_dcop_relations.py#L291)

Captures `hash(self.r0)` in `h`.
Checks that `h` is a non-`None` value, `h` equals `hash(UnaryBooleanRelation('r0', self.x1))`, and `h` differs from `hash(UnaryBooleanRelation('r1', self.x1))`.

Creates `x2` with `Variable('x2', [1, 3, 5])`.
Checks that `h` differs from `UnaryBooleanRelation('r0', x2)`.

## `NAryFunctionRelationTests`

### [`test_init_with_name`](test_dcop_relations.py#L304)

Creates `x1` with `Variable('x1', [2, 4, 1])` and creates `r1` with `NAryFunctionRelation(f, [x1], name='pouet')`.

Checks that the name of `r1` equals `'pouet'`.

### [`test_init_one_var`](test_dcop_relations.py#L314)

Creates `x1` with `Variable('x1', [2, 4, 1])` and creates `r1` with `NAryFunctionRelation(f, [x1])`.

The test checks the following.

- The name of `r1` equals `'f'`.
- The arity of `r1` equals `1`.
- The ordered scope of `r1` equals `[x1]`.
- The shape of `r1` equals `(3,)`.

### [`test_slice_with_no_var_is_ok`](test_dcop_relations.py#L327)

Creates `x1` with `Variable('x1', [2, 4, 1])`, creates `x2` with `Variable('x2', [2, 4, 1])`, creates `r1` with `NAryFunctionRelation(f, [x1, x2])`, and slices `r1` using `{}` and saves the result as `r2`.

Checks that the arity of `r2` equals `2`, the ordered scope of `r2` equals `[x1, x2]`, and `r2(x1=4, x2=3)` equals `15`.

### [`test_slice_with_too_many_var_raises`](test_dcop_relations.py#L342)

Creates `x1` with `Variable('x1', [2, 4, 1])` and creates `r1` with `NAryFunctionRelation(f, [x1])`.

Checks that `r1.slice({x1.name: 4, 'invalid': 8})` raises `ValueError`.

### [`test_slice_on_unknown_var_raises`](test_dcop_relations.py#L351)

Creates `x1` with `Variable('x1', [2, 4, 1])`, creates `x2` with `Variable('x2', [2, 4, 1])`, and creates `r1` with `NAryFunctionRelation(f, [x1, x2])`.

Checks that `r1.slice({'invalid': 8})` raises `ValueError` and `r1.slice({x1.name: 4, 'invalid': 8})` raises `ValueError`.

### [`test_slice_one_var_is_ok`](test_dcop_relations.py#L362)

Creates `x1` with `Variable('x1', [2, 4, 1])`, creates `r1` with `NAryFunctionRelation(f, [x1])`, and slices `r1` using `{x1.name: 4}` and saves the result as `r2`.

Checks that the arity of `r2` equals `0`, the ordered scope of `r2` equals an empty list, and `r2()` equals `12`.

### [`test_slice_two_var_is_ok`](test_dcop_relations.py#L376)

Creates `x1` with `Variable('x1', [2, 4, 6])`, creates `x2` with `Variable('x2', [1, 3, 5])`, creates `r1` with `NAryFunctionRelation(f, [x1, x2])`, and slices `r1` using `{x1.name: 4}` and saves the result as `r2`.

Checks that the arity of `r2` equals `1`, the ordered scope of `r2` equals `[x2]`, and `r2(5)` equals `9`.

### [`test_get_value_as_array`](test_dcop_relations.py#L391)

Creates `x1` with `Variable('x1', [2, 4, 6])`, creates `x2` with `Variable('x2', [1, 3, 5])`, and creates `r1` with `NAryFunctionRelation(f, [x1, x2])`.

Checks that the value of `r1` for assignment `[2, 3]` equals `5` and `r1(2, 3)` equals `5`.

### [`test_get_value_as_dict`](test_dcop_relations.py#L406)

Creates `x1` with `Variable('x1', [2, 4, 6])`, creates `x2` with `Variable('x2', [1, 3, 5])`, and creates `r1` with `NAryFunctionRelation(f, [x1, x2])`.

Checks that the value of `r1` for assignment `{'x2': 1, 'x1': 4}` equals `3` and the value of `r1` for assignment `{'x1': 1, 'x2': 4}` equals `-3`.

### [`test_fct_1vars`](test_dcop_relations.py#L420)

Creates `x1` with `Variable('x1', d1)` and creates `ff` with `NAryFunctionRelation(fct, [x1])`.

Checks that `ff('a')` equals `1`, `ff('b')` equals `0`, and `ff('c')` equals `0`.

### [`test_fct_2vars`](test_dcop_relations.py#L435)

Creates `x1` with `Variable('x1', d1)`, creates `x2` with `Variable('x2', d2)`, and creates `ff` with `NAryFunctionRelation(fct, [x1, x2])`.

The test checks the following.

- `ff('a', 'b')` equals `0`.
- `ff('a', 'a')` equals `1`.
- `ff('b', 'b')` equals `1`.
- The value of `ff` for assignment `['a', 'b']` equals `0`.
- The value of `ff` for assignment `['b', 'b']` equals `1`.
- The value of `ff` for assignment `['c', 'b']` equals `0`.

### [`test_fct_3vars`](test_dcop_relations.py#L454)

Creates `x1` with `Variable('x1', d1)`, creates `x2` with `Variable('x2', d2)`, creates `x3` with `Variable('x3', d3)`, and creates `ff` with `NAryFunctionRelation(fct, [x1, x2, x3])`.

The test checks the following.

- `ff('a', 'b', 'c')` equals `0`.
- The value of `ff` for assignment `['a', 'b', 'c']` equals `0`.
- The value of `ff` for assignment `{'x1': 'a', 'x2': 'b', 'x3': 'c'}` equals `0`.
- `ff('b', 'b', 'c')` equals `1`.
- `ff('b', 'b', 'b')` equals `3`.

### [`test_eq`](test_dcop_relations.py#L479)

Creates `x1` with `Variable('x1', [1, 2, 3])`, creates `x2` with `Variable('x2', [1, 2])`, creates `r1` with `NAryFunctionRelation(f, [x1, x2])`, and creates `r2` with `NAryFunctionRelation(f, [x1, x2])`.

Checks that `r1` equals `r2`.

### [`test_eq_explicit_name`](test_dcop_relations.py#L491)

Creates `x1` with `Variable('x1', [1, 2, 3])`, creates `x2` with `Variable('x2', [1, 2])`, creates `r1` with `NAryFunctionRelation(f, [x1, x2], name='f')`, and creates `r2` with `NAryFunctionRelation(f, [x1, x2], name='f')`.

Checks that `r1` equals `r2`.

### [`test_eq_expression_function`](test_dcop_relations.py#L503)

- Creates `x1` with `Variable('x1', [1, 2, 3])`.
- Creates `x2` with `Variable('x2', [1, 2])`.
- Creates `r1` with `NAryFunctionRelation(ExpressionFunction('x1 + x2'), [x1, x2], name='f')`.
- Creates `r2` with `NAryFunctionRelation(ExpressionFunction('x1 + x2'), [x1, x2], name='f')`.

Checks that `r1` equals `r2`.

### [`test_not_eq`](test_dcop_relations.py#L512)

- Creates `r1` with `NAryFunctionRelation(f, [x1, x2], name='r1')`.
- Creates `r2` with `NAryFunctionRelation(f, [x1, x2])`.
- Creates `r3` with `NAryFunctionRelation(lambda x, y: x + y, [x1, x2], name='r1')`.
- Creates `r4` with `NAryFunctionRelation(lambda x, y: x + y, [x1, x2], name='r4')`.

Checks that `r1` differs from `r2`, `r1` differs from `r3`, and `r1` differs from `r4`.

### [`test_raise_on_simple_repr_with_arbitrary_function`](test_dcop_relations.py#L528)

Creates `x1` with `Variable('x1', [1, 2, 3])`, creates `x2` with `Variable('x2', [1, 2])`, and creates `r1` with `NAryFunctionRelation(f, [x1, x2], name='r1')`.

Checks that `simple_repr(r1)` raises `SimpleReprException`.

### [`test_simple_repr_with_expression_function`](test_dcop_relations.py#L539)

Creates `x1` with `Variable('x1', [1, 2, 3])`, creates `x2` with `Variable('x2', [1, 2])`, creates `r1` with `NAryFunctionRelation(ExpressionFunction('x1 + x2'), [x1, x2], name='r1')`, and converts `r1` to its simple representation in `r`.

The test checks the following.

- The `'name'` entry in `r` equals `'r1'`.
- The length of `r['variables']` equals `2`.
- The `'name'` entry in `r['variables'][0]` equals `'x1'`.
- The `'name'` entry in `r['variables'][1]` equals `'x2'`.
- The `'expression'` entry in `r['f']` equals `'x1 + x2'`.

### [`test_from_repr_with_expression_function`](test_dcop_relations.py#L552)

Creates `x2` with `Variable('x2', [1, 2])`, creates `r1` with `NAryFunctionRelation(ExpressionFunction('x1 + x2'), [x1, x2], name='r1')`, converts `r1` to its simple representation in `r`, and reconstructs `r2` from `r`.

Checks that `r1` equals `r2`.

### [`test_to_repr_when_slicing`](test_dcop_relations.py#L562)

Creates `x1` with `Variable('x1', [2, 4, 1])`, creates `r1` with `NAryFunctionRelation(ExpressionFunction('x1 * 3'), [x1])`, and slices `r1` using `{x1.name: 4}` and saves the result as `r2`.
Checks that the arity of `r2` equals `0`, the ordered scope of `r2` equals an empty list, and `r2()` equals `12`.

Converts `r2` to its simple representation in `r`.
Checks that `r` is a non-`None` value.

### [`test_to_repr_when_slicing_2`](test_dcop_relations.py#L575)

- Creates `x1` with `Variable('x1', [1, 2, 3])`.
- Creates `x2` with `Variable('x2', [1, 2, 3])`.
- Creates `r1` with `NAryFunctionRelation(ExpressionFunction('x1 + x2'), [x1, x2], name='r1')`.
- Slices `r1` using `{x1.name: 4}` and saves the result as `r2`.

The test checks the following.

- The arity of `r2` equals `1`.
- The ordered scope of `r2` equals `[x2]`.
- `r2(x2=10)` equals `14`.
- The name of `r1` equals `'r1'`.
- The name of `r2` equals `'r1'`.

Converts `r2` to its simple representation in `r`.
Checks that `r` is a non-`None` value.

### [`test_hash_with_expressionfunction`](test_dcop_relations.py#L591)

Creates `x1` with `Variable('x1', [2, 4, 1])`, creates `x2` with `Variable('x2', [2, 4, 1])`, creates `r1` with `NAryFunctionRelation(ExpressionFunction('x1 * 3 + x2'), [x1, x2])`, and captures `hash(r1)` in `h`.

The test checks the following.

- `h` is a non-`None` value.
- `h` equals `hash(NAryFunctionRelation(ExpressionFunction('x1 * 3 + x2'), [x1, x2]))`.
- `h` differs from `hash(NAryFunctionRelation(ExpressionFunction('x1 * 3 + x2'), [x1, x2], name='foo'))`.
- `h` differs from `hash(NAryFunctionRelation(ExpressionFunction('x1 * 2 + x2'), [x1, x2]))`.

### [`test_hash_not_equal_with_lambda`](test_dcop_relations.py#L616)

Creates `x1_v` with `Variable('x1', [2, 4, 1])`, creates `x2_v` with `Variable('x2', [2, 4, 1])`, creates `r1` with `NAryFunctionRelation(lambda x1, x2: x1 * 3 + x2, [x1_v, x2_v])`, and captures `hash(r1)` in `h`.

Checks that `h` is a non-`None` value and `h` differs from `hash(NAryFunctionRelation(lambda x1, x2: x1 * 3 + x2, [x1_v, x2_v]))`.

### [`test_function_with_kwargs`](test_dcop_relations.py#L628)

Creates `v2` with `Variable('v2', [1, 2, 3])`, creates `v3` with `Variable('v3', [1, 2, 3])`, creates `r` with `NAryFunctionRelation(f, [v1, v2, v3], 'f_rel')`, and captures `r(v1=2, v3=1, v2=1)` in `obtained`.
Checks that `obtained` equals `4`.

Slices `r` using `{'v1': 3}` and saves the result as `sliced`.
The test checks the following.

- `sliced(v2=2, v3=2)` equals `7`.
- The length of `sliced.dimensions` equals `2`.
- `sliced.dimensions` contains `v2`.
- `sliced.dimensions` contains `v3`.

### [`test_function_with_varargs`](test_dcop_relations.py#L651)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `v2` with `Variable('v2', [1, 2, 3])`, creates `v3` with `Variable('v3', [1, 2, 3])`, and creates `r` with `NAryFunctionRelation(f, [v1, v2, v3], 'f_rel')`.

Checks that `r(v1=2, v3=1, v2=1)` raises `TypeError`.

## `NAryFunctionRelationDecoratorTests`

### [`test_1var`](test_dcop_relations.py#L669)

Captures `list(range(10))` in `domain` and creates `x1` with `Variable('x1', domain)`.

The test checks the following.

- The name of `x1_cost` equals `'x1_cost'`.
- The arity of `x1_cost` equals `1`.
- `[v.name for v in x1_cost.dimensions]` contains `'x1'`.
- The ordered scope of `x1_cost` equals `[x1]`.
- `x1_cost(2)` equals `1.6`.

### [`test_2var`](test_dcop_relations.py#L684)

Captures `list(range(10))` in `domain`, creates `x1` with `Variable('x1', domain)`, and creates `x2` with `Variable('x2', domain)`.

The test checks the following.

- The name of `phi` equals `'phi'`.
- The arity of `phi` equals `2`.
- `[v.name for v in phi.dimensions]` contains `'x1'`.
- `[v.name for v in phi.dimensions]` contains `'x2'`.
- `phi(2, 3)` equals `5`.

## `NAryMatrixRelationInitTest`

### [`test_init_zero_no_var`](test_dcop_relations.py#L717)

Creates `u1` with `NAryMatrixRelation([])`.
Checks that the ordered scope of `u1` equals an empty list and the arity of `u1` equals `0`.

Captures `u1.get_value_for_assignment([])` in `val`.
Checks that `val` equals `0`.

### [`test_init_zero_one_var`](test_dcop_relations.py#L726)

Captures `get_1var_rel()` in `(x1, u1)`.

Checks that the ordered scope of `u1` equals `[x1]`, the arity of `u1` equals `1`, and the shape of `u1` equals `(3,)`.

### [`test_init_zero_2var`](test_dcop_relations.py#L733)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['1', '2'])`, and creates `u1` with `NAryMatrixRelation([x1, x2])`.

Checks that the ordered scope of `u1` equals `[x1, x2]`, the arity of `u1` equals `2`, and the shape of `u1` equals `(3, 2)`.

### [`test_init_matrix_one_var`](test_dcop_relations.py#L742)

Captures `get_1var_rel()` in `(x1, u1)`.

Checks that the ordered scope of `u1` equals `[x1]`, the arity of `u1` equals `1`, and the shape of `u1` equals `(3,)`.

### [`test_init_array_one_var`](test_dcop_relations.py#L749)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])` and creates `u1` with `NAryMatrixRelation([x1], [0, 2, 3])`.

The test checks the following.

- The ordered scope of `u1` equals `[x1]`.
- The arity of `u1` equals `1`.
- The shape of `u1` equals `(3,)`.
- `u1('b')` equals `2`.

### [`test_init_nparray_one_var`](test_dcop_relations.py#L759)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])` and creates `u1` with `NAryMatrixRelation([x1], np.array([0, 2, 3]))`.

The test checks the following.

- The ordered scope of `u1` equals `[x1]`.
- The arity of `u1` equals `1`.
- The shape of `u1` equals `(3,)`.
- `u1('b')` equals `2`.

### [`test_init_matrix_three_var`](test_dcop_relations.py#L769)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['1', '2'])`, creates `x3` with `Variable('x3', ['y', 'z'])`, and creates `u1` with `NAryMatrixRelation([x1, x2, x3], np.array(matrix))`.

Checks that the value of `u1` for assignment `['a', '2', 'z']` equals `4`, the value of `u1` for assignment `['b', '1', 'y']` equals `5`, and the value of `u1` for assignment `['c', '1', 'z']` equals `10`.

### [`test_value_one_var`](test_dcop_relations.py#L790)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])` and creates `u1` with `NAryMatrixRelation([x1])`.

Checks that the value of `u1` for assignment `['a']` equals `0` and `u1('b')` equals `0`.

### [`test_init_matrix_2var`](test_dcop_relations.py#L797)

Captures `get_2var_rel()` in `(x1, x2, u1)`.

Checks that the ordered scope of `u1` equals `[x1, x2]`, the arity of `u1` equals `2`, and the shape of `u1` equals `(3, 2)`.

### [`test_init_from_generated_matrix`](test_dcop_relations.py#L804)

Creates `v2` with `Variable('v2', d)`, captures `assignment_matrix([v1, v2], 0)` in `matrix`, creates `r` with `NAryMatrixRelation([v1, v2], matrix, 'r')`, and captures `r(v1=1, v2=0)` in `obtained`.

Checks that `obtained` equals `0`.

### [`test_value_matrix_one_var`](test_dcop_relations.py#L814)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])` and creates `u1` with `NAryMatrixRelation([x1], np.array([1, 2, 3], np.int8))`.

Checks that the value of `u1` for assignment `['b']` equals `2`, the value of `u1` for assignment `['a']` equals `1`, and the value of `u1` for assignment `['c']` equals `3`.

### [`test_value_matrix_2var`](test_dcop_relations.py#L822)

Captures `get_2var_rel()` in `(x1, x2, u1)`.

Checks that the value of `u1` for assignment `['b', '2']` equals `4` and the value of `u1` for assignment `['c', '1']` equals `5`.

### [`test_get_value_as_array`](test_dcop_relations.py#L828)

Creates `x1` with `Variable('x1', [2, 4, 6])`, creates `x2` with `Variable('x2', [1, 3, 5])`, and creates `u1` with `NAryMatrixRelation([x1, x2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])`.

Checks that the value of `u1` for assignment `[4, 1]` equals `4` and the value of `u1` for assignment `[2, 5]` equals `3`.

### [`test_get_value_as_dict`](test_dcop_relations.py#L839)

Creates `x1` with `Variable('x1', [2, 4, 6])`, creates `x2` with `Variable('x2', [1, 3, 5])`, and creates `u1` with `NAryMatrixRelation([x1, x2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])`.

The test checks the following.

- The value of `u1` for assignment `{'x2': 1, 'x1': 4}` equals `4`.
- The value of `u1` for assignment `{'x1': 2, 'x2': 5}` equals `3`.
- `u1(x2=1, x1=4)` equals `4`.
- `u1(x1=2, x2=5)` equals `3`.

### [`test_get_value_does_not_slice`](test_dcop_relations.py#L854)

Creates `x1` with `Variable('x1', [2, 4, 6])`, creates `x2` with `Variable('x2', [1, 3, 5])`, and creates `u1` with `DirectLookupRelation([x1, x2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])`.

Checks that the value of `u1` for assignment `[4, 1]` equals `4` and the value of `u1` for assignment `{'x2': 5, 'x1': 2}` equals `3`.

### [`test_get_value_accepts_partial_assignment_for_single_remaining_value`](test_dcop_relations.py#L867)

Creates `x1` with `Variable('x1', [2, 4])`, creates `x2` with `Variable('x2', [1])`, and creates `u1` with `NAryMatrixRelation([x1, x2], [[1], [4]])`.

Checks that the value of `u1` for assignment `[4]` equals `4` and the value of `u1` for assignment `{'x1': 2}` equals `1`.

### [`test_set_value_as_array`](test_dcop_relations.py#L876)

- Creates `x1` with `Variable('x1', [2, 4, 6])`.
- Creates `x2` with `Variable('x2', [1, 3, 5])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])`.
- Sets value `0` in `u1` for assignment `[4, 1]` and stores the returned relation as `u2`.

Checks that the value of `u2` for assignment `[4, 1]` equals `0`.

Sets value `0` in `u1` for assignment `[2, 5]` and stores the returned relation as `u2`.
Checks that the value of `u2` for assignment `[2, 5]` equals `0`.

### [`test_set_value_as_dict`](test_dcop_relations.py#L891)

- Creates `x1` with `Variable('x1', [2, 4, 6])`.
- Creates `x2` with `Variable('x2', [1, 3, 5])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])`.
- Sets value `0` in `u1` for assignment `{'x2': 1, 'x1': 4}` and stores the returned relation as `u2`.

Checks that the value of `u2` for assignment `[4, 1]` equals `0` and the value of `u2` for assignment `{'x2': 1, 'x1': 4}` equals `0`.

Sets value `0` in `u1` for assignment `{'x1': 2, 'x2': 5}` and stores the returned relation as `u2`.
Checks that the value of `u2` for assignment `[2, 5]` equals `0`.

Sets value `3` in `u1` for assignment `{'x1': 2, 'x2': 5}` and stores the returned relation as `u2`.
Checks that the value of `u2` for assignment `[2, 5]` equals `3`.

### [`test_set_value_computes_indexes_directly`](test_dcop_relations.py#L908)

- Creates `x1` with `Variable('x1', [2, 4, 6])`.
- Creates `x2` with `Variable('x2', [1, 3, 5])`.
- Creates `u1` with `DirectSetRelation([x1, x2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])`.
- Sets value `0` in `u1` for assignment `[4, 1]` and stores the returned relation as `u2`.

Checks that the value of `u2` for assignment `[4, 1]` equals `0`.

Sets value `0` in `u1` for assignment `{'x2': 5, 'x1': 2}` and stores the returned relation as `u3`.
Checks that the value of `u3` for assignment `[2, 5]` equals `0`.

### [`test_set_float_value_on_zeroed_init`](test_dcop_relations.py#L926)

- Creates `x1` with `Variable('x1', ['R', 'G'])`.
- Creates `x2` with `Variable('x2', ['R', 'G'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2], name='u1')`.
- Sets value `5.2` in `u1` for assignment `{'x1': 'R', 'x2': 'G'}` and stores the returned relation as `u1`.

Checks that `u1(**{'x1': 'R', 'x2': 'G'})` equals `5.2`.

## `NAryMatrixRelationSliceTest`

### [`test_slice_1var`](test_dcop_relations.py#L937)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `u1` with `NAryMatrixRelation([x1], np.array([1, 2, 3], np.int8))`, and slices `u1` using `{x1.name: 'a'}` and saves the result as `s`.

Checks that the arity of `s` equals `0` and `s.get_value_for_assignment()` equals `1`.

### [`test_slice_2var`](test_dcop_relations.py#L947)

Captures `get_2var_rel()` in `(x1, x2, u1)` and slices `u1` using `{x1.name: 'a'}` and saves the result as `s`.

Checks that the arity of `s` equals `1`, the shape of `s` equals `(len(x2.domain),)`, and the value of `s` for assignment `['2']` equals `2`.

### [`test_slice_2var_ignore_extra`](test_dcop_relations.py#L955)

Captures `get_2var_rel()` in `(x1, x2, u1)`, creates `x4` with `Variable('x4', [1, 2])`, and slices `u1` using `{x1.name: 'a', x4.name: 1}` and saves the result as `s`.

Checks that the arity of `s` equals `1`, the shape of `s` equals `(len(x2.domain),)`, and the value of `s` for assignment `['2']` equals `2`.

### [`test_slice_2var_unknown_var_raises`](test_dcop_relations.py#L967)

Captures `get_2var_rel()` in `(x1, _, u1)` and creates `x4` with `Variable('x4', [1, 2])`.

Checks that `u1.slice({x1.name: 'a', x4.name: 1})` raises `AttributeError`.

### [`test_slice_2var_ignore_multiple_extra_vars`](test_dcop_relations.py#L974)

Captures `get_2var_rel()` in `(x1, x2, u1)`, creates `x4` with `Variable('x4', [1, 2])`, creates `x5` with `Variable('x5', [1, 2])`, and slices `u1` using `{x4.name: 1, x5.name: 2, x1.name: 'a'}` and saves the result as `s`.

Checks that the arity of `s` equals `1`, the ordered scope of `s` equals `[x2]`, and the value of `s` for assignment `['2']` equals `2`.

### [`test_slice_3var_middle_and_last_axes`](test_dcop_relations.py#L988)

- Creates `x1` with `Variable('x1', ['a', 'b'])`.
- Creates `x3` with `Variable('x3', ['y', 'z'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2, x3], np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]], np.int8))`.
- Slices `u1` using `{x2.name: '2'}` and saves the result as `middle_slice`.

Checks that the ordered scope of `middle_slice` equals `[x1, x3]`, the value of `middle_slice` for assignment `['a', 'z']` equals `4`, and the value of `middle_slice` for assignment `['b', 'y']` equals `7`.

Slices `u1` using `{x3.name: 'y'}` and saves the result as `last_slice`.
Checks that the ordered scope of `last_slice` equals `[x1, x2]`, the value of `last_slice` for assignment `['a', '2']` equals `3`, and the value of `last_slice` for assignment `['b', '1']` equals `5`.

## `NAryMatrixRelationFromFunctionTests`

### [`test_constant_relation`](test_dcop_relations.py#L1009)

Captures `relation_from_str('f', '4', [])` in `f` and captures `NAryMatrixRelation.from_func_relation(f)` in `rel`.

Checks that `rel` is an instance of `NAryMatrixRelation`, the ordered scope of `rel` equals an empty list, and `rel()` equals `f()`.

### [`test_3vars_relation`](test_dcop_relations.py#L1017)

Creates `x1` with `Variable('x1', [1, 2, 3, 4])`, creates `x2` with `Variable('x2', [1, 2, 3, 4])`, creates `x3` with `Variable('x3', [1, 2, 3, 4])`, and captures `NAryMatrixRelation.from_func_relation(f)` in `rel`.

The test checks the following.

- `rel` is an instance of `NAryMatrixRelation`.
- The length of `rel.dimensions` equals `3`.
- `set(rel.dimensions)` equals `{x1, x2, x3}`.
- For each `assignment` in `generate_assignment_as_dict([x1, x2, x3])`, `f_val` equals `r_val`.

### [`test_binary_rel`](test_dcop_relations.py#L1033)

Creates `x1` with `Variable('x1', [1, 2, 3, 4])`, creates `x2` with `Variable('x2', [1, 2, 3, 4])`, captures `relation_from_str('f', 'x1 - x2 ', [x1, x2])` in `f`, and captures `NAryMatrixRelation.from_func_relation(f)` in `rel`.

The test checks the following.

- `rel` is an instance of `NAryMatrixRelation`.
- The length of `rel.dimensions` equals `2`.
- `set(rel.dimensions)` equals `{x1, x2}`.
- For each `assignment` in `generate_assignment_as_dict([x1, x2])`, `f_val` equals `r_val`.

### [`test_binary_hard_rel`](test_dcop_relations.py#L1048)

Creates `x1` with `Variable('x1', [0, 1, 2])`, creates `x2` with `Variable('x2', [0, 1, 2])`, captures `relation_from_str('f', '10000 if x1 == x2 else 0', [x1, x2])` in `f`, and captures `NAryMatrixRelation.from_func_relation(f)` in `rel`.

The test checks the following.

- `rel` is an instance of `NAryMatrixRelation`.
- The length of `rel.dimensions` equals `2`.
- `set(rel.dimensions)` equals `{x1, x2}`.
- For each `assignment` in `generate_assignment_as_dict([x1, x2])`, `f_val` equals `r_val`.

## `NAryMatrixRelationOtherTests`

### [`test_eq`](test_dcop_relations.py#L1065)

- Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`.
- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2], [[2, 16], [4, 32], [8, 64]])`.
- Creates `u2` with `NAryMatrixRelation([x1, x2], [[2, 16], [4, 32], [8, 64]])`.

Checks that `u1` equals `u2`.

### [`test_simple_repr`](test_dcop_relations.py#L1073)

Captures `get_2var_rel()` in `(x1, x2, u1)` and converts `u1` to its simple representation in `r`.

The test checks the following.

- The `'__module__'` entry in `r` equals `'pydcop.dcop.relations'`.
- The `'__qualname__'` entry in `r` equals `'NAryMatrixRelation'`.
- `[v['name'] for v in r['variables']]` equals `['x1', 'x2']`.
- The `'matrix'` entry in `r` equals `[[1, 2], [3, 4], [5, 6]]`.

### [`test_simple_repr_clears_temporary_matrix_on_error`](test_dcop_relations.py#L1082)

Captures `get_2var_rel()` in `(_, _, u1)`.

Checks that `u1._simple_repr()` raises `RuntimeError` and `u1._matrix` is `None`.

### [`test_from_repr`](test_dcop_relations.py#L1091)

Captures `get_2var_rel()` in `(x1, x2, u1)`, converts `u1` to its simple representation in `r`, and reconstructs `u` from `r`.

Checks that `u1` equals `u`, the ordered scope of `u` equals `[x1, x2]`, and the value of `u` for assignment `['b', '2']` equals `4`.

### [`test_hash`](test_dcop_relations.py#L1100)

Captures `get_2var_rel()` in `(x1, x2, u1)` and captures `hash(u1)` in `h`.
Checks that `h` is a non-`None` value.

Creates `u2` with `NAryMatrixRelation([x1, x2], [[1, 2], [3, 4], [5, 6]])`.
Checks that `h` equals `hash(u2)`.

Creates `u3` with `NAryMatrixRelation([x1, x2], [[1, 5], [3, 4], [5, 6]])`.
Checks that `h` differs from `hash(u3)`.

## `NeutralRelationTest`

### [`test_two_vars`](test_dcop_relations.py#L1116)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `v2` with `Variable('v2', [1, 2, 3])`, and creates `r1` with `NeutralRelation([v1, v2])`.

Checks that `r1(v1=2, v2=10)` equals `0` and `r1(v1=9, v2=42)` equals `0`.

### [`test_slice`](test_dcop_relations.py#L1125)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `v2` with `Variable('v2', [1, 2, 3])`, creates `r1` with `NeutralRelation([v1, v2])`, and slices `r1` using `{'v1': 3}` and saves the result as `rs1`.

Checks that `rs1(v2=10)` equals `0`, `rs1(v2=42)` equals `0`, and the ordered scope of `rs1` equals `[v2]`.

### [`test_simple_repr`](test_dcop_relations.py#L1136)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `v2` with `Variable('v2', [1, 2, 3])`, creates `r1` with `NeutralRelation([v1, v2])`, and converts `r1` to its simple representation in `r`.

Checks that the length of `r['variables']` equals `2`.

### [`test_from_repr`](test_dcop_relations.py#L1145)

Creates `v2` with `Variable('v2', [1, 2, 3])`, creates `r1` with `NeutralRelation([v1, v2])`, converts `r1` to its simple representation in `r`, and reconstructs `r2` from `r`.

Checks that `r1` equals `r2`.

### [`test_hash`](test_dcop_relations.py#L1155)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `v2` with `Variable('v2', [1, 2, 3])`, creates `r1` with `NeutralRelation([v1, v2])`, and captures `hash(r1)` in `h`.
Checks that `h` is a non-`None` value.

Creates `r2` with `NeutralRelation([v1])`.
Checks that `h` differs from `hash(r2)`.

## `ConditionalRelationsTest`

### [`test_dimensions_distinct`](test_dcop_relations.py#L1168)

Creates `v1` with `Variable('v1', [True, False])`, creates `v2` with `Variable('v2', ['R', 'G', 'B'])`, and creates `cond_rel` with `ConditionalRelation(condition, rel1)`.
Checks that the length of `cond_rel.dimensions` equals `2`, `cond_rel.dimensions` contains `v1`, and `cond_rel.dimensions` contains `v2`.

Creates `v3` with `Variable('v3', ['R', 'G', 'B'])` and creates `cond_rel2` with `ConditionalRelation(condition, rel2)`.
The test checks the following.

- The length of `cond_rel2.dimensions` equals `3`.
- `cond_rel2.dimensions` contains `v1`.
- `cond_rel2.dimensions` contains `v2`.
- `cond_rel2.dimensions` contains `v3`.

### [`test_dimensions_common`](test_dcop_relations.py#L1209)

Creates `v1` with `Variable('v1', [True, False])`, creates `v2` with `Variable('v2', ['R', 'G', 'B'])`, and creates `cond_rel` with `ConditionalRelation(condition, rel1)`.
Checks that the length of `cond_rel.dimensions` equals `2`, `cond_rel.dimensions` contains `v1`, and `cond_rel.dimensions` contains `v2`.

Creates `cond_rel2` with `ConditionalRelation(condition, rel2)`.
Checks that the length of `cond_rel2.dimensions` equals `2`, `cond_rel2.dimensions` contains `v1`, and `cond_rel2.dimensions` contains `v2`.

### [`test_dimensions_returns_copy`](test_dcop_relations.py#L1245)

Creates `v1` with `Variable('v1', [True, False])`, creates `v2` with `Variable('v2', ['R', 'G', 'B'])`, creates `cond_rel` with `ConditionalRelation(condition, rel1)`, and calls `dimensions.pop()`.

Checks that the ordered scope of `cond_rel` equals `[v1, v2]`.

### [`test_get_val`](test_dcop_relations.py#L1264)

Creates `v1` with `Variable('v1', [True, False])`, creates `v2` with `Variable('v2', [1, 2, 3])`, creates `v3` with `Variable('v3', [1, 2, 3])`, and creates `cond_rel` with `ConditionalRelation(condition, rel1)`.

The test checks the following.

- The value of `cond_rel` for assignment `[True, 2, 3]` equals `5`.
- The value of `cond_rel` for assignment `[True, 2, 1]` equals `3`.
- The value of `cond_rel` for assignment `[False, 2, 1]` equals `0`.
- The value of `cond_rel` for assignment `{'v1': True, 'v2': 2, 'v3': 3}` equals `5`.
- The value of `cond_rel` for assignment `{'v1': True, 'v2': 2, 'v3': 1}` equals `3`.
- The value of `cond_rel` for assignment `{'v1': False, 'v2': 2, 'v3': 3}` equals `0`.
- `cond_rel(v1=True, v2=2, v3=3)` equals `5`.
- `cond_rel(v1=True, v2=2, v3=1)` equals `3`.
- `cond_rel(v1=False, v2=2, v3=3)` equals `0`.

### [`test_slice_neutral`](test_dcop_relations.py#L1300)

- Creates `v2` with `Variable('v2', [1, 2, 3])`.
- Creates `v3` with `Variable('v3', [1, 2, 3])`.
- Creates `cond_rel` with `ConditionalRelation(condition, rel1, return_neutral=True)`.
- Slices `cond_rel` using `{v1.name: True}` and saves the result as `cond_sliced`.

Checks that the ordered scope of `cond_sliced` equals `[v2, v3]`, `cond_sliced(v2=3, v3=1)` equals `4`, and `cond_sliced(v2=1, v3=1)` equals `2`.

Slices `cond_rel` using `{v1.name: False}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals `[v2, v3]`, `cond_sliced(v2=3, v3=1)` equals `0`, and `cond_sliced(v2=1, v3=1)` equals `0`.

Slices `cond_rel` using `{v1.name: True, v2.name: 1}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals `[v3]`, `cond_sliced(v3=3)` equals `4`, and `cond_sliced(v3=2)` equals `3`.

Slices `cond_rel` using `{'v1': False, 'v2': 2}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals `[v3]`, `cond_sliced(v3=3)` equals `0`, and `cond_sliced(v3=2)` equals `0`.

Slices `cond_rel` using `{'v2': 2}` and saves the result as `cond_sliced`.
The test checks the following.

- The ordered scope of `cond_sliced` equals `[v1, v3]`.
- `cond_sliced(v1=True, v3=3)` equals `5`.
- `cond_sliced(v1=True, v3=1)` equals `3`.
- `cond_sliced(v1=False, v3=3)` equals `0`.
- `cond_sliced(v1=False, v3=1)` equals `0`.

Slices `cond_rel` using `{'v2': 2, 'v3': 1}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals `[v1]`, `cond_sliced(v1=True)` equals `3`, and `cond_sliced(v1=False)` equals `0`.

### [`test_slice_no_neutral`](test_dcop_relations.py#L1353)

- Creates `v2` with `Variable('v2', [1, 2, 3])`.
- Creates `v3` with `Variable('v3', [1, 2, 3])`.
- Creates `cond_rel` with `ConditionalRelation(condition, rel1, return_neutral=False)`.
- Slices `cond_rel` using `{'v1': True}` and saves the result as `cond_sliced`.

Checks that the ordered scope of `cond_sliced` equals `[v2, v3]`, `cond_sliced(v2=3, v3=1)` equals `4`, and `cond_sliced(v2=1, v3=1)` equals `2`.

Slices `cond_rel` using `{'v1': False}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals an empty list and `cond_sliced()` equals `0`.

Slices `cond_rel` using `{'v1': True, 'v2': 1}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals `[v3]`, `cond_sliced(v3=3)` equals `4`, and `cond_sliced(v3=2)` equals `3`.

Slices `cond_rel` using `{'v1': False, 'v2': 2}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals an empty list and `cond_sliced()` equals `0`.

Slices `cond_rel` using `{'v2': 2}` and saves the result as `cond_sliced`.
The test checks the following.

- The ordered scope of `cond_sliced` equals `[v1, v3]`.
- `cond_sliced(v1=True, v3=3)` equals `5`.
- `cond_sliced(v1=True, v3=1)` equals `3`.
- `cond_sliced(v1=False, v3=3)` equals `0`.
- `cond_sliced(v1=False, v3=1)` equals `0`.

Slices `cond_rel` using `{'v2': 2, 'v3': 1}` and saves the result as `cond_sliced`.
Checks that the ordered scope of `cond_sliced` equals `[v1]`, `cond_sliced(v1=True)` equals `3`, and `cond_sliced(v1=False)` equals `0`.

### [`test_simple_repr`](test_dcop_relations.py#L1404)

- Creates `v1` with `Variable('v1', [True, False])`.
- Creates `v2` with `Variable('v2', ['R', 'G', 'B'])`.
- Creates `cond_rel` with `ConditionalRelation(relation_from_str('cond', 'not v1', [v1]), relation_from_str('csq', 'v2 * 2', [v2]))`.
- Converts `cond_rel` to its simple representation in `r`.

Checks that the `'condition'` entry in `r` equals `simple_repr(relation_from_str('cond', 'not v1', [v1]))` and the `'relation_if_true'` entry in `r` equals `simple_repr(relation_from_str('csq', 'v2 * 2', [v2]))`.

### [`test_from_repr`](test_dcop_relations.py#L1422)

- Creates `v2` with `Variable('v2', ['R', 'G', 'B'])`.
- Creates `cond_rel` with `ConditionalRelation(relation_from_str('cond', 'not v1', [v1]), relation_from_str('csq', 'v2 * 2', [v2]))`.
- Converts `cond_rel` to its simple representation in `r`.
- Reconstructs `cond_rel2` from `r`.

Checks that `cond_rel` equals `cond_rel2`.

### [`test_hash`](test_dcop_relations.py#L1436)

Creates `v1` with `Variable('v1', [True, False])`, creates `v2` with `Variable('v2', ['R', 'G', 'B'])`, creates `cond_rel` with `ConditionalRelation(condition, rel1)`, and captures `hash(cond_rel)` in `h`.
Checks that `h` is a non-`None` value.

Creates `cond_rel2` with `ConditionalRelation(condition, rel1)`.
Checks that `h` equals `hash(cond_rel2)`.

Creates `cond_rel3` with `ConditionalRelation(condition, rel1)`.
Checks that `h` differs from `hash(cond_rel3)`.

## `CountMatchTests`

### [`test_count`](test_dcop_relations.py#L1470)

Captures `list(range(10))` in `d`, creates `x2` with `Variable('x2', d)`, creates `relation` with `NAryFunctionRelation(lambda x, y, z: 0, [x0, x1, x2], name='3aryRel')`, and captures `count_var_match([], relation)` in `count`.
Checks that `count` equals `0`.

Captures `count_var_match([x0.name], relation)` in `count`.
Checks that `count` equals `1`.

Captures `count_var_match([x0.name, x1.name], relation)` in `count`.
Checks that `count` equals `2`.

Captures `count_var_match([x0.name, x1.name, x2.name], relation)` in `count`.
Checks that `count` equals `3`.

## `AssignmentCompatibilityTest`

### [`test_disjunct_assignments`](test_dcop_relations.py#L1492)

Sets `a1` to `{'x1': 0, 'x3': 1}` and sets `a2` to `{'x2': 0, 'x4': 1}`.

Checks that `is_compatible(a1, a2)` evaluates to true.

### [`test_same_assignments`](test_dcop_relations.py#L1498)

Sets `a1` to `{'x1': 0, 'x3': 1}` and sets `a2` to `{'x1': 0, 'x3': 1}`.

Checks that `is_compatible(a1, a2)` evaluates to true.

### [`test_contradicting_assignments`](test_dcop_relations.py#L1504)

Sets `a1` to `{'x1': 0, 'x3': 1}` and sets `a2` to `{'x1': 1, 'x2': 1}`.

Checks that `is_compatible(a1, a2)` evaluates to false.

## `RelationFromExpression`

### [`test_relation_from_str_one_var`](test_dcop_relations.py#L1512)

Creates `d` with `pydcop.dcop.objects.VariableDomain('d', 'd', [0, 1, 2])`, creates `s1` with `ExternalVariable('s1', d, 0)`, and captures `relation_from_str('test_rel', 'not not s1', [s1])` in `r`.

Checks that `r(s1=1)` evaluates to true, `r(s1=0)` evaluates to false, and `r.expression` equals `'not not s1'`.

### [`test_relation_from_str_2_var`](test_dcop_relations.py#L1521)

- Creates `d` with `pydcop.dcop.objects.VariableDomain('d', 'd', [0, 1, 2])`.
- Creates `s1` with `ExternalVariable('s1', d, 0)`.
- Creates `s2` with `ExternalVariable('s2', d, 0)`.
- Captures `relation_from_str('test_rel', 's1 * s2', [s1, s2])` in `r`.

The test checks the following.

- `r(s1=1, s2=3)` equals `3`.
- `r(s2=3, s1=4)` equals `12`.
- `r.dimensions` contains `s1`.
- `r.dimensions` contains `s2`.
- The length of `r.dimensions` equals `2`.
- `r.expression` equals `'s1 * s2'`.

### [`test_relation_from_str_2_boolean_var`](test_dcop_relations.py#L1535)

- Creates `d` with `pydcop.dcop.objects.VariableDomain('d', 'd', [0, 1])`.
- Creates `s1` with `ExternalVariable('s1', d, 0)`.
- Creates `s2` with `ExternalVariable('s2', d, 0)`.
- Captures `relation_from_str('test_rel', 'not s1 and s2', [s1, s2])` in `r`.

The test checks the following.

- `r(s1=1, s2=0)` is exactly `False`.
- `r(s1=0, s2=1)` is exactly `True`.
- `r.dimensions` contains `s1`.
- `r.dimensions` contains `s2`.
- The length of `r.dimensions` equals `2`.

### [`test_relation_from_str_multiline`](test_dcop_relations.py#L1547)

Creates `s1` with `ExternalVariable('s1', d, 0)`, creates `s2` with `ExternalVariable('s2', d, 0)`, sets `expr` to `'\nb = s1 / 2\nreturn b * s2        \n        '`, and captures `relation_from_str('test_rel', expr, [s1, s2])` in `r`.

The test checks the following.

- `r(s1=1, s2=3)` equals `1.5`.
- `r(s2=3, s1=4)` equals `6`.
- `r.dimensions` contains `s1`.
- `r.dimensions` contains `s2`.
- The length of `r.dimensions` equals `2`.
- `r.expression` equals `expr`.

## `FindDependentRelations`

### [`test_no_relation`](test_dcop_relations.py#L1567)

Creates `d` with `VariableDomain('d', 'd', [1, 2, 3])`, creates `v1` with `Variable('v1', d)`, and captures `find_dependent_relations(v1, [])` in `dependencies`.

Checks that the length of `dependencies` equals `0`.

### [`test_single_relation`](test_dcop_relations.py#L1574)

Creates `d` with `VariableDomain('d', 'd', [1, 2, 3])`, creates `v1` with `Variable('v1', d)`, and captures `find_dependent_relations(v1, [r1])` in `dependencies`.

Checks that the length of `dependencies` equals `1` and `dependencies[0]` equals `r1`.

### [`test_independent_relation`](test_dcop_relations.py#L1586)

Creates `d` with `VariableDomain('d', 'd', [1, 2, 3])`, creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, and captures `find_dependent_relations(v2, [r1])` in `dependencies`.

Checks that the length of `dependencies` equals `0`.

### [`test_several_relations`](test_dcop_relations.py#L1598)

Creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, creates `v3` with `Variable('v3', d)`, and captures `find_dependent_relations(v1, [r1, r2, r3])` in `dependencies_v1`.
Checks that the length of `dependencies_v1` equals `3`.

Captures `find_dependent_relations(v2, [r1, r2, r3])` in `dependencies_v2`.
Checks that the length of `dependencies_v2` equals `2`.

Captures `find_dependent_relations(v3, [r1, r2, r3])` in `dependencies_v3`.
Checks that the length of `dependencies_v3` equals `2`.

### [`test_conditional_relation`](test_dcop_relations.py#L1625)

- Creates `condition` with `NAryFunctionRelation(lambda x: x, [e1], name='r1_cond')`.
- Creates `rel_if_true` with `NAryFunctionRelation(lambda x, y: x + y, [v1, v2], name='r1')`.
- Creates `r1` with `ConditionalRelation(condition, rel_if_true)`.
- Captures `find_dependent_relations(v1, [r1])` in `dependencies`.

Checks that the length of `dependencies` equals `1`.

### [`test_conditional_relation_with_initial_values`](test_dcop_relations.py#L1641)

- Creates `condition` with `NAryFunctionRelation(lambda x: x, [e1], name='r1_cond')`.
- Creates `rel_if_true` with `NAryFunctionRelation(lambda x, y: x + y, [v1, v2], name='r1')`.
- Creates `r1` with `ConditionalRelation(condition, rel_if_true)`.
- Captures `find_dependent_relations(v1, [r1], {'e1': 0})` in `dependencies`.

Checks that the length of `dependencies` equals `0`.

Captures `find_dependent_relations(v1, [r1], {'e1': 1})` in `dependencies`.
Checks that the length of `dependencies` equals `1`.

## `AddVarToRelation`

### [`test_add_var_to_zeroary_relation_should_have_arity_one`](test_dcop_relations.py#L1662)

- Creates `d` with `pydcop.dcop.objects.VariableDomain('d', 'd', [0, 1, 2])`.
- Creates `x2` with `Variable('x2', d)`.
- Creates `zero_rel` with `ZeroAryRelation('zeroary', 5)`.
- Captures `add_var_to_rel('new_rel', zero_rel, x2, f)` in `new_rel`.

Checks that the length of `new_rel.dimensions` equals `1` and `new_rel.dimensions` contains `x2`.

### [`test_add_var_to_zeroary_relation_should_keep_same_value`](test_dcop_relations.py#L1675)

- Creates `d` with `pydcop.dcop.objects.VariableDomain('d', 'd', [0, 1, 2])`.
- Creates `x2` with `Variable('x2', d)`.
- Creates `zero_rel` with `ZeroAryRelation('zeroary', 5)`.
- Captures `add_var_to_rel('new_rel', zero_rel, x2, f)` in `new_rel`.

Checks that `new_rel(x2=2)` equals `7` and `new_rel(2)` equals `7`.

### [`test_add_var_to_unary_relation_should_have_arity_two`](test_dcop_relations.py#L1689)

Creates `x1` with `Variable('x1', d)`, creates `x2` with `Variable('x2', d)`, creates `unary_rel` with `UnaryFunctionRelation('unary_rel', x1, lambda x: 2 * x)`, and captures `add_var_to_rel('new_rel', unary_rel, x2, f)` in `new_rel`.

The test checks the following.

- The length of `new_rel.dimensions` equals `2`.
- `new_rel.dimensions` contains `x2`.
- `new_rel.dimensions` contains `x1`.
- `new_rel(x1=2, x2=3)` equals `7`.
- `new_rel(2, 3)` equals `7`.

### [`test_add_var_to_n_nary_relation`](test_dcop_relations.py#L1708)

Creates `x2` with `Variable('x2', d)`, creates `x3` with `Variable('x3', d)`, creates `x4` with `Variable('x4', d)`, and captures `add_var_to_rel('new_rel', n_ary_rel, x4, f)` in `new_rel`.

The test checks the following.

- The length of `new_rel.dimensions` equals `4`.
- `new_rel.dimensions` contains `x1`.
- `new_rel.dimensions` contains `x2`.
- `new_rel.dimensions` contains `x3`.
- `new_rel.dimensions` contains `x4`.
- `new_rel(x1=1, x2=2, x3=3, x4=4)` equals `9.23`.

## Standalone tests

### [`test_random_ass_matrix_one_var`](test_dcop_relations.py#L1734)

Creates `d` with `Domain('d', 'd', range(3))`, creates `v1` with `Variable('v1', d)`, and captures `random_assignment_matrix([v1], list(range(5)))` in `m`.

Checks that the length of `m` equals `len(v1.domain)` and for each `v` in `m`, `range(5)` contains `v`.

### [`test_random_ass_matrix_two_var`](test_dcop_relations.py#L1744)

Creates `d` with `Domain('d', 'd', range(4))`, creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, and captures `random_assignment_matrix([v1, v2], list(range(5)))` in `m`.

Checks that the length of `m` equals `len(v1.domain)`, `all((len(row) == len(v2.domain) for row in m))` evaluates to true, and `range(5)` contains `m[1][3]`.

### [`test_assignment_cost_empty`](test_dcop_relations.py#L1755)

Checks that `assignment_cost({}, [])` equals `0`.

### [`test_assignment_cost_one_constraint`](test_dcop_relations.py#L1759)

Creates `domain` with `VariableDomain('d', 'test', list(range(10)))`, creates `v1` with `Variable('v1', domain)`, and captures `constraint_from_str('c1', 'v1', [v1])` in `c1`.

Checks that `assignment_cost({'v1': 3}, [c1])` equals `3`.

### [`test_assignment_cost_one_constraint_two_vars`](test_dcop_relations.py#L1767)

Creates `domain` with `VariableDomain('d', 'test', list(range(10)))`, creates `v1` with `Variable('v1', domain)`, creates `v2` with `Variable('v2', domain)`, and captures `constraint_from_str('c1', 'v1+v2', [v1, v2])` in `c1`.

Checks that `assignment_cost({'v1': 3, 'v2': 4}, [c1])` equals `7`.

### [`test_assignment_cost_two_constraints_two_vars`](test_dcop_relations.py#L1776)

Creates `v1` with `Variable('v1', domain)`, creates `v2` with `Variable('v2', domain)`, captures `constraint_from_str('c1', 'v1+v2', [v1, v2])` in `c1`, and captures `constraint_from_str('c2', 'v1*v2', [v1, v2])` in `c2`.

Checks that `assignment_cost({'v1': 2, 'v2': 5}, [c1, c2])` equals `17`.

### [`test_assignment_cost_two_constraints_two_vars_one_extra`](test_dcop_relations.py#L1786)

Creates `v1` with `Variable('v1', domain)`, creates `v2` with `Variable('v2', domain)`, captures `constraint_from_str('c1', 'v1+v2', [v1, v2])` in `c1`, and captures `constraint_from_str('c2', 'v1*v2', [v1, v2])` in `c2`.

Checks that `assignment_cost({'v1': 2}, [c1, c2], v2=5)` equals `17`.

### [`test_assignment_cost_two_constraints_two_costed_vars`](test_dcop_relations.py#L1796)

- Creates `v1` with `VariableWithCostFunc('v1', domain, cost_func=lambda x: 0.1 * x)`.
- Creates `v2` with `VariableWithCostFunc('v2', domain, cost_func=lambda x: 0.2 * x)`.
- Captures `constraint_from_str('c1', 'v1+v2', [v1, v2])` in `c1`.
- Captures `constraint_from_str('c2', 'v1*v2', [v1, v2])` in `c2`.

Checks that `assignment_cost({'v1': 2, 'v2': 5}, [c1, c2])` equals `17` and `assignment_cost({'v1': 2, 'v2': 5}, [c1, c2], consider_variable_cost=True)` equals `18.2`.

### [`test_assignment_cost_missing_vars`](test_dcop_relations.py#L1811)

Creates `v1` with `Variable('v1', domain)`, creates `v2` with `Variable('v2', domain)`, captures `constraint_from_str('c1', 'v1+v2', [v1, v2])` in `c1`, and captures `constraint_from_str('c2', 'v1*v2', [v1, v2])` in `c2`.

Checks that `assignment_cost({'v1': 2}, [c1, c2])` raises `KeyError`.

### [`test_assignment_cost_extra_vars`](test_dcop_relations.py#L1822)

Creates `v1` with `Variable('v1', domain)`, creates `v2` with `Variable('v2', domain)`, captures `constraint_from_str('c1', 'v1+v2', [v1, v2])` in `c1`, and captures `constraint_from_str('c2', 'v1*v2', [v1, v2])` in `c2`.

Checks that `assignment_cost({'v1': 2, 'v2': 5, 'v3': 4}, [c1, c2])` equals `17`.

### [`test_bench_compute_cost`](test_dcop_relations.py#L1833)

- Captures `constraint_from_str('c2', 'x1 - x2 -4', all_vars)` in `c2`.
- Captures `constraint_from_str('c3', 'x4 + x2  -5', all_vars)` in `c3`.
- Captures `constraint_from_str('c4', 'x3 - x2 -7', all_vars)` in `c4`.
- Captures `request.getfixturevalue('benchmark')` in `benchmark`.

Checks that `cost` equals `-18`.
Marked `perf`. Use `-m perf` to select it.

### [`test_assignment_cost_same_as_bench`](test_dcop_relations.py#L1862)

- Captures `constraint_from_str('c2', 'x1 - x2 -4', all_vars)` in `c2`.
- Captures `constraint_from_str('c3', 'x4 + x2  -5', all_vars)` in `c3`.
- Captures `constraint_from_str('c4', 'x3 - x2 -7', all_vars)` in `c4`.
- Captures `assignment_cost({'x1': 3, 'x2': 4, 'x3': 1, 'x4': 2}, [c1, c2, c3, c4])` in `cost`.

Checks that `cost` equals `-18`.

### [`test_relation_from_str_with_map`](test_dcop_relations.py#L1879)

- Creates `x1` with `Variable('x1', list(range(5)))`.
- Creates `x2` with `Variable('x2', list(range(5)))`.
- Captures `constraint_from_str('c1', "{('R', 'B'): 0,  ('R', 'R'): 5,  ('B', 'B'): 3,  ('B', 'R'): 1 }[(x1, x2)]", all_vars)` in `c1`.
- Captures `assignment_cost({'x1': 'R', 'x2': 'B'}, [c1])` in `cost`.

Checks that `cost` equals `0` and `c1(x1='B', x2='B')` equals `3`.

### [`test_filter_assignment_dict_preserves_assignment_order`](test_dcop_relations.py#L1899)

Creates `x1` with `Variable('x1', list(range(5)))`, creates `x3` with `Variable('x3', list(range(5)))`, and captures `pydcop.dcop.relations.filter_assignment_dict({'x3': 3, 'x1': 1, 'x2': 2}, [x1, x3])` in `filtered`.

Checks that `filtered` equals `{'x3': 3, 'x1': 1}` and `list(filtered)` equals `['x3', 'x1']`.

### [`test_find_optimum_does_not_filter_generated_assignments`](test_dcop_relations.py#L1912)

Creates `x1` with `Variable('x1', [0, 1, 2])`, creates `x2` with `Variable('x2', [0, 1, 2])`, captures `constraint_from_str('c1', 'x1 + x2', [x1, x2])` in `c1`, and replaces `pydcop.dcop.relations.filter_assignment_dict` with `fail`.

Checks that `find_optimum(c1, 'max')` equals `4`.

## `JoinRelationsTestCase`

This class does not match pytest’s default class naming convention and its methods are outside collection.

### [`test_arity_bothsamevar`](test_dcop_relations.py#L1926)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `u1` with `NAryMatrixRelation([x1])`, creates `u2` with `NAryMatrixRelation([x1])`, and captures `pydcop.dcop.relations.join(u1, u2)` in `u_j`.

Checks that the arity of `u_j` equals `1`.
Pytest does not collect this definition.

### [`test_arity_2diffvar`](test_dcop_relations.py#L1935)

Creates `u1` with `NAryMatrixRelation([x1])`, creates `x2` with `Variable('x2', ['1', '2'])`, creates `u2` with `NAryMatrixRelation([x2])`, and captures `pydcop.dcop.relations.join(u1, u2)` in `u_j`.

Checks that the arity of `u_j` equals `2`.
Pytest does not collect this definition.

### [`test_arity_3diffvar`](test_dcop_relations.py#L1946)

Creates `u1` with `NAryMatrixRelation([x1, x2])`, creates `x3` with `Variable('x3', ['z', 'y'])`, creates `u2` with `NAryMatrixRelation([x2, x3])`, and captures `pydcop.dcop.relations.join(u1, u2)` in `u_j`.

Checks that the arity of `u_j` equals `3`.
Pytest does not collect this definition.

### [`test_join_bothsamevar`](test_dcop_relations.py#L1958)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `u1` with `NAryMatrixRelation([x1], np.array([1, 2, 3], np.int8))`, and creates `u2` with `NAryMatrixRelation([x1], np.array([1, 2, 3], np.int8))`.
Checks that the value of `u1` for assignment `['b']` equals `2`.

Captures `pydcop.dcop.relations.join(u1, u2)` in `u_j`.
The test checks the following.

- The arity of `u_j` equals `1`.
- The value of `u_j` for assignment `['a']` equals `2`.
- The value of `u_j` for assignment `['b']` equals `4`.
- The value of `u_j` for assignment `['c']` equals `6`.

Pytest does not collect this definition.

### [`test_join_2diffvar`](test_dcop_relations.py#L1975)

- Creates `u1` with `NAryMatrixRelation([x1], np.array([2, 4, 8], np.int8))`.
- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `u2` with `NAryMatrixRelation([x2], np.array([1, 3], np.int8))`.
- Captures `pydcop.dcop.relations.join(u1, u2)` in `u_j`.

The test checks the following.

- The arity of `u_j` equals `2`.
- The value of `u_j` for assignment `['a', '1']` equals `3`.
- The value of `u_j` for assignment `['c', '2']` equals `11`.
- The value of `u_j` for assignment `['b', '1']` equals `5`.

Pytest does not collect this definition.

### [`test_join_3diffvar`](test_dcop_relations.py#L1990)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['1', '2'])`, creates `x3` with `Variable('x3', ['z', 'y'])`, and captures `pydcop.dcop.relations.join(u1, u2)` in `u_j`.

The test checks the following.

- The arity of `u_j` equals `3`.
- The ordered scope of `u_j` equals `[x1, x2, x3]`.
- The value of `u_j` for assignment `['a', '1', 'z']` equals `3`.
- The value of `u_j` for assignment `['b', '2', 'y']` equals `39`.

Pytest does not collect this definition.

### [`test_join_with_no_var_rel`](test_dcop_relations.py#L2008)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['1', '2'])`, creates `u2` with `NAryMatrixRelation([])`, and captures `pydcop.dcop.relations.join(u1, u2)` in `u_j`.

The test checks the following.

- The arity of `u_j` equals `2`.
- The ordered scope of `u_j` equals `[x1, x2]`.
- The value of `u_j` for assignment `['a', '1']` equals `2`.
- The value of `u_j` for assignment `['b', '2']` equals `32`.
- `u_j(x1='a', x2='1')` equals `2`.
- `u_j(x1='b', x2='2')` equals `32`.

Pytest does not collect this definition.

### [`test_join_different_order`](test_dcop_relations.py#L2028)

Creates `x1` with `Variable('x1', [0, 1, 2])`, creates `x2` with `Variable('x2', [0, 1, 2])`, and captures `pydcop.dcop.relations.join(u1, u2)` in `j`.

The test checks the following.

- `j(1, 1)` equals `2`.
- `j(1, 2)` equals `4`.
- `j(x1=1, x2=1)` equals `2`.
- `j(x1=1, x2=2)` equals `4`.

Pytest does not collect this definition.

## Standalone tests

### [`test_join_fast_matrix_relations_directly`](test_dcop_relations.py#L2051)

- Creates `x1` with `Variable('x1', [0, 1])`.
- Creates `x2` with `Variable('x2', [0, 1])`.
- Creates `u2` with `NAryMatrixRelation([x2, x1], np.array([[10, 20], [30, 40]], np.int8))`.
- Captures `pydcop.dcop.relations.join_fast(u1, u2)` in `joined`.

The test checks the following.

- The ordered scope of `joined` equals `[x1, x2]`.
- `joined(x1=0, x2=0)` equals `11`.
- `joined(x1=1, x2=0)` equals `23`.
- `joined(x1=0, x2=1)` equals `32`.
- `joined(x1=1, x2=1)` equals `44`.

### [`test_join_slow_function_relations_directly`](test_dcop_relations.py#L2066)

Creates `x1` with `Variable('x1', [0, 1, 2])`, creates `x2` with `Variable('x2', [0, 1, 2])`, and captures `pydcop.dcop.relations.join_slow(u1, u2)` in `joined`.

The test checks the following.

- The ordered scope of `joined` equals `[x1, x2]`.
- `joined(1, 1)` equals `2`.
- `joined(1, 2)` equals `4`.
- `joined(x1=1, x2=1)` equals `2`.
- `joined(x1=1, x2=2)` equals `4`.

### [`test_join_slow_matrix_and_function_relations_directly`](test_dcop_relations.py#L2087)

Creates `x1` with `Variable('x1', [0, 1])`, creates `x2` with `Variable('x2', [0, 1])`, creates `u1` with `NAryMatrixRelation([x1], np.array([1, 2], np.int8))`, and captures `pydcop.dcop.relations.join_slow(u1, u2)` in `joined`.

The test checks the following.

- The ordered scope of `joined` equals `[x1, x2]`.
- `joined(x1=0, x2=0)` equals `1`.
- `joined(x1=0, x2=1)` equals `2`.
- `joined(x1=1, x2=0)` equals `12`.
- `joined(x1=1, x2=1)` equals `13`.

### [`test_join_slow_does_not_use_assignment_generation_or_filtering`](test_dcop_relations.py#L2105)

- Creates `x2` with `Variable('x2', [0, 1])`.
- Replaces `pydcop.dcop.relations.generate_assignment_as_dict` with `fail`.
- Replaces `pydcop.dcop.relations.filter_assignment_dict` with `fail`.
- Captures `pydcop.dcop.relations.join_slow(u1, u2)` in `joined`.

The test checks the following.

- The ordered scope of `joined` equals `[x1, x2]`.
- `joined(x1=0, x2=0)` equals `1`.
- `joined(x1=0, x2=1)` equals `2`.
- `joined(x1=1, x2=0)` equals `12`.
- `joined(x1=1, x2=1)` equals `13`.

### [`test_join_matrix_relation_with_zero_arity_relation`](test_dcop_relations.py#L2132)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['1', '2'])`, creates `u2` with `NAryMatrixRelation([])`, and captures `pydcop.dcop.relations.join(u1, u2)` in `joined`.

The test checks the following.

- The arity of `joined` equals `2`.
- The ordered scope of `joined` equals `[x1, x2]`.
- The value of `joined` for assignment `['a', '1']` equals `2`.
- The value of `joined` for assignment `['b', '2']` equals `32`.

### [`test_join_matrix_relations_different_order`](test_dcop_relations.py#L2148)

Creates `x1` with `Variable('x1', [0, 1])`, creates `x2` with `Variable('x2', [0, 1])`, creates `u2` with `NAryMatrixRelation([x2, x1], np.array([[10, 20], [30, 40]], np.int8))`, and captures `pydcop.dcop.relations.join(u1, u2)` in `joined`.

The test checks the following.

- The ordered scope of `joined` equals `[x1, x2]`.
- `joined(x1=0, x2=0)` equals `11`.
- `joined(x1=1, x2=0)` equals `23`.
- `joined(x1=0, x2=1)` equals `32`.
- `joined(x1=1, x2=1)` equals `44`.

### [`test_benchmark_join_fast_against_join_slow`](test_dcop_relations.py#L2164)

- Captures `np.arange(len(domain) ** 3, dtype=np.float64).reshape((len(domain),) * 3)` in `u1_matrix`.
- Captures `np.arange(len(domain) ** 3, dtype=np.float64).reshape((len(domain),) * 3)` in `u2_matrix`.
- Captures `pydcop.dcop.relations.join_fast(u1, u2)` in `joined_fast`.
- Captures `pydcop.dcop.relations.join_slow(u1, u2)` in `joined_slow`.

Checks that the ordered scope of `joined_fast` equals `joined_slow.dimensions` and for each `assignment` in `generate_assignment_as_dict(joined_fast.dimensions)`, `joined_fast(**assignment)` equals `joined_slow(**assignment)`.

Captures `best_time(lambda: pydcop.dcop.relations.join_fast(u1, u2), repeat=10)` in `fast_time` and captures `best_time(lambda: pydcop.dcop.relations.join_slow(u1, u2), repeat=2)` in `slow_time`.
Checks that `fast_time` is less than `slow_time`.
Marked `perf`. Use `-m perf` to select it.

## `ProjectionTestCase`

### [`test_projection_oneVarRel`](test_dcop_relations.py#L2203)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `u1` with `NAryMatrixRelation([x1], np.array([2, 4, 8], np.int8))`, and captures `pydcop.dcop.relations.projection(u1, x1)` in `p`.

Checks that the arity of `p` equals `0` and `p.get_value_for_assignment()` equals `8`.

### [`test_projection_min_oneVarRel`](test_dcop_relations.py#L2218)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `u1` with `NAryMatrixRelation([x1], np.array([2, 4, 8], np.int8))`, and captures `pydcop.dcop.relations.projection(u1, x1, mode='min')` in `p`.

Checks that the arity of `p` equals `0` and `p.get_value_for_assignment()` equals `2`.

### [`test_projection_twoVarsRel`](test_dcop_relations.py#L2233)

- Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`.
- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2], np.array([[2, 16], [4, 32], [8, 64]], np.int8))`.
- Captures `pydcop.dcop.relations.projection(u1, x1)` in `p`.

The test checks the following.

- The arity of `p` equals `1`.
- The ordered scope of `p` equals `[x2]`.
- The value of `p` for assignment `['1']` equals `8`.
- The value of `p` for assignment `['2']` equals `64`.

### [`test_projection_min_twoVarsRel`](test_dcop_relations.py#L2254)

- Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`.
- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2], np.array([[2, 16], [4, 32], [8, 64]], np.int8))`.
- Captures `pydcop.dcop.relations.projection(u1, x1, mode='min')` in `p`.

The test checks the following.

- The arity of `p` equals `1`.
- The ordered scope of `p` equals `[x2]`.
- The value of `p` for assignment `['1']` equals `2`.
- The value of `p` for assignment `['2']` equals `16`.

### [`test_projection_fast_matrix_project_first_axis_max`](test_dcop_relations.py#L2275)

- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `x3` with `Variable('x3', ['u', 'v'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2, x3], np.array([[[1, 2], [3, 4]], [[10, 20], [30, 40]]], np.int8))`.
- Captures `pydcop.dcop.relations.projection_fast(u1, x1)` in `p`.

The test checks the following.

- The ordered scope of `p` equals `[x2, x3]`.
- The value of `p` for assignment `['1', 'u']` equals `10`.
- The value of `p` for assignment `['1', 'v']` equals `20`.
- The value of `p` for assignment `['2', 'u']` equals `30`.
- The value of `p` for assignment `['2', 'v']` equals `40`.

### [`test_projection_fast_matrix_one_var_min_max`](test_dcop_relations.py#L2292)

- Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`.
- Creates `u1` with `NAryMatrixRelation([x1], np.array([2, 4, 8], np.int8))`.
- Captures `pydcop.dcop.relations.projection_fast(u1, x1)` in `p_max`.
- Captures `pydcop.dcop.relations.projection_fast(u1, x1, mode='min')` in `p_min`.

The test checks the following.

- The arity of `p_max` equals `0`.
- `p_max.get_value_for_assignment()` equals `8`.
- The arity of `p_min` equals `0`.
- `p_min.get_value_for_assignment()` equals `2`.

### [`test_projection_fast_matrix_project_middle_axis_min`](test_dcop_relations.py#L2304)

- Creates `x1` with `Variable('x1', ['a', 'b'])`.
- Creates `x3` with `Variable('x3', ['u', 'v'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2, x3], np.array([[[1, 8], [3, 4]], [[10, 20], [30, 12]]], np.int8))`.
- Captures `pydcop.dcop.relations.projection_fast(u1, x2, mode='min')` in `p`.

The test checks the following.

- The ordered scope of `p` equals `[x1, x3]`.
- The value of `p` for assignment `['a', 'u']` equals `1`.
- The value of `p` for assignment `['a', 'v']` equals `4`.
- The value of `p` for assignment `['b', 'u']` equals `10`.
- The value of `p` for assignment `['b', 'v']` equals `12`.

### [`test_projection_fast_matrix_project_last_axis_max`](test_dcop_relations.py#L2321)

- Creates `x1` with `Variable('x1', ['a', 'b'])`.
- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2, x3], np.array([[[1, 8], [3, 4]], [[10, 20], [30, 12]]], np.int8))`.
- Captures `pydcop.dcop.relations.projection_fast(u1, x3)` in `p`.

The test checks the following.

- The ordered scope of `p` equals `[x1, x2]`.
- The value of `p` for assignment `['a', '1']` equals `8`.
- The value of `p` for assignment `['a', '2']` equals `4`.
- The value of `p` for assignment `['b', '1']` equals `20`.
- The value of `p` for assignment `['b', '2']` equals `30`.

### [`test_projection_slow_function_relation_uses_generic_path`](test_dcop_relations.py#L2338)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['1', '2'])`, and captures `pydcop.dcop.relations.projection_slow(u1, x1)` in `p`.

Checks that the ordered scope of `p` equals `[x2]`, the value of `p` for assignment `['1']` equals `8`, and the value of `p` for assignment `['2']` equals `64`.

### [`test_projection_slow_function_relation_one_var_min_max`](test_dcop_relations.py#L2360)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, captures `pydcop.dcop.relations.projection_slow(u1, x1)` in `p_max`, and captures `pydcop.dcop.relations.projection_slow(u1, x1, mode='min')` in `p_min`.

The test checks the following.

- The arity of `p_max` equals `0`.
- `p_max.get_value_for_assignment()` equals `8`.
- The arity of `p_min` equals `0`.
- `p_min.get_value_for_assignment()` equals `2`.

### [`test_projection_slow_uses_direct_evaluation_before_slicing`](test_dcop_relations.py#L2375)

- Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`.
- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `u1` with `DirectOnlyRelation(lambda x1, x2: costs[x1, x2], [x1, x2])`.
- Captures `pydcop.dcop.relations.projection_slow(u1, x1)` in `p`.

Checks that the ordered scope of `p` equals `[x2]`, the value of `p` for assignment `['1']` equals `8`, and the value of `p` for assignment `['2']` equals `64`.

### [`test_projection_slow_falls_back_to_slicing_when_direct_evaluation_fails`](test_dcop_relations.py#L2400)

- Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`.
- Creates `x2` with `Variable('x2', ['1', '2'])`.
- Creates `u1` with `SliceOnlyRelation(lambda x1, x2: costs[x1, x2], [x1, x2])`.
- Captures `pydcop.dcop.relations.projection_slow(u1, x1)` in `p`.

Checks that the ordered scope of `p` equals `[x2]`, the value of `p` for assignment `['1']` equals `8`, and the value of `p` for assignment `['2']` equals `64`.

### [`test_projection_slow_matrix_matches_projection_fast`](test_dcop_relations.py#L2425)

- Creates `x3` with `Variable('x3', ['u', 'v'])`.
- Creates `u1` with `NAryMatrixRelation([x1, x2, x3], np.array([[[1, 8], [3, 4]], [[10, 20], [30, 12]]], np.int8))`.
- Captures `pydcop.dcop.relations.projection_fast(u1, x2, mode='min')` in `p_fast`.
- Captures `pydcop.dcop.relations.projection_slow(u1, x2, mode='min')` in `p_slow`.

The test checks the following.

- The ordered scope of `p_slow` equals `p_fast.dimensions`.
- The value of `p_slow` for assignment `['a', 'u']` equals `1`.
- The value of `p_slow` for assignment `['a', 'v']` equals `4`.
- The value of `p_slow` for assignment `['b', 'u']` equals `10`.
- The value of `p_slow` for assignment `['b', 'v']` equals `12`.

### [`test_benchmark_projection_fast_against_projection_slow`](test_dcop_relations.py#L2444)

- Captures `list(range(7))` in `domain`.
- Captures `np.arange(len(domain) ** 4, dtype=np.float64).reshape((len(domain),) * 4)` in `matrix`.
- Captures `pydcop.dcop.relations.projection_fast(u1, x2)` in `p_fast`.
- Captures `pydcop.dcop.relations.projection_slow(u1, x2)` in `p_slow`.

Checks that the ordered scope of `p_fast` equals `p_slow.dimensions` and for each `assignment` in `generate_assignment_as_dict(p_fast.dimensions)`, `p_fast(**assignment)` equals `p_slow(**assignment)`.

Captures `best_time(lambda: pydcop.dcop.relations.projection_fast(u1, x2), repeat=10)` in `fast_time` and captures `best_time(lambda: pydcop.dcop.relations.projection_slow(u1, x2), repeat=2)` in `slow_time`.
Checks that `fast_time` is less than `slow_time`.
Marked `perf`. Use `-m perf` to select it.
