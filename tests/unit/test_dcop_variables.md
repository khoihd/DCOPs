# Variable and domain objects

Covers domain values and indexing, variable identity, costs, external values, and serialization. [test_dcop_variables.py](test_dcop_variables.py)

Run with `uv run python -m pytest tests/unit/test_dcop_variables.py`.

## `TestVariableDomain`

### [`test_simple_repr`](test_dcop_variables.py#L52)

Creates `d` with `Domain('d', 'foo', [1, 2, 3])` and converts `d` to its simple representation in `r`.

The test checks the following.

- The `'__qualname__'` entry in `r` equals `'Domain'`.
- The `'__module__'` entry in `r` equals `'pydcop.dcop.objects'`.
- The `'name'` entry in `r` equals `'d'`.
- The `'domain_type'` entry in `r` equals `'foo'`.

### [`test_from_simple_repr`](test_dcop_variables.py#L62)

Creates `d` with `Domain('d', 'foo', [1, 2, 3])`, converts `d` to its simple representation in `r`, and reconstructs `d2` from `r`.

Checks that `d` equals `d2`.

### [`test_hash`](test_dcop_variables.py#L69)

Creates `d1` with `Domain('d', 'foo', [1, 2, 3])` and captures `hash(d1)` in `h1`.
Checks that `h1` is a non-`None` value.

Creates `d2` with `Domain('d', 'foo', [1, 2, 4])` and captures `hash(d2)` in `h2`.
Checks that `h2` is a non-`None` value and `h1` differs from `h2`.

Creates `d3` with `Domain('d', 'foo', [1, 2, 3])` and captures `hash(d3)` in `h3`.
Checks that `h1` equals `h3`.

## `TestVariable`

### [`test_list_domain`](test_dcop_variables.py#L87)

Creates `v` with `Variable('v', [1, 2, 3, 4])`.

Checks that the domain of `v` evaluates to true.

### [`test_raises_when_no_domain`](test_dcop_variables.py#L91)

Checks that `Variable('v', None)` raises `ValueError`.

### [`test_no_initial_value`](test_dcop_variables.py#L94)

Creates `v` with `Variable('v', [1, 2, 3, 4])`.

Checks that `v.initial_value` is `None`.

### [`test_initial_value`](test_dcop_variables.py#L98)

Creates `v` with `Variable('v', [1, 2, 3, 4], 2)`.

Checks that `v.initial_value` equals `2`.

### [`test_invalid_initial_value`](test_dcop_variables.py#L102)

Checks that `Variable('v', [1, 2, 3, 4], 'A')` raises `ValueError` and `Variable('v', [1, 2, 3, 4], initial_value='A')` raises `ValueError`.

### [`test_simple_repr`](test_dcop_variables.py#L106)

Creates `d` with `VariableDomain('d', 'foo', [1, 2, 3])`, creates `v` with `Variable('v1', d, 2)`, and converts `v` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'v1'`, the `'initial_value'` entry in `r` equals `2`, and the `'domain'` entry in `r` equals `simple_repr(d)`.

### [`test_simple_repr_no_initial_value`](test_dcop_variables.py#L115)

Creates `d` with `VariableDomain('d', 'foo', [1, 2, 3])`, creates `v` with `Variable('v1', d)`, and converts `v` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'v1'`, the `'initial_value'` entry in `r` is `None`, and the `'domain'` entry in `r` equals `simple_repr(d)`.

### [`test_simple_repr_list_based_domain`](test_dcop_variables.py#L125)

