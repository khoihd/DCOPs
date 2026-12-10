# DSA computations

Covers value messages, neighborhood cost evaluation, and variant-specific move and cycle behavior. [test_algorithms_dsa.py](test_algorithms_dsa.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_dsa.py`.

## Tests

### [`test_communication_load`](test_algorithms_dsa.py#L43)

Creates `v` with `Variable('v1', list(range(10)))`, creates `var_node` with `VariableComputationNode(v, [])`, and sets `expected` from `dsa.UNIT_SIZE + dsa.HEADER_SIZE`.

Checks that `dsa.communication_load(var_node, 'f1')` equals `expected` and `dsa.communication_load(var_node, 'another_neighbor')` equals `expected`.

### [`test_memory_footprint_estimate_one_constraint`](test_algorithms_dsa.py#L51)

- Creates `v2` with `Variable('v2', list(range(10)))`.
- Creates `v3` with `Variable('v3', list(range(10)))`.
- Captures `constraint_from_str('c1', ' v1 + v2 == v3', [v1, v2, v3])` in `c1`.
- Creates `v1_node` with `VariableComputationNode(v1, [c1])`.

Checks that `set(v1_node.neighbors)` equals `{'v2', 'v3'}` and `dsa.memory_footprint_estimate(v1_node)` equals `dsa.UNIT_SIZE * 2`.

### [`test_memory_footprint_estimate_two_constraints`](test_algorithms_dsa.py#L63)

Creates `v2` with `Variable('v2', list(range(10)))`, creates `v3` with `Variable('v3', list(range(10)))`, creates `v4` with `Variable('v4', list(range(10)))`, and creates `v1_node` with `VariableComputationNode(v1, [c1, c2, c3])`.

Checks that `set(v1_node.neighbors)` equals `{'v2', 'v3', 'v4'}` and `dsa.memory_footprint_estimate(v1_node)` equals `dsa.UNIT_SIZE * 3`.

### [`test_memory_footprint_estimate_uses_exact_variable_names`](test_algorithms_dsa.py#L78)

- Creates `v1` with `Variable('v1', list(range(10)))`.
- Creates `v10` with `Variable('v10', list(range(10)))`.
- Captures `constraint_from_str('c1', ' v1 == v10', [v1, v10])` in `c1`.
- Creates `v10_node` with `VariableComputationNode(v10, [c1])`.

Checks that `set(v10_node.neighbors)` equals `{'v1'}` and `dsa.memory_footprint_estimate(v10_node)` equals `dsa.UNIT_SIZE`.

### [`test_footprint_on_computation_object`](test_algorithms_dsa.py#L88)

Captures `relation_from_str('c1', '0 if v1 == v2 else  1', [v1, v2])` in `c1`, creates `c` with `DsaComputation(comp_def)`, replaces `dsa.UNIT_SIZE` with `1`, and captures `c.footprint()` in `footprint`.

Checks that `footprint` equals `1`.

### [`test_build_computation_default_params`](test_algorithms_dsa.py#L105)

- Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])`.
- Creates `n1` with `VariableComputationNode(v1, [])`.
- Creates `comp_def` with `ComputationDef(n1, AlgorithmDef.build_with_default_param('dsa'))`.
- Creates `c` with `DsaComputation(comp_def)`.

The test checks the following.

- `c.mode` equals `'min'`.
- `c.variant` equals `'B'`.
- `c.stop_cycle` equals `0`.
- `c.probability` equals `0.7`.
- `c.constraints` equals an empty list.
- `c.current_cycle` equals an empty mapping.
- `c.next_cycle` equals an empty mapping.
- `c.best_constraints_costs` equals an empty mapping.

### [`test_build_computation_max_mode`](test_algorithms_dsa.py#L121)

- Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])`.
- Creates `n1` with `VariableComputationNode(v1, [])`.
- Creates `comp_def` with `ComputationDef(n1, AlgorithmDef.build_with_default_param('dsa', mode='max'))`.
- Creates `c` with `DsaComputation(comp_def)`.

The test checks the following.

- `c.mode` equals `'max'`.
- `c.variant` equals `'B'`.
- `c.stop_cycle` equals `0`.
- `c.probability` equals `0.7`.

### [`test_build_computation_with_params`](test_algorithms_dsa.py#L133)

- Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])`.
- Creates `n1` with `VariableComputationNode(v1, [])`.
- Creates `comp_def` with `ComputationDef(n1, AlgorithmDef.build_with_default_param('dsa', mode='max', params={'variant': 'C', 'stop_cycle': 10, 'probability': 0.5}))`.
- Creates `c` with `DsaComputation(comp_def)`.

