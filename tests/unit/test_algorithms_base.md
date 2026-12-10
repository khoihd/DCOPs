# Algorithm loading and parameters

Checks parameter typing and validation, default values, and metadata exposed by algorithm modules. [test_algorithms_base.py](test_algorithms_base.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_base.py`.

## `MessageTests`

### [`test_simple_repr`](test_algorithms_base.py#L53)

Creates `msg` with `Message('test', 'str_content')` and converts `msg` to its simple representation in `r`.

Checks that the `'msg_type'` entry in `r` equals `'test'` and the `'content'` entry in `r` equals `'str_content'`.

### [`test_from_repr`](test_algorithms_base.py#L61)

Creates `msg` with `Message('test', 'str_content')`, converts `msg` to its simple representation in `r`, and reconstructs `msg2` from `r`.

Checks that `msg` equals `msg2`.

## `VariableDomainTest`

### [`test_domain_iterator`](test_algorithms_base.py#L71)

Captures `list(range(3))` in `r` and creates `d` with `VariableDomain('luminosity', 'luminosity', r)`.

Checks that for each `value` in `d`, `r` contains `value`.

### [`test_domain_in`](test_algorithms_base.py#L78)

Captures `list(range(3))` in `r` and creates `d` with `VariableDomain('luminosity', 'luminosity', r)`.

Checks that for each `value` in `r`, `d` contains `value`.

### [`test_domain_len`](test_algorithms_base.py#L85)

Captures `list(range(3))` in `r` and creates `d` with `VariableDomain('luminosity', 'luminosity', r)`.

Checks that the length of `d` equals `3`.

### [`test_domain_content`](test_algorithms_base.py#L91)

Captures `list(range(3))` in `r` and creates `d` with `VariableDomain('luminosity', 'luminosity', r)`.

Checks that `d[0]` equals `r[0]`, `d[1]` equals `r[1]`, and `d[2]` equals `r[2]`.

## `GenerateAssignementTestCase`

### [`test_generate_1var`](test_algorithms_base.py#L101)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])` and captures `list(pydcop.dcop.relations.generate_assignment([x1]))` in `ass`.

The test checks the following.

- The length of `ass` equals `len(x1.domain)`.
- `ass` contains `['a']`.
- `ass` contains `['b']`.
- `ass` contains `['c']`.

### [`test_generate_1var_generator`](test_algorithms_base.py#L111)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, captures `pydcop.dcop.relations.generate_assignment([x1])` in `ass`, and sets `res` to `[['a'], ['b'], ['c']]`.

Checks that for each `a` in `ass`, `res` contains `a` and the length of `res` equals `0`.

### [`test_generate_2var`](test_algorithms_base.py#L124)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['a', 'b', 'c'])`, and captures `list(pydcop.dcop.relations.generate_assignment([x1, x2]))` in `ass`.

The test checks the following.

- The length of `ass` equals `len(x1.domain) * len(x2.domain)`.
- `ass` contains `['a', 'a']`.
- `ass` contains `['b', 'c']`.
- `ass` contains `['c', 'a']`.

### [`test_generate_3var`](test_algorithms_base.py#L135)

Creates `x1` with `Variable('x1', ['a1', 'a2', 'a3'])`, creates `x2` with `Variable('x2', ['b1'])`, creates `x3` with `Variable('x3', ['c1', 'c2'])`, and captures `list(pydcop.dcop.relations.generate_assignment([x1, x2, x3]))` in `ass`.

The test checks the following.

- The length of `ass` equals `len(x1.domain) * len(x2.domain) * len(x3.domain)`.
- `ass` contains `['a1', 'b1', 'c2']`.
- `ass` contains `['a3', 'b1', 'c1']`.
- `ass` contains `['a2', 'b1', 'c2']`.

### [`test_generate_iteration_order`](test_algorithms_base.py#L147)

Creates `x1` with `Variable('x1', ['a1', 'a2'])`, creates `x2` with `Variable('x2', ['b1', 'b2'])`, creates `x3` with `Variable('x3', ['c1', 'c2'])`, and captures `list(pydcop.dcop.relations.generate_assignment([x1, x2, x3]))` in `ass`.

Checks that `ass` equals `[['a1', 'b1', 'c1'], ['a1', 'b1', 'c2'], ['a1', 'b2', 'c1'], ['a1', 'b2', 'c2'], ['a2', 'b1', 'c1'], ['a2', 'b1', 'c2'], ['a2', 'b2', 'c1'], ['a2', 'b2', 'c2']]`.

### [`test_generate_yields_distinct_lists`](test_algorithms_base.py#L168)

Creates `x1` with `Variable('x1', ['a1', 'a2'])`, creates `x2` with `Variable('x2', ['b1', 'b2'])`, captures `list(pydcop.dcop.relations.generate_assignment([x1, x2]))` in `ass`, and sets `ass[0][0]` to `'changed'`.

Checks that `ass[1]` equals `['a1', 'b2']`.

## `GenerateAssignementAsDictTestCase`

### [`test_generate_1var`](test_algorithms_base.py#L179)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])` and captures `list(pydcop.dcop.relations.generate_assignment_as_dict([x1]))` in `ass`.

The test checks the following.

- The length of `ass` equals `len(x1.domain)`.
- `ass` contains `{'x1': 'a'}`.
- `ass` contains `{'x1': 'b'}`.
- `ass` contains `{'x1': 'c'}`.

### [`test_generate_2var`](test_algorithms_base.py#L189)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `x2` with `Variable('x2', ['a', 'b', 'c'])`, and captures `list(pydcop.dcop.relations.generate_assignment_as_dict([x1, x2]))` in `ass`.

The test checks the following.

- The length of `ass` equals `len(x1.domain) * len(x2.domain)`.
- `ass` contains `{'x1': 'a', 'x2': 'a'}`.
- `ass` contains `{'x1': 'b', 'x2': 'c'}`.
- `ass` contains `{'x1': 'c', 'x2': 'a'}`.

### [`test_generate_iteration_order`](test_algorithms_base.py#L200)

- Creates `x1` with `Variable('x1', ['a1', 'a2'])`.
- Creates `x2` with `Variable('x2', ['b1', 'b2'])`.
- Creates `x3` with `Variable('x3', ['c1', 'c2'])`.
- Captures `list(pydcop.dcop.relations.generate_assignment_as_dict([x1, x2, x3]))` in `ass`.

Checks that `ass` equals `[{'x1': 'a1', 'x2': 'b1', 'x3': 'c1'}, {'x1': 'a1', 'x2': 'b1', 'x3': 'c2'}, {'x1': 'a1', 'x2': 'b2', 'x3': 'c1'}, {'x1': 'a1', 'x2': 'b2', 'x3': 'c2'}, {'x1': 'a2', 'x2': 'b1', 'x3': 'c1'}, {'x1': 'a2', 'x2': 'b1', 'x3': 'c2'}, {'x1': 'a2', 'x2': 'b2', 'x3': 'c1'}, {'x1': 'a2', 'x2': 'b2', 'x3': 'c2'}]`.

### [`test_generate_yields_distinct_dicts`](test_algorithms_base.py#L221)

Creates `x1` with `Variable('x1', ['a1', 'a2'])`, creates `x2` with `Variable('x2', ['b1', 'b2'])`, captures `list(pydcop.dcop.relations.generate_assignment_as_dict([x1, x2]))` in `ass`, and sets `ass[0]['x1']` to `'changed'`.

Checks that `ass[1]` equals `{'x1': 'a1', 'x2': 'b2'}`.

## `FindArgOptimalTestCase`

### [`test_findargmax`](test_algorithms_base.py#L232)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `u1` with `pydcop.dcop.relations.NAryMatrixRelation([x1], np.array([2, 4, 8], np.int8))`, and captures `pydcop.dcop.relations.find_arg_optimal(x1, u1, mode='max')` in `(m, c)`.

Checks that the length of `m` equals `1`, `m[0]` equals `'c'`, and `c` equals `8`.

### [`test_findargmin`](test_algorithms_base.py#L246)

Creates `x1` with `Variable('x1', ['a', 'b', 'c'])`, creates `u1` with `pydcop.dcop.relations.NAryMatrixRelation([x1], np.array([2, 4, 8], np.int8))`, and captures `pydcop.dcop.relations.find_arg_optimal(x1, u1, mode='min')` in `(m, c)`.

Checks that the length of `m` equals `1`, `m[0]` equals `'a'`, and `c` equals `2`.

### [`test_findargmin_fct`](test_algorithms_base.py#L260)

Creates `v1` with `Variable('v1', list(range(10)))`, creates `f1` with `UnaryFunctionRelation('f1', v1, lambda x: abs(x - 5))`, and captures `pydcop.dcop.relations.find_arg_optimal(v1, f1, mode='min')` in `(m, c)`.

Checks that the length of `m` equals `1`, `m[0]` equals `5`, and `c` equals `0`.

### [`test_findargmin_several_values`](test_algorithms_base.py#L270)

Creates `v1` with `Variable('v1', list(range(10)))`, creates `f1` with `UnaryFunctionRelation('f1', v1, lambda x: 2 if 3 < x < 6 else 10)`, and captures `pydcop.dcop.relations.find_arg_optimal(v1, f1, mode='min')` in `(values, c)`.

The test checks the following.

- The length of `values` equals `2`.
- `values` contains `4`.
- `values` contains `5`.
- `c` equals `2`.

## Standalone tests

### [`test_find_optimal_single_unary_constraint`](test_algorithms_base.py#L285)

Creates `v1` with `Variable('a', [0, 1, 2, 3, 4])`, creates `c1` with `UnaryFunctionRelation('c1', v1, lambda x: abs(x - 2))`, and captures `find_optimal(v1, {}, [c1], 'min')` in `(vals, cost)`.

Checks that `vals` equals `[2]` and `cost` equals `0`.

### [`test_find_optimal_2_unary_constraints`](test_algorithms_base.py#L294)

- Creates `variable` with `Variable('a', [0, 1, 2, 3, 4])`.
- Creates `c1` with `UnaryFunctionRelation('c1', variable, lambda x: abs(x - 3))`.
- Creates `c2` with `UnaryFunctionRelation('c1', variable, lambda x: abs(x - 1) * 2)`.
- Captures `find_optimal(variable, {}, [c1, c2], 'min')` in `(val, sum_costs)`.

Checks that `val` equals `[1]` and `sum_costs` equals `2`.

### [`test_find_optimal_one_binary_constraint`](test_algorithms_base.py#L304)

Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])`, creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`, and captures `find_optimal(v1, {'v2': 1}, [c1], 'min')` in `(val, sum_costs)`.

