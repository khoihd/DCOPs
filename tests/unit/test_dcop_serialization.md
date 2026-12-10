# DCOP YAML serialization

Checks how models, variables, relations, agents, and scenarios are loaded from or written as YAML. [test_dcop_serialization.py](test_dcop_serialization.py)

Run with `uv run python -m pytest tests/unit/test_dcop_serialization.py`.

## Tests

### [`test_load_name_and_description`](test_dcop_serialization.py#L46)

Loads `'\n    name: dcop name\n    description: dcop description\n    objective: min\n    '` as `dcop`.

Checks that the name of `dcop` equals `'dcop name'`, `dcop.description` evaluates to true, and `dcop.objective` evaluates to true.

### [`test_raises_when_no_name`](test_dcop_serialization.py#L60)

Checks that `load_dcop('\n    description: dcop description\n    objective: max\n    ')` raises `ValueError`.

### [`test_load_name_without_desc`](test_dcop_serialization.py#L70)

Loads `'\n    name: dcop name\n    objective: max\n    '` as `dcop`.

Checks that the name of `dcop` equals `'dcop name'`, `dcop.objective` equals `'max'`, and `dcop.description` equals `''`.

### [`test_load_name_long_desc`](test_dcop_serialization.py#L83)

Loads `'\n    name: dcop name\n    description: A long dcop description that span on several lines. Lorem \n                 ipsum sed dolores et tutti quanti.\n    objective: max\n    '` as `dcop`.

The test checks the following.

- The name of `dcop` equals `'dcop name'`.
- `dcop.description` equals `'A long dcop description that span on several lines. Lorem ipsum sed dolores et tutti quanti.'`.

### [`test_raises_when_invalid_objective`](test_dcop_serialization.py#L100)

Checks that `load_dcop('\n    name: dcop name\n    description: dcop description\n    objective: foo\n    ')` raises `ValueError`.

### [`test_raises_when_no_objective`](test_dcop_serialization.py#L111)

Checks that `load_dcop('\n    name: dcop name\n    description: dcop description\n    ')` raises `ValueError`.

## `TestDcopLoadDomains`

In the shared setup, `self.dcop_str` comes from `'\n        name: dcop name\n        description: dcop description\n        objective: min        \n        '`.

### [`test_simple_domain`](test_dcop_serialization.py#L129)

Calls `self.dcop_str += '\n        domains:\n          d1:\n            type: d1_type\n            values: [0, 1, 2]\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.domains` equals `1`.

Sets `d` from `dcop.domains['d1']`.
Checks that the name of `d` equals `'d1'` and the type of `d` equals `'d1_type'`.

### [`test_extensive_int_domain`](test_dcop_serialization.py#L144)

Calls `self.dcop_str += '\n        domains:\n          d1:\n            type: d1_type\n            values: [0, 1, 2]\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.domains` equals `1`.

Sets `d` from `dcop.domains['d1']`.
The test checks the following.

- The name of `d` equals `'d1'`.
- The type of `d` equals `'d1_type'`.
- The length of `d.values` equals `3`.
- `d.values` equals `(0, 1, 2)`.

### [`test_range_int_domain`](test_dcop_serialization.py#L161)

Calls `self.dcop_str += '\n        domains:\n          d1:\n            type: d1_type\n            values: [0 .. 10]\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.domains` equals `1`.

Sets `d` from `dcop.domains['d1']`.
The test checks the following.

- The name of `d` equals `'d1'`.
- The type of `d` equals `'d1_type'`.
- The length of `d.values` equals `11`.
- `d.values` equals `tuple(range(11))`.

### [`test_string_domain`](test_dcop_serialization.py#L177)

Calls `self.dcop_str += '\n        domains:\n          d1:\n            type: d1_type\n            values: [A, B, C]\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.domains` equals `1`.

Sets `d` from `dcop.domains['d1']`.
The test checks the following.

- The name of `d` equals `'d1'`.
- The type of `d` equals `'d1_type'`.
- The length of `d.values` equals `3`.
- `d.values` equals `('A', 'B', 'C')`.

### [`test_boolean_domain`](test_dcop_serialization.py#L193)