The test checks the following.

- `c.mode` equals `'max'`.
- `c.variant` equals `'C'`.
- `c.stop_cycle` equals `10`.
- `c.probability` equals `0.5`.
- `c.constraints` equals an empty list.

### [`test_build_computation_factory`](test_algorithms_dsa.py#L148)

- Creates `v1` with `Variable('v1', [0, 1, 2])`.
- Creates `n1` with `VariableComputationNode(v1, [])`.
- Creates `comp_def` with `ComputationDef(n1, AlgorithmDef.build_with_default_param('dsa'))`.
- Captures `dsa.build_computation(comp_def)` in `computation`.

Checks that `computation` is an instance of `DsaComputation` and `computation.variable` equals `v1`.

### [`test_build_computation_with_arity_probability`](test_algorithms_dsa.py#L160)

- Captures `constraint_from_str('c1', ' v1 + v2 == v3', [v1, v2, v3])` in `c1`.
- Creates `n1` with `VariableComputationNode(v1, [c1])`.
- Creates `comp_def` with `ComputationDef(n1, AlgorithmDef.build_with_default_param('dsa', params={'p_mode': 'arity'}))`.
- Creates `computation` with `DsaComputation(comp_def)`.

Checks that `computation.probability` equals `0.6`.

### [`test_1_unary_constraint_means_no_neighbors`](test_algorithms_dsa.py#L175)

- Creates `c1` with `UnaryFunctionRelation('c1', variable, lambda x: abs(x - 2))`.
- Creates `node` with `VariableComputationNode(variable, [c1])`.
- Creates `comp_def` with `ComputationDef(node, AlgorithmDef.build_with_default_param('dsa'))`.
- Creates `computation` with `DsaComputation(comp_def=comp_def)`.

Checks that `computation.neighbors` equals an empty list and `computation.constraints` equals `[c1]`.

### [`test_2_unary_constraint_means_no_neighbors`](test_algorithms_dsa.py#L188)

- Creates `c1` with `UnaryFunctionRelation('c1', variable, lambda x: abs(x - 3))`.
- Creates `c2` with `UnaryFunctionRelation('c1', variable, lambda x: abs(x - 1) * 2)`.
- Creates `comp_def` with `ComputationDef(node, AlgorithmDef.build_with_default_param('dsa'))`.
- Creates `computation` with `DsaComputation(comp_def=comp_def)`.

Checks that `computation.neighbors` equals an empty list and `computation.constraints` equals `[c1, c2]`.

### [`test_one_binary_constraint_one_neighbors`](test_algorithms_dsa.py#L202)

- Creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`.
- Creates `node` with `VariableComputationNode(v1, [c1])`.
- Creates `comp_def` with `ComputationDef(node, AlgorithmDef.build_with_default_param('dsa'))`.
- Creates `computation` with `DsaComputation(comp_def=comp_def)`.

Checks that `set(computation.neighbors)` equals `{'v2'}` and `computation.constraints` equals `[c1]`.

### [`test_2_binary_constraint_one_neighbors`](test_algorithms_dsa.py#L219)

- Creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`.
- Creates `node` with `VariableComputationNode(v1, [c1, c2])`.
- Creates `comp_def` with `ComputationDef(node, AlgorithmDef.build_with_default_param('dsa'))`.
- Creates `computation` with `DsaComputation(comp_def=comp_def)`.

Checks that `set(computation.neighbors)` equals `{'v2'}` and `computation.constraints` equals `[c1, c2]`.