Creates `v` with `Variable('v1', [1, 2, 3])` and converts `v` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'v1'`, the `'initial_value'` entry in `r` is `None`, and `r['domain']['values']` contains `1`.

### [`test_from_simple_repr`](test_dcop_variables.py#L135)

Creates `d` with `VariableDomain('d', 'foo', [1, 2, 3])`, creates `v` with `Variable('v1', d)`, and converts `v` to its simple representation in `r`.

Checks that `v` equals `from_repr(r)`.

### [`test_hash`](test_dcop_variables.py#L142)

Creates `d1` with `VariableDomain('d', 'foo', [1, 2, 3])`, creates `v1` with `Variable('v1', d1)`, and creates `v2` with `Variable('v2', d1)`.

Checks that the hash of `v1` differs from `hash(v2)` and the hash of `v1` equals `hash(Variable('v1', d1))`.

### [`test_hash_diferent_initial_value`](test_dcop_variables.py#L150)

Creates `d1` with `VariableDomain('d', 'foo', [1, 2, 3])`, creates `v1` with `Variable('v1', d1, 1)`, and creates `vo` with `Variable('v1', d1, 2)`.

Checks that the hash of `v1` differs from `hash(vo)`.

## `TestVariableWithCostDict`

### [`test_cost_dict`](test_dcop_variables.py#L159)

Creates `v1` with `VariableWithCostDict('v1', [1, 2, 3], {1: 0.5, 2: 0.8, 3: 1})`.

Checks that `v1.cost_for_val(3)` equals `1`.

### [`test_cost_dict_simple_repr`](test_dcop_variables.py#L164)

Creates `v1` with `VariableWithCostDict('v1', [1, 2, 3], {1: 0.5, 2: 0.8, 3: 1})` and converts `v1` to its simple representation in `r`.

Checks that the `'costs'` entry in `r` equals `{1: 0.5, 2: 0.8, 3: 1}`.

### [`test_cost_dict_from_repr`](test_dcop_variables.py#L170)

Creates `v1` with `VariableWithCostDict('v1', [1, 2, 3], {1: 0.5, 2: 0.8, 3: 1})`, converts `v1` to its simple representation in `r`, and reconstructs `v2` from `r`.

Checks that `v1` equals `v2`.

### [`test_hash`](test_dcop_variables.py#L177)

Creates `d1` with `VariableDomain('d', 'foo', [1, 2, 3])`, creates `v1` with `VariableWithCostDict('v1', d1, {1: 1, 2: 2, 3: 3})`, and creates `v1_othercosts` with `VariableWithCostDict('v1', d1, {1: 2, 2: 2, 3: 3})`.
Checks that the hash of `v1` differs from `hash(v1_othercosts)`.

Creates `v1_othername` with `VariableWithCostDict('v1_other', d1, {1: 1, 2: 2, 3: 3})`.
Checks that the hash of `v1` differs from `hash(v1_othername)` and the hash of `v1` equals `hash(VariableWithCostDict('v1', d1, {1: 1, 2: 2, 3: 3}))`.

## `TestVariableWithCostFunc`

### [`test_with_lambda_cost_func`](test_dcop_variables.py#L194)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])` and creates `v` with `VariableWithCostFunc('v', domain, cost_func=lambda x: x * 2)`.

Checks that `v.cost_for_val(1)` equals `2`, `v.cost_for_val(3)` equals `6`, and `v.cost_for_val(4)` equals `8`.

### [`test_with_named_cost_func`](test_dcop_variables.py#L202)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])` and creates `v` with `VariableWithCostFunc('v', domain, cost_func=cost_func)`.

Checks that `v.cost_for_val(1)` equals `0.5`, `v.cost_for_val(3)` equals `1.5`, and `v.cost_for_val(4)` equals `2`.

### [`test_with_expression_based_cost_func`](test_dcop_variables.py#L214)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`, creates `cost_func` with `ExpressionFunction('v +1')`, and creates `v` with `VariableWithCostFunc('v', domain, cost_func=cost_func)`.

Checks that `v.cost_for_val(1)` equals `2` and `v.cost_for_val(3)` equals `4`.

### [`test_raise_on_expression_with_wrong_variable`](test_dcop_variables.py#L222)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])` and creates `cost_func` with `ExpressionFunction('w +1')`.

Checks that `VariableWithCostFunc('v', domain, cost_func=cost_func)` raises `ValueError`.

### [`test_raise_on_expression_with_many_variable`](test_dcop_variables.py#L229)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])` and creates `cost_func` with `ExpressionFunction('v+ w +1')`.

Checks that `VariableWithCostFunc('v', domain, cost_func=cost_func)` raises `ValueError`.

### [`test_simple_repr_not_supported_with_arbitrary_cost_func`](test_dcop_variables.py#L236)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])` and creates `v` with `VariableWithCostFunc('v', domain, cost_func=cost_func)`.

Checks that `simple_repr(v)` raises `SimpleReprException`.

### [`test_simple_repr_with_expression_function`](test_dcop_variables.py#L246)

- Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`.
- Creates `cost_func` with `ExpressionFunction('v / 2')`.
- Creates `v` with `VariableWithCostFunc('v', domain, cost_func=cost_func)`.
- Converts `v` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'v'` and the `'expression'` entry in `r['cost_func']` equals `'v / 2'`.

### [`test_from_repr_with_expression_function`](test_dcop_variables.py#L256)

Creates `cost_func` with `ExpressionFunction('v / 2')`, creates `v` with `VariableWithCostFunc('v', domain, cost_func=cost_func)`, converts `v` to its simple representation in `r`, and reconstructs `v2` from `r`.

Checks that `v2.cost_for_val(2)` equals `v.cost_for_val(2)` and `v2` equals `v`.

### [`test_hash`](test_dcop_variables.py#L267)

- Creates `d1` with `VariableDomain('d', 'foo', [1, 2, 3])`.
- Creates `v1` with `VariableWithCostFunc('v1', d1, cost_func=ExpressionFunction('v1/2'))`.
- Creates `v1_othercosts` with `VariableWithCostFunc('v1', d1, cost_func=ExpressionFunction('v1/3'))`.

Checks that the hash of `v1` differs from `hash(v1_othercosts)`.

Creates `v1_othername` with `VariableWithCostFunc('v1_other', d1, cost_func=ExpressionFunction('v1_other/2'))`.
Checks that the hash of `v1` differs from `hash(v1_othername)` and the hash of `v1` equals `hash(VariableWithCostFunc('v1', d1, cost_func=ExpressionFunction('v1/2')))`.

## `TestVariableWithNoisyFunctionCost`

### [`test_simple_repr_with_expression_function`](test_dcop_variables.py#L289)

- Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`.
- Creates `cost_func` with `ExpressionFunction('v / 2')`.
- Creates `v` with `VariableNoisyCostFunc('v', domain, cost_func=cost_func)`.
- Converts `v` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'v'` and the `'expression'` entry in `r['cost_func']` equals `'v / 2'`.

### [`test_from_repr_with_expression_function`](test_dcop_variables.py#L299)

Creates `v` with `VariableNoisyCostFunc('v', domain, cost_func=cost_func)`, reconstructs `v2` from `r`, captures `v2.cost_for_val(2)` in `c1`, and captures `v.cost_for_val(2)` in `c2`.

Checks that `abs(c1 - c2)` is at most `v.noise_level * 2` and `v2` equals `v`.

### [`test_hash`](test_dcop_variables.py#L314)

- Creates `d1` with `VariableDomain('d', 'foo', [1, 2, 3])`.
- Creates `v1` with `VariableNoisyCostFunc('v1', d1, cost_func=ExpressionFunction('v1/2'))`.
- Creates `v1_othercosts` with `VariableNoisyCostFunc('v1', d1, cost_func=ExpressionFunction('v1/3'))`.

Checks that the hash of `v1` differs from `hash(v1_othercosts)`.

Creates `v1_othername` with `VariableNoisyCostFunc('v1_other', d1, cost_func=ExpressionFunction('v1_other/2'))`.
Checks that the hash of `v1` differs from `hash(v1_othername)` and the hash of `v1` equals `hash(VariableNoisyCostFunc('v1', d1, cost_func=ExpressionFunction('v1/2')))`.

## `TestExternalVariables`

### [`test_create`](test_dcop_variables.py#L336)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])` and creates `v` with `ExternalVariable('v', domain, value=1)`.

Checks that the name of `v` equals `'v'`, the domain of `v` equals `domain`, and `v.value` equals `1`.

### [`test_clone`](test_dcop_variables.py#L344)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`, creates `v` with `ExternalVariable('v', domain, value=1)`, and captures `v.clone()` in `v_clone`.

Checks that the name of `v_clone` equals `'v'`, the domain of `v_clone` equals `domain`, and `v_clone.value` equals `1`.

### [`test_create_no_initial_value`](test_dcop_variables.py#L352)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`.

Checks that `ExternalVariable('v', domain)` raises `ValueError`.

### [`test_set_value_in_domain`](test_dcop_variables.py#L358)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`, creates `v` with `ExternalVariable('v', domain, value=1)`, and sets `v.value` to `2`.

Checks that `v.value` equals `2`.

### [`test_set_value_not_in_domain`](test_dcop_variables.py#L365)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])` and creates `v` with `ExternalVariable('v', domain, value=1)`.