Checks that `val` equals `[1]` and `sum_costs` equals `0`.

### [`test_find_optimal_several_best_values`](test_algorithms_base.py#L317)

Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])`, creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`, and captures `find_optimal(v1, {'v2': 3}, [c1], 'min')` in `(val, sum_costs)`.

Checks that `val` equals `[0, 3]` and `sum_costs` equals `0`.

### [`test_optimal_cost_value`](test_algorithms_base.py#L336)

Creates `x1` with `VariableWithCostFunc('x1', list(range(10)), lambda x: x * 2 + 1)`.

Checks that `optimal_cost_value(x1, 'min')` equals `(0, 1)` and `optimal_cost_value(x1, 'max')` equals `(9, 19)`.

### [`test_check_type_by_string`](test_algorithms_base.py#L347)

Calls `pydcop.algorithms.is_of_type_by_str(2, 'int')`, calls `pydcop.algorithms.is_of_type_by_str(2.5, 'float')`, and calls `pydcop.algorithms.is_of_type_by_str('foo', 'str')`.
This is a smoke check. The test requires the operation to complete without raising and makes no explicit assertion about the result.

### [`test_check_type_by_string_invalid_type`](test_algorithms_base.py#L353)

Checks that `pydcop.algorithms.is_of_type_by_str(2, 'str')` evaluates to false, `pydcop.algorithms.is_of_type_by_str('2.5', 'float')` evaluates to false, and `pydcop.algorithms.is_of_type_by_str(0.25, 'int')` evaluates to false.