Calls `self.dcop_str += '\n        domains:\n          d1_bool:\n            type: d1_type\n            values: [true, false]\n        '`, captures `load_dcop(self.dcop_str)` in `dcop`, and sets `d` from `dcop.domains['d1_bool']`.

The test checks the following.

- The name of `d` equals `'d1_bool'`.
- The type of `d` equals `'d1_type'`.
- The length of `d.values` equals `2`.
- `d.values` equals `(True, False)`.

### [`test_several_domain`](test_dcop_serialization.py#L208)

- Calls `self.dcop_str += '\n        domains:\n          d_str:\n            type: d1_type\n            values: [A, B, C]\n          d_bool:\n            type: d1_type\n            values: [true, false]\n          d_range:\n            type: d1_type\n            values: [0 .. 10]\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

The test checks the following.

- The length of `dcop.domains` equals `3`.
- The name of `dcop.domains['d_str']` equals `'d_str'`.
- The length of `dcop.domains['d_str'].values` equals `3`.
- The name of `dcop.domains['d_bool']` equals `'d_bool'`.
- The length of `dcop.domains['d_bool'].values` equals `2`.
- The name of `dcop.domains['d_range']` equals `'d_range'`.
- The length of `dcop.domains['d_range'].values` equals `11`.

## `TestDcopLoadVariables`

### [`test_variable`](test_dcop_serialization.py#L245)

Calls `self.dcop_str += '\n        variables:\n          v1:\n            domain : d1     \n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.variables` equals `1` and `dcop.variables` contains `'v1'`.

Captures `dcop.variable('v1')` in `v1`.
Checks that the name of `v1` equals `'v1'` and the name of `v1.domain` equals `'d1'`.

### [`test_variable_with_initial_value`](test_dcop_serialization.py#L260)

Calls `self.dcop_str += '\n        variables:\n          v1:\n            domain : d1\n            initial_value: 1\n        '`, captures `load_dcop(self.dcop_str)` in `dcop`, and captures `dcop.variable('v1')` in `v1`.

Checks that `v1.initial_value` equals `1`.

### [`test_raise_when_invalid_initial_value`](test_dcop_serialization.py#L273)

Calls `self.dcop_str += '\n        variables:\n          v1:\n            domain : d1\n            initial_value: N\n        '`.

Checks that `load_dcop(self.dcop_str)` raises `ValueError`.

### [`test_several_variables`](test_dcop_serialization.py#L283)

Calls `self.dcop_str += '\n        variables:\n          v1:\n            domain : d1     \n          v2:\n            domain : d1     \n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.variables` equals `2` and `dcop.variables` contains `'v1'`.

Captures `dcop.variable('v1')` in `v1`.
Checks that the name of `v1` equals `'v1'`, the name of `v1.domain` equals `'d1'`, and `dcop.variables` contains `'v2'`.

Captures `dcop.variable('v2')` in `v2`.
Checks that the name of `v2` equals `'v2'` and the name of `v2.domain` equals `'d1'`.

## `TestDcopLoadVariablesWithCost`

### [`test_variable_with_cost_function`](test_dcop_serialization.py#L319)

Calls `self.dcop_str += '\n        variables:\n          v1:\n            domain : d1     \n            cost_function: 0.2 * v1\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.variables` equals `1` and `dcop.variables` contains `'v1'`.

Captures `dcop.variable('v1')` in `v1`.
Checks that `v1.cost_for_val(1)` equals `0.2`.

### [`test_variable_with_cost`](test_dcop_serialization.py#L334)

- Calls `self.dcop_str += '\n          colors:\n            type: color\n            values: [R, G]\n        \n        variables:\n          v1:\n            domain: colors\n            cost_function: " -0.1 if v1 == \'R\' else 0.2"\n          v2:\n            domain: colors\n            cost_function: "-0.4 if v2 == \'G\' else 0.5"\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.
- Captures `dcop.variable('v1')` in `v1`.

Checks that `v1.cost_for_val('R')` equals `-0.1` and `v1.cost_for_val('G')` equals `0.2`.

Captures `dcop.variable('v2')` in `v2`.
Checks that `v2.cost_for_val('R')` equals `0.5` and `v2.cost_for_val('G')` equals `-0.4`.

### [`test_variable_with_noisy_cost_function`](test_dcop_serialization.py#L356)

Calls `self.dcop_str += '\n        variables:\n          v1:\n            domain : d1     \n            cost_function: 0.2 * v1\n            noise_level: 0.05\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.variables` equals `1` and `dcop.variables` contains `'v1'`.