### [`test_3ary_constraint_2_neighbors`](test_algorithms_dsa.py#L240)

- Creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`.
- Creates `v3` with `Variable('v3', [0, 1, 2, 3, 4])`.
- Creates `comp_def` with `ComputationDef(node, AlgorithmDef.build_with_default_param('dsa'))`.
- Creates `computation` with `DsaComputation(comp_def=comp_def)`.

Checks that `set(computation.neighbors)` equals `{'v2', 'v3'}` and `computation.constraints` equals `[c1]`.

### [`test_dsa_message_properties`](test_algorithms_dsa.py#L258)

Creates `message` with `DsaMessage(3)`.

The test checks the following.

- The type of `message` equals `'dsa_value'`.
- `message.value` equals `3`.
- The size of `message` equals `1`.
- `str(message)` equals `'DsaMessage(3)'`.
- `repr(message)` equals `'DsaMessage(3)'`.
- `message` equals `DsaMessage(3)`.
- `message` differs from `DsaMessage(4)`.
- `message` differs from `object()`.

### [`test_select_and_send_random_value_when_starting`](test_algorithms_dsa.py#L273)

Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])`, creates `computation` with `DsaComputation(comp_def=comp_def)`, sets `computation.message_sender` from `message_sender`, and calls `computation.start()`.
Checks that `v1.domain` contains the selected value of `computation`.

Creates `expected_message` with `DsaMessage(computation.current_value)`.
Checks that the call count of `message_sender` equals `2` and `message_sender` receives `[call('v1', 'v2', expected_message, None, None), call('v1', 'v3', expected_message, None, None)]` in any order.

### [`test_on_start_without_neighbors_selects_optimal_value_and_stops`](test_algorithms_dsa.py#L306)

- Creates `variable` with `VariableWithCostFunc('v1', [0, 1, 2], lambda value: abs(value - 2))`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(variable, []), AlgorithmDef.build_with_default_param('dsa')))`.
- Calls `computation.on_start()`.

The test checks the following.

- The selected value of `computation` equals `2`.
- The current cost of `computation` equals `0`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.

### [`test_value_message_is_ignored_before_start`](test_algorithms_dsa.py#L324)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Captures `constraint_from_str('c1', ' v1 == v2', [v1, v2])` in `c1`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, [c1]), AlgorithmDef.build_with_default_param('dsa')))`.
- Calls `computation._on_value_msg('v2', DsaMessage(1), None)`.

Checks that `computation.current_cycle` equals an empty mapping and `computation.next_cycle` equals an empty mapping.

### [`test_value_message_routes_current_and_next_cycle`](test_algorithms_dsa.py#L339)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, [c1]), AlgorithmDef.build_with_default_param('dsa')))`.
- Calls `computation._on_value_msg('v2', DsaMessage(1), None)`.
- Calls `computation._on_value_msg('v2', DsaMessage(0), None)`.

Checks that `computation.current_cycle` equals `{'v2': 1}`, `computation.next_cycle` equals `{'v2': 0}`, and `computation.evaluate_cycle` is called exactly once with no arguments.

### [`test_evaluate_cycle_changes_value_rotates_cycles_and_posts`](test_algorithms_dsa.py#L358)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, [c1]), AlgorithmDef.build_with_default_param('dsa', params={'variant': 'A', 'probability': 1.0})))`.
- Calls `computation.value_selection(0)`.
- Calls `computation.evaluate_cycle()`.

The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- `computation.cycle_count` equals `1`.
- `computation.current_cycle` equals `{'v2': 0}`.
- `computation.next_cycle` equals an empty mapping.
- `computation.message_sender` is called exactly once with `'v1', 'v2', DsaMessage(1), None, None`.

### [`test_evaluate_cycle_stops_at_stop_cycle_without_posting`](test_algorithms_dsa.py#L383)

- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, [c1]), AlgorithmDef.build_with_default_param('dsa', params={'variant': 'A', 'probability': 1.0, 'stop_cycle': 1})))`.
- Calls `computation.value_selection(0)`.
- Sets `computation.current_cycle` to `{'v2': 1}`.
- Calls `computation.evaluate_cycle()`.

The test checks the following.

- `computation.cycle_count` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `computation.message_sender` receives no calls.

### [`test_variant_a_only_changes_on_positive_delta`](test_algorithms_dsa.py#L407)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('dsa', params={'variant': 'A'})))`.
- Calls `computation.variant_a(0, 1, [1])`.
- Calls `computation.variant_a(2, 3, [0])`.

Checks that `computation.probabilistic_change` is called exactly once with `3, [0]`.

### [`test_variant_b_equal_cost_changes_when_constraint_is_violated`](test_algorithms_dsa.py#L422)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('dsa', params={'variant': 'B'})))`.
- Calls `computation.value_selection(1)`.
- Calls `computation.variant_b(0, 5, [0, 1])`.

Checks that `computation.exists_violated_constraint` is called exactly once with no arguments and `computation.probabilistic_change` is called exactly once with `5, [0]`.

### [`test_variant_b_equal_cost_stays_when_no_constraint_is_violated`](test_algorithms_dsa.py#L439)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('dsa', params={'variant': 'B'})))`.
- Calls `computation.variant_b(0, 5, [0, 1])`.

Checks that `computation.exists_violated_constraint` is called exactly once with no arguments and `computation.probabilistic_change` receives no calls.

### [`test_variant_c_equal_cost_attempts_sideways_move`](test_algorithms_dsa.py#L455)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('dsa', params={'variant': 'C'})))`.
- Calls `computation.value_selection(1)`.
- Calls `computation.variant_c(0, 5, [0, 1])`.

Checks that `computation.probabilistic_change` is called exactly once with `5, [0]`.

### [`test_probabilistic_change_respects_threshold`](test_algorithms_dsa.py#L470)

- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, []), AlgorithmDef.build_with_default_param('dsa', params={'probability': 0.5})))`.
- Makes `dsa.random.choice` return `values[-1]`.
- Makes `dsa.random.random` return `0.4`.
- Calls `computation.probabilistic_change(12, [1, 2])`.

Checks that the selected value of `computation` equals `2` and the current cost of `computation` equals `12`.

Calls `computation.value_selection(0, 0)`, makes `dsa.random.random` return `0.6`, and calls `computation.probabilistic_change(12, [1, 2])`.
Checks that the selected value of `computation` equals `0` and the current cost of `computation` equals `0`.

### [`test_exists_violated_constraint_uses_current_value_when_missing`](test_algorithms_dsa.py#L494)

- Captures `constraint_from_str('c1', '0 if v1 == v2 else 1', [v1, v2])` in `c1`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(v1, [c1]), AlgorithmDef.build_with_default_param('dsa', params={'variant': 'B'})))`.
- Sets `computation.current_cycle` to `{'v2': 1}`.
- Calls `computation.value_selection(1)`.

Checks that `computation.exists_violated_constraint()` evaluates to false.

Calls `computation.value_selection(0)`.
Checks that `computation.exists_violated_constraint()` evaluates to true.

### [`test_str_dsa_class`](test_algorithms_dsa.py#L516)

- Creates `variable` with `Variable('a', [0, 1, 2, 3, 4])`.
- Creates `c1` with `UnaryFunctionRelation('c1', variable, lambda x: abs(x - 2))`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(variable, [c1]), AlgorithmDef.build_with_default_param('dsa')))`.

Checks that `str(computation)` equals `'dsa.DsaComputation(a)'`.

### [`test_repr_dsa_class`](test_algorithms_dsa.py#L527)

- Creates `variable` with `Variable('a', [0, 1, 2, 3, 4])`.
- Creates `c1` with `UnaryFunctionRelation('c1', variable, lambda x: abs(x - 2))`.
- Creates `computation` with `DsaComputation(ComputationDef(VariableComputationNode(variable, [c1]), AlgorithmDef.build_with_default_param('dsa')))`.

Checks that `repr(computation)` equals `'dsa.DsaComputation(a)'`.