### [`test_is_valid_param_value`](test_algorithms_base.py#L359)

Creates `param_def` with `pydcop.algorithms.AlgoParameterDef('p', 'str', ['a', 'b'], 'b')`.

Checks that `pydcop.algorithms.check_param_value('b', param_def)` equals `'b'`, `pydcop.algorithms.check_param_value('a', param_def)` equals `'a'`, and `pydcop.algorithms.check_param_value('invalid_value', param_def)` raises `ValueError`.

### [`test_algo_parameters_all_defaults`](test_algorithms_base.py#L380)

Captures `pydcop.algorithms.prepare_algo_params({}, algo_param_defs)` in `default_params`.

The test checks the following.

- `default_params` contains `'param1'`.
- The `'param1'` entry in `default_params` equals `'val1'`.
- `default_params` contains `'param2'`.
- The `'param2'` entry in `default_params` is `None`.

### [`test_algo_parameters_with_valid_str_param`](test_algorithms_base.py#L389)

Captures `pydcop.algorithms.prepare_algo_params({'param1': 'val2'}, algo_param_defs)` in `params`.

Checks that `params` contains `'param1'` and the `'param1'` entry in `params` equals `'val2'`.

### [`test_algo_parameters_with_valid_int_param`](test_algorithms_base.py#L395)

Captures `pydcop.algorithms.prepare_algo_params({'param2': 5}, algo_param_defs)` in `params`.

Checks that `params` contains `'param2'` and the `'param2'` entry in `params` equals `5`.

### [`test_algo_parameters_with_all_params`](test_algorithms_base.py#L401)

Captures `pydcop.algorithms.prepare_algo_params({'param1': 'val2', 'param2': 10}, algo_param_defs)` in `params`.

The test checks the following.

- `params` contains `'param1'`.
- The `'param1'` entry in `params` equals `'val2'`.
- `params` contains `'param2'`.
- The `'param2'` entry in `params` equals `10`.

### [`test_algo_parameters_with_int_conversion`](test_algorithms_base.py#L411)

Captures `pydcop.algorithms.prepare_algo_params({'param2': '10'}, algo_param_defs)` in `params`.

Checks that the `'param2'` entry in `params` equals `10`.

### [`test_algo_parameters_with_invalid_param`](test_algorithms_base.py#L417)

Checks that `pydcop.algorithms.prepare_algo_params({'invalid_param': 'foo'}, algo_param_defs)` raises `ValueError`.

### [`test_algo_parameters_with_invalid_value`](test_algorithms_base.py#L422)

Checks that `pydcop.algorithms.prepare_algo_params({'break_mode': 'invalid'}, algo_param_defs)` raises `ValueError`.