Captures `dcop.variable('v1')` in `v1` and sets `all_equal` to `True`.
Checks that for each `v` in `dcop.domain('d1').values`, `v * 0.2 + 0.05` is at least `noisy_cost` and `v * 0.2 - 0.05` is at most `v * 0.2` and `all_equal` evaluates to false.

## `TestDcopLoadExternalVariables`

### [`test_variable`](test_dcop_serialization.py#L396)

Calls `self.dcop_str += '\n        external_variables:\n          ext_var1:\n            domain: d1\n            initial_value: 2\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.external_variables` equals `1` and `dcop.external_variables` contains `'ext_var1'`.

Captures `dcop.get_external_variable('ext_var1')` in `e1`.
Checks that the name of `e1` equals `'ext_var1'` and the name of `e1.domain` equals `'d1'`.

## `TestDcopLoadConstraints`

### [`test_one_var_constraint`](test_dcop_serialization.py#L438)

Calls `self.dcop_str += '\n        constraints:\n          cost_v1:\n            type: intention\n            function: v1 * 0.4\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.constraints` equals `1`.

Captures `dcop.constraint('cost_v1')` in `c`.
Checks that the name of `c` equals `'cost_v1'` and `c(v1=10)` equals `4`.

### [`test_two_var_constraint`](test_dcop_serialization.py#L453)

Calls `self.dcop_str += '\n        constraints:\n          ws:\n            type: intention\n            function: v1 * 4 - 2 * v2\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.constraints` equals `1`.

Captures `dcop.constraint('ws')` in `c`.
Checks that the name of `c` equals `'ws'` and `c(v1=10, v2=3)` equals `34`.

### [`test_external_var_constraint`](test_dcop_serialization.py#L468)

Calls `self.dcop_str += '\n        constraints:\n          cond:\n            type: intention\n            function: 10 if e1 else 0\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.constraints` equals `1`.

Captures `dcop.constraint('cond')` in `c`.
Checks that the name of `c` equals `'cond'`, `c(e1=True)` equals `10`, and `c(e1=False)` equals `0`.

### [`test_complex_constraint`](test_dcop_serialization.py#L484)

Calls `self.dcop_str += '\n        constraints:\n          cond:\n            type: intention\n            function: 10 if e1 and v1 == v2 else 0\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.constraints` equals `1`.

Captures `dcop.constraint('cond')` in `c`.
The test checks the following.

- The name of `c` equals `'cond'`.
- `c(e1=True, v1=1, v2=1)` equals `10`.
- `c(e1=True, v1=1, v2=2)` equals `0`.
- `c(e1=False, v1=1, v2=1)` equals `0`.
- `c(e1=False, v1=1, v2=2)` equals `0`.

### [`test_multiline_intention_constraint`](test_dcop_serialization.py#L502)

- Calls `self.dcop_str += '\n        constraints:\n          cond:\n            type: intention\n            function: | \n              if e1:\n                  b = v1 * 2\n              else:\n                  b = 0\n              return b + v2\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

Checks that the length of `dcop.constraints` equals `1`.

Captures `dcop.constraint('cond')` in `c`.
The test checks the following.

- The name of `c` equals `'cond'`.
- `c(e1=True, v1=1, v2=1)` equals `3`.
- `c(e1=True, v1=1, v2=2)` equals `4`.
- `c(e1=False, v1=1, v2=1)` equals `1`.
- `c(e1=False, v1=1, v2=2)` equals `2`.

### [`test_extensional_constraint_one_var`](test_dcop_serialization.py#L525)

- Calls `self.dcop_str += '\n        constraints:\n          cost_v1:\n            type: extensional\n            default: 10\n            variables: v1\n            values: \n                2: 2\n                3: 5\n                4: 0 | 3\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