Checks that `set_value(5)` raises `ValueError` and `v.value` equals `1`.

### [`test_cb_subscribed`](test_dcop_variables.py#L376)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`, creates `v` with `ExternalVariable('v', domain, value=1)`, calls `v.subscribe(cb)`, and sets `v.value` to `2`.

Checks that the most recent call to `cb` uses `2`.

### [`test_cb_subscribed_no_change`](test_dcop_variables.py#L385)

Creates `v` with `ExternalVariable('v', domain, value=1)`, sets `v.value` to `2`, calls `v.subscribe(cb)`, and sets `v.value` to `2`.
Checks that `cb.called` evaluates to false.

Sets `v.value` to `3`.
Checks that the most recent call to `cb` uses `3`.

Sets `v.value` to `3`.
Checks that `cb.called` evaluates to false.

### [`test_cb_unsusbcribed`](test_dcop_variables.py#L402)

Creates `v` with `ExternalVariable('v', domain, value=1)`, calls `v.subscribe(cb)`, calls `v.unsubscribe(cb)`, and sets `v.value` to `2`.

Checks that `cb.called` evaluates to false.

### [`test_clone_cb`](test_dcop_variables.py#L412)

Calls `v.subscribe(cb)`, captures `v.clone()` in `v_clone`, calls `v_clone.subscribe(cb_clone)`, and sets `v_clone.value` to `3`.

Checks that `cb.called` evaluates to false and the most recent call to `cb_clone` uses `3`.

### [`test_simple_repr`](test_dcop_variables.py#L426)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`, creates `v` with `ExternalVariable('v', domain, value=1)`, and converts `v` to its simple representation in `r`.

Checks that the `'name'` entry in `r` equals `'v'` and the `'value'` entry in `r` equals `1`.

### [`test_from_repr`](test_dcop_variables.py#L435)

Creates `domain` with `VariableDomain('d', 'd', [1, 2, 3, 4])`, creates `v` with `ExternalVariable('v', domain, value=1)`, converts `v` to its simple representation in `r`, and reconstructs `v1` from `r`.

Checks that `v` equals `v1`.

## `TestMassVariableCreation`

### [`test_create_several_variables_from_list`](test_dcop_variables.py#L445)

Creates `d` with `Domain('color', '', ['R', 'G', 'B'])` and captures `create_variables('x_', ['a1', 'a2', 'a3'], d)` in `variables`.

Checks that `variables` contains `'x_a1'`, `variables['x_a2']` is an instance of `Variable`, and the name of `variables['x_a3']` equals `'x_a3'`.

### [`test_create_several_variables_from_range`](test_dcop_variables.py#L453)

Creates `d` with `Domain('color', '', ['R', 'G', 'B'])` and captures `create_variables('x_', range(10), d)` in `variables`.

Checks that `variables` contains `'x_1'`, `variables['x_2']` is an instance of `Variable`, and the name of `variables['x_3']` equals `'x_3'`.

### [`test_create_several_variables_from_several_lists`](test_dcop_variables.py#L461)

Creates `d` with `Domain('color', '', ['R', 'G', 'B'])` and captures `create_variables('m_', (['x1', 'x2'], ['a1', 'a2', 'a3']), d)` in `variables`.

The test checks the following.

- The length of `variables` equals `6`.
- `variables` contains `('x1', 'a2')`.
- `variables['x2', 'a3']` is an instance of `Variable`.
- The name of `variables['x2', 'a3']` equals `'m_x2_a3'`.

### [`test_create_several_binvariables_from_list`](test_dcop_variables.py#L470)

Captures `create_binary_variables('x_', ['a1', 'a2', 'a3'])` in `variables`.

Checks that `variables` contains `'x_a1'`, `variables['x_a2']` is an instance of `BinaryVariable`, and the name of `variables['x_a3']` equals `'x_a3'`.

### [`test_create_several_binvariables_from_several_lists`](test_dcop_variables.py#L477)

Captures `create_binary_variables('m_', (['x1', 'x2'], ['a1', 'a2', 'a3']))` in `variables`.

The test checks the following.

- The length of `variables` equals `6`.
- `variables` contains `('x1', 'a2')`.
- `variables['x2', 'a3']` is an instance of `BinaryVariable`.
- The name of `variables['x2', 'a3']` equals `'m_x2_a3'`.
