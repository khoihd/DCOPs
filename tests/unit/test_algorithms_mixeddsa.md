# MixedDSA computations

Checks move selection when a DCOP contains both hard and soft constraints, along with initialization and stopping. [test_algorithms_mixeddsa.py](test_algorithms_mixeddsa.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_mixeddsa.py`.

## Tests

### [`test_build_computation_default_params`](test_algorithms_mixeddsa.py#L50)

Creates `variable` with `Variable('v1', [0, 1, 2])`, captures `_comp_def(variable, [])` in `comp_def`, and captures `mixeddsa.build_computation(comp_def)` in `computation`.

The test checks the following.

- `computation` is an instance of `MixedDsaComputation`.
- `computation.mode` equals `'min'`.
- `computation.variant` equals `'B'`.
- `computation.proba_hard` equals `0.7`.
- `computation.proba_soft` equals `0.5`.
- `computation.stop_cycle` equals `0`.

### [`test_computation_init_classifies_hard_and_soft_constraints`](test_algorithms_mixeddsa.py#L64)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `v2` with `Variable('v2', [0, 1])`.
- Creates `computation` with `MixedDsaComputation(v1, [soft, hard], variant='C', proba_hard=0.2, proba_soft=0.3, stop_cycle=4, comp_def=_comp_def(v1, [soft, hard]))`.

The test checks the following.

- The name of `computation` equals `'v1'`.
- `computation.neighbors` equals `['v2']`.
- `computation.variant` equals `'C'`.
- `computation.proba_hard` equals `0.2`.
- `computation.proba_soft` equals `0.3`.
- `computation.stop_cycle` equals `4`.
- `computation.soft_constraints` equals `[soft]`.
- `computation.hard_constraints` equals `[hard]`.
- The neighbor-value mapping of `computation` equals an empty mapping.

### [`test_communication_load_uses_constant_message_size`](test_algorithms_mixeddsa.py#L97)

Creates `variable` with `Variable('v1', [0, 1])` and creates `node` with `VariableComputationNode(variable, [])`.

Checks that `mixeddsa.communication_load(node, 'v2')` equals `mixeddsa.UNIT_SIZE + mixeddsa.HEADER_SIZE`.

### [`test_mixed_dsa_message_properties`](test_algorithms_mixeddsa.py#L106)

Creates `message` with `MixedDsaMessage(3)`.

The test checks the following.

- The type of `message` equals `'mixed_dsa_value'`.
- `message.value` equals `3`.
- The size of `message` equals `1`.
- `str(message)` equals `'MixedDsaMessage(3)'`.
- `repr(message)` equals `'MixedDsaMessage(3)'`.
- `message` equals `MixedDsaMessage(3)`.
- `message` differs from `MixedDsaMessage(4)`.
- `message` differs from `object()`.

### [`test_memory_footprint_estimate_uses_exact_variable_names`](test_algorithms_mixeddsa.py#L119)

Creates `v1` with `Variable('v1', [0, 1])`, creates `v10` with `Variable('v10', [0, 1])`, and creates `v10_node` with `VariableComputationNode(v10, [c1])`.

Checks that `set(v10_node.neighbors)` equals `{'v1'}` and `mixeddsa.memory_footprint_estimate(v10_node)` equals `mixeddsa.UNIT_SIZE`.

### [`test_compute_dcop_cost_keeps_hard_violations_out_of_cost`](test_algorithms_mixeddsa.py#L133)

- Creates `v1` with `VariableWithCostDict('v1', [0, 1], {0: 2, 1: 3})`.
- Creates `v2` with `Variable('v2', [0, 1])`.
- Creates `computation` with `MixedDsaComputation(v1, [soft, hard], comp_def=_comp_def(v1, [soft, hard]))`.
- Captures `computation._compute_dcop_cost({'v1': 0, 'v2': 0})` in `(cost, violated)`.

Checks that `cost` equals `2` and `violated` equals `[hard]`.

Captures `computation._compute_dcop_cost({'v1': 1, 'v2': 0})` in `(cost, violated)`.
Checks that `cost` equals `4` and `violated` equals an empty list.

### [`test_compute_dcop_cost_detects_negative_infinity_hard_violation_in_max_mode`](test_algorithms_mixeddsa.py#L158)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `v2` with `Variable('v2', [0, 1])`.
- Creates `computation` with `MixedDsaComputation(v1, [soft, hard], mode='max', comp_def=_comp_def(v1, [soft, hard], mode='max'))`.
- Captures `computation._compute_dcop_cost({'v1': 1, 'v2': 1})` in `(cost, violated)`.

Checks that `cost` equals `2`, `violated` equals `[hard]`, and `computation._eff_cost(cost, len(violated))` equals `-mixeddsa.INFINITY`.

Captures `computation._compute_dcop_cost({'v1': 1, 'v2': 0})` in `(cost, violated)`.
Checks that `cost` equals `1` and `violated` equals an empty list.

### [`test_exists_violated_soft_constraint_supports_matrix_relation`](test_algorithms_mixeddsa.py#L187)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `v2` with `Variable('v2', [0, 1])`.
- Creates `soft` with `NAryMatrixRelation([v1, v2], np.array([[0, 3], [2, 0]]), name='soft_matrix')`.
- Creates `computation` with `MixedDsaComputation(v1, [soft], comp_def=_comp_def(v1, [soft]))`.

Checks that `computation.exists_violated_soft_constraint({'v1': 1, 'v2': 0})` evaluates to true and `computation.exists_violated_soft_constraint({'v1': 1, 'v2': 1})` evaluates to false.

### [`test_compute_best_value_uses_isolated_variable_cost`](test_algorithms_mixeddsa.py#L199)

- Creates `variable` with `VariableWithCostDict('v1', [0, 1, 2], {0: 5, 1: 0, 2: 4})`.
- Creates `computation` with `MixedDsaComputation(variable, [], comp_def=_comp_def(variable, []))`.
- Captures `computation._compute_best_value()` in `(nb_violated, cost, values)`.

Checks that `nb_violated` equals `0`, `cost` equals `0`, and `values` equals `[1]`.

### [`test_on_start_without_neighbors_selects_best_value_and_stops`](test_algorithms_mixeddsa.py#L212)

Creates `variable` with `VariableWithCostDict('v1', [0, 1, 2], {0: 5, 1: 0, 2: 4})`, creates `computation` with `MixedDsaComputation(variable, [], comp_def=_comp_def(variable, []))`, and calls `computation.on_start()`.

The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.

### [`test_compute_best_value_prefers_fewer_hard_violations_before_soft_cost`](test_algorithms_mixeddsa.py#L228)

- Creates `v2` with `Variable('v2', [0])`.
- Creates `computation` with `MixedDsaComputation(v1, [soft, hard], comp_def=_comp_def(v1, [soft, hard]))`.
- Sets `computation._neighbors_values` to `{'v2': 0}`.
- Captures `computation._compute_best_value()` in `(nb_violated, cost, values)`.

Checks that `nb_violated` equals `0`, `cost` equals `10`, and `values` equals `[1]`.

### [`test_on_start_sends_initial_value_to_neighbors`](test_algorithms_mixeddsa.py#L252)

Creates `v1` with `Variable('v1', [0, 1], initial_value=1)`, creates `v2` with `Variable('v2', [0, 1])`, creates `computation` with `MixedDsaComputation(v1, [soft], comp_def=_comp_def(v1, [soft]))`, and calls `computation.start()`.

Checks that the selected value of `computation` equals `1`, `computation.cycle_count` equals `1`, and `message_sender` is called exactly once with `'v1', 'v2', MixedDsaMessage(1), None, None`.

### [`test_send_value_stops_at_stop_cycle_without_posting`](test_algorithms_mixeddsa.py#L275)

- Creates `computation` with `MixedDsaComputation(v1, [soft], stop_cycle=1, comp_def=_comp_def(v1, [soft], params={'stop_cycle': 1}))`.
- Calls `computation.value_selection(0, 0)`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation._send_value()`.

The test checks the following.

- `computation.cycle_count` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `message_sender` receives no calls.

### [`test_variant_a_does_not_make_equal_cost_hard_sideway_move`](test_algorithms_mixeddsa.py#L303)

- Creates `computation` with `MixedDsaComputation(v1, [hard], variant='A', proba_hard=1, comp_def=_comp_def(v1, [hard], params={'variant': 'A', 'proba_hard': 1}))`.
- Calls `computation.value_selection(0, mixeddsa.INFINITY)`.
- Sets `computation._neighbors_values['v2']` to `0`.
- Calls `computation._on_neighbors_values()`.

Checks that the selected value of `computation` equals `0`.

### [`test_variant_c_can_make_equal_cost_sideway_move_without_violation`](test_algorithms_mixeddsa.py#L330)

- Creates `computation` with `MixedDsaComputation(v1, [soft], variant='C', proba_hard=1, proba_soft=1, comp_def=_comp_def(v1, [soft], params={'variant': 'C', 'proba_hard': 1, 'proba_soft': 1}))`.
- Calls `computation.value_selection(0, 0)`.
- Sets `computation._neighbors_values['v2']` to `0`.
- Calls `computation._on_neighbors_values()`.

Checks that the selected value of `computation` equals `1`.

### [`test_value_message_full_cycle_processes_postponed_messages`](test_algorithms_mixeddsa.py#L362)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Creates `computation` with `MixedDsaComputation(v1, [soft], proba_soft=1, comp_def=_comp_def(v1, [soft], params={'proba_soft': 1}))`.
- Calls `computation.value_selection(0, 1)`.
- Calls `computation._on_value_msg('v2', MixedDsaMessage(0), None)`.

The test checks the following.

- The selected value of `computation` equals `0`.
- The current cost of `computation` equals `0`.
- The neighbor-value mapping of `computation` equals an empty mapping.
- `message_sender` receives `[call('v1', 'v2', MixedDsaMessage(1), None, None), call('v1', 'v2', MixedDsaMessage(0), None, None)]` in that order.