Checks that the length of `dcop.constraints` equals `1`.

Captures `dcop.constraint('cost_v1')` in `c`.
The test checks the following.

- The name of `c` equals `'cost_v1'`.
- The length of `c.dimensions` equals `1`.
- The name of `c.dimensions[0]` equals `'v1'`.
- `c(v1=2)` equals `2`.
- `c(v1=5)` equals `3`.
- `c(v1=0)` equals `4`.
- `c(v1=3)` equals `4`.
- `c(v1=7)` equals `10`.

### [`test_extensional_constraint_two_var`](test_dcop_serialization.py#L551)

- Calls `self.dcop_str += '\n        constraints:\n          ext_test:\n            type: extensional\n            default: 10\n            variables: [v1, v2]\n            values: \n                2: 2 2\n                3: 5 5\n                4: 1 1 | 3 3\n                5: 1 3 | 2 3 | 3 4\n                6: 3 1 | 3 2 | 4 3\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

Checks that the length of `dcop.constraints` equals `1`.

Captures `dcop.constraint('ext_test')` in `c`.
The test checks the following.

- The name of `c` equals `'ext_test'`.
- The length of `c.dimensions` equals `2`.
- `[v.name for v in c.dimensions]` equals `['v1', 'v2']`.
- `c(v1=2, v2=2)` equals `2`.
- `c(v1=5, v2=5)` equals `3`.
- `c(v1=1, v2=1)` equals `4`.
- `c(v1=3, v2=3)` equals `4`.
- `c(v1=1, v2=3)` equals `5`.
- `c(v1=2, v2=3)` equals `5`.
- `c(v1=3, v2=4)` equals `5`.
- `c(v1=3, v2=1)` equals `6`.
- `c(v1=3, v2=2)` equals `6`.
- `c(v1=4, v2=3)` equals `6`.
- `c(v1=7, v2=7)` equals `10`.

## `TestDcopLoadAgents`

### [`test_one_agent`](test_dcop_serialization.py#L615)

Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.agents` equals `1` and `dcop.agents` contains `'a1'`.

Captures `dcop.agent('a1')` in `a1`.
Checks that the name of `a1` equals `'a1'` and `a1.capacity` equals `100`.

### [`test_one_agent_with_arbitrary_attr`](test_dcop_serialization.py#L630)

Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n              foo: 12\n        '` and captures `load_dcop(self.dcop_str)` in `dcop`.
Checks that the length of `dcop.agents` equals `1` and `dcop.agents` contains `'a1'`.

Captures `dcop.agent('a1')` in `a1`.
Checks that the name of `a1` equals `'a1'`, `a1.capacity` equals `100`, and `a1.foo` equals `12`.

### [`test_agents_with_default_route`](test_dcop_serialization.py#L647)

- Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n            a2:\n              capacity: 100\n            a3:\n              capacity: 100\n        routes: \n            default: 42\n            a1:\n              a2: 10\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

The test checks the following.

- The length of `dcop.agents` equals `3`.
- `dcop.agents` contains `'a1'`.
- `dcop.agents` contains `'a2'`.
- `dcop.agent('a2').default_route` equals `42`.
- `dcop.agent('a1').route('a2')` equals `10`.
- `dcop.agent('a2').route('a1')` equals `10`.
- `dcop.agent('a1').route('a1')` equals `0`.
- `dcop.agent('a2').route('a2')` equals `0`.
- `dcop.agent('a1').route('a3')` equals `42`.
- `dcop.agent('a2').route('a3')` equals `42`.

### [`test_agents_no_route_def`](test_dcop_serialization.py#L679)

- Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n            a2:\n              capacity: 100\n            a3:\n              capacity: 100\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

Checks that `dcop.agent('a1').route('a3')` equals `1`.

### [`test_agents_no_default_route`](test_dcop_serialization.py#L695)

- Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n            a2:\n              capacity: 100\n            a3:\n              capacity: 100\n        routes: \n            a1:\n              a2: 10\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

The test checks the following.

- The length of `dcop.agents` equals `3`.
- `dcop.agents` contains `'a1'`.
- `dcop.agents` contains `'a2'`.
- `dcop.agent('a1').route('a3')` equals `1`.

### [`test_duplicate_route_raises`](test_dcop_serialization.py#L719)

- Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n            a2:\n              capacity: 100\n            a3:\n              capacity: 100\n        routes: \n            a1:\n              a2: 10\n            a2:\n              a1: 5\n        '`.

Checks that `load_dcop(self.dcop_str)` raises `DcopInvalidFormatError`.

### [`test_default_global_hosting_costs`](test_dcop_serialization.py#L736)

- Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n            a2:\n              capacity: 100\n            a3:\n              capacity: 100\n        hosting_costs: \n            default: 5\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

Checks that `dcop.agent('a1').hosting_cost('foo')` equals `5`, `dcop.agent('a2').hosting_cost('bar')` equals `5`, and `dcop.agent('a3').hosting_cost('foo')` equals `5`.

### [`test_default_agt_hosting_costs`](test_dcop_serialization.py#L754)

- Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n            a2:\n              capacity: 100\n            a3:\n              capacity: 100\n        hosting_costs: \n            default: 5\n            a1: \n              default: 3\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

The test checks the following.

- `dcop.agent('a1').hosting_cost('foo')` equals `3`.
- `dcop.agent('a1').hosting_cost('bar')` equals `3`.
- `dcop.agent('a2').hosting_cost('bar')` equals `5`.
- `dcop.agent('a3').hosting_cost('foo')` equals `5`.

### [`test_comp_agt_hosting_costs`](test_dcop_serialization.py#L775)

- Calls `self.dcop_str += '\n        agents:\n            a1:\n              capacity: 100\n            a2:\n              capacity: 100\n            a3:\n              capacity: 100\n        hosting_costs: \n            default: 5\n            a1: \n              default: 3\n              computations:\n                foo: 7\n        '`.
- Captures `load_dcop(self.dcop_str)` in `dcop`.

The test checks the following.

- `dcop.agent('a1').hosting_cost('foo')` equals `7`.
- `dcop.agent('a1').hosting_cost('bar')` equals `3`.
- `dcop.agent('a2').hosting_cost('bar')` equals `5`.
- `dcop.agent('a3').hosting_cost('foo')` equals `5`.

## `TestLoadDistributionHintsMustHost`

### [`test_no_dist_hint`](test_dcop_serialization.py#L831)

Captures `load_dcop(self.dcop_str)` in `dcop`.

Checks that `dcop.dist_hints` is `None`.

### [`test_must_host`](test_dcop_serialization.py#L835)

Calls `self.dcop_str += '\n        distribution_hints:\n            must_host:\n              a1: [v1]\n        '`, captures `load_dcop(self.dcop_str)` in `dcop`, and sets `hints` from `dcop.dist_hints`.

Checks that `hints` is a non-`None` value and `hints.must_host('a1')` contains `'v1'`.

### [`test_must_host_several`](test_dcop_serialization.py#L847)

Calls `self.dcop_str += '\n        distribution_hints:\n            must_host:\n              a1: [v1, c1]\n        '`, captures `load_dcop(self.dcop_str)` in `dcop`, and sets `hints` from `dcop.dist_hints`.

Checks that `hints` is a non-`None` value, `hints.must_host('a1')` contains `'v1'`, and `hints.must_host('a1')` contains `'c1'`.

### [`test_must_host_returns_empty`](test_dcop_serialization.py#L860)

Calls `self.dcop_str += '\n        distribution_hints:\n            must_host:\n              a1: [v1]\n        '`, captures `load_dcop(self.dcop_str)` in `dcop`, and sets `hints` from `dcop.dist_hints`.

Checks that `hints` is a non-`None` value and the length of `hints.must_host('a5')` equals `0`.

### [`test_raises_on_invalid_agent_in_must_host`](test_dcop_serialization.py#L872)

Calls `self.dcop_str += '\n        distribution_hints:\n            must_host:\n              a10: [v1]\n        '`.

Checks that `load_dcop(self.dcop_str)` raises `ValueError`.

### [`test_raises_on_invalid_var_in_must_host`](test_dcop_serialization.py#L880)

Calls `self.dcop_str += '\n        distribution_hints:\n            must_host:\n              a1: [f1]\n        '`.

Checks that `load_dcop(self.dcop_str)` raises `ValueError`.

## `TestLoadDistributionHintsHostWith`

### [`test_no_hints`](test_dcop_serialization.py#L921)

Captures `load_dcop(self.dcop_str)` in `dcop` and sets `hints` from `dcop.dist_hints`.

Checks that `hints` is `None`.

### [`test_host_with`](test_dcop_serialization.py#L927)

Calls `self.dcop_str += '\n        distribution_hints:\n            host_with:\n              v1: [c1]\n        '`, captures `load_dcop(self.dcop_str)` in `dcop`, and sets `hints` from `dcop.dist_hints`.

Checks that `hints.host_with('v1')` contains `'c1'` and `hints.host_with('c1')` contains `'v1'`.

### [`test_host_with_several`](test_dcop_serialization.py#L939)

Calls `self.dcop_str += '\n        distribution_hints:\n            host_with:\n              v1: [c1, v2]\n        '`, captures `load_dcop(self.dcop_str)` in `dcop`, and sets `hints` from `dcop.dist_hints`.

The test checks the following.

- `hints.host_with('v1')` contains `'c1'`.
- `hints.host_with('v2')` contains `'c1'`.
- `hints.host_with('c1')` contains `'v1'`.
- `hints.host_with('v2')` contains `'v1'`.
- `hints.host_with('v1')` contains `'v2'`.
- `hints.host_with('c1')` contains `'v2'`.

## Standalone tests

### [`test_load_scenario`](test_dcop_serialization.py#L956)

Captures `load_scenario(s)` in `scenario`.

The test checks the following.

- The length of `scenario.events` equals `4`.
- `scenario.events[0].is_delay` evaluates to true.
- The length of `scenario.events[1].actions` equals `2`.
- The type of `scenario.events[3].actions[1]` equals `'remove_agent'`.
- The `'agent'` entry in `scenario.events[3].actions[0].args` equals `'a026'`.

### [`test_yaml_scenario_one_event`](test_dcop_serialization.py#L988)

- Sets `events` to `[DcopEvent('1', actions=[EventAction('remove_agent', agent='a01')])]`.
- Creates `scenario` with `Scenario(events)`.
- Captures `yaml_scenario(scenario)` in `scenario_str`.
- Captures `load_scenario(scenario_str)` in `obtained`.

Checks that the length of `obtained.events` equals `1` and the length of `obtained.events[0].actions` equals `1`.

### [`test_yaml_scenario_one_event_two_actions`](test_dcop_serialization.py#L1000)

- Sets `events` to `[DcopEvent('1', actions=[EventAction('remove_agent', agent='a01'), EventAction('remove_agent', agent='a05')])]`.
- Creates `scenario` with `Scenario(events)`.
- Captures `yaml_scenario(scenario)` in `scenario_str`.
- Captures `load_scenario(scenario_str)` in `obtained`.

The test checks the following.

- The length of `obtained.events` equals `1`.
- The length of `obtained.events[0].actions` equals `2`.
- The type of `obtained.events[0].actions[1]` equals `'remove_agent'`.
- The `'agent'` entry in `obtained.events[0].actions[1].args` equals `'a05'`.

### [`test_yaml_scenario_two_events`](test_dcop_serialization.py#L1022)

- Sets `events` to `[DcopEvent('1', actions=[EventAction('remove_agent', agent='a01'), EventAction('remove_agent', agent='a05')]), DcopEvent('2', delay=30)]`.
- Creates `scenario` with `Scenario(events)`.
- Captures `yaml_scenario(scenario)` in `scenario_str`.
- Captures `load_scenario(scenario_str)` in `obtained`.

Checks that the length of `obtained.events` equals `2`, `obtained.events[1].is_delay` evaluates to true, and `obtained.events[0].is_delay` evaluates to false.
