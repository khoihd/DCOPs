# GDBA computations

Covers local improvements, violation penalties, mode combinations, and how computations break gain ties. [test_algorithms_gdba.py](test_algorithms_gdba.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_gdba.py`.

## `TestGdbaInfrastructure`

### [`test_memory_footprint_estimate_one_constraint`](test_algorithms_gdba.py#L68)

Creates `v2` with `Variable('v2', [0, 1])`, creates `v3` with `Variable('v3', [0, 1])`, captures `constraint_from_str('c1', ' v1 + v2 == v3', [v1, v2, v3])` in `c1`, and creates `v1_node` with `VariableComputationNode(v1, [c1])`.

Checks that `gdba.memory_footprint_estimate(v1_node)` equals `gdba.UNIT_SIZE * 2`.

### [`test_memory_footprint_estimate_uses_exact_variable_names`](test_algorithms_gdba.py#L77)

Creates `v1` with `Variable('v1', [0, 1])`, creates `v10` with `Variable('v10', [0, 1])`, captures `constraint_from_str('c1', ' v1 == v10', [v1, v10])` in `c1`, and creates `v10_node` with `VariableComputationNode(v10, [c1])`.

Checks that `set(v10_node.neighbors)` equals `{'v1'}` and `gdba.memory_footprint_estimate(v10_node)` equals `gdba.UNIT_SIZE`.

## `GdbaAlgoTest`

### [`test_init_from_constraints_as_functions`](test_algorithms_gdba.py#L88)

Captures `list(range(3))` in `domain`, creates `g` with `GdbaComputation(x1, [phi], comp_def=MagicMock())`, captures `NAryMatrixRelation.from_func_relation(phi)` in `m`, and sets `(c_mat, mini, maxi)` from `g.__constraints__[0]`.

Checks that `c_mat` equals `m`, `mini` equals `0`, and `maxi` equals `4`.

### [`test_init_from_constraints_as_matrices`](test_algorithms_gdba.py#L105)

Captures `list(range(2))` in `domain`, captures `numpy.array([[1, 0], [0, 1]])` in `m`, creates `mat` with `NAryMatrixRelation([x1, x2], m)`, and sets `(c_mat, mini, maxi)` from `g.__constraints__[0]`.

Checks that `mat._m` and `m` have identical entries, `mini` equals `0`, and `maxi` equals `1`.

## `TestsCostComputation`

### [`test_compute_eval_binary`](test_algorithms_gdba.py#L122)

- Sets `g._neighbors_values['x2']` to `0`.
- Captures `g.compute_eval_value(0)` in `(eval0, _)`.
- Captures `g.compute_eval_value(1)` in `(eval1, _)`.
- Captures `g.compute_eval_value(1, collect_violated=False)` in `(eval1_no_violations, violations)`.

The test checks the following.

- `eval0` equals `1`.
- `eval1` equals `0`.
- `eval1_no_violations` equals `0`.
- `violations` is `None`.

### [`test_compute_eval_3_ary`](test_algorithms_gdba.py#L146)

Sets `g._neighbors_values['x3']` to `1`, captures `g.compute_eval_value(0)` in `(eval0, _)`, captures `g.compute_eval_value(1)` in `(eval1, _)`, and captures `g.compute_eval_value(2)` in `(eval2, _)`.

Checks that `eval0` equals `1`, `eval1` equals `1`, and `eval2` equals `0`.

### [`test_min_compute_best_for_binary_constraint`](test_algorithms_gdba.py#L170)

Captures `list(range(2))` in `domain`, creates `g` with `GdbaComputation(x1, [phi], comp_def=MagicMock())`, sets `g._neighbors_values['x2']` to `0`, and captures `g._compute_best_improvement()` in `(bests, best)`.

Checks that `best` equals `0` and `bests` equals `[1]`.

### [`test_max_compute_best_for_binary_constraint`](test_algorithms_gdba.py#L188)

Captures `list(range(2))` in `domain`, creates `g` with `GdbaComputation(x1, [phi], mode='max', comp_def=MagicMock())`, sets `g._neighbors_values['x2']` to `1`, and captures `g._compute_best_improvement()` in `(bests, best)`.

Checks that `best` equals `1` and `bests` equals `[1]`.

### [`test_min_compute_best_for_3_ary_constraint`](test_algorithms_gdba.py#L206)

Captures `list(range(3))` in `domain`, sets `g._neighbors_values['x2']` to `0`, sets `g._neighbors_values['x3']` to `0`, and captures `g._compute_best_improvement()` in `(bests, best)`.

Checks that `best` equals `0` and `bests` equals `[1, 2]`.

### [`test_eff_cost_A_unary`](test_algorithms_gdba.py#L226)

Creates `g` with `GdbaComputation(x1, [phi], comp_def=MagicMock())`, sets `g.__value__` to `0`, captures `frozenset({'x1': 0}.items())` in `asgt`, and sets `g.__constraints_modifiers__[c][asgt]` to `5`.

Checks that `g._eff_cost(c, 0)` equals `5`, `g._eff_cost(c, 1)` equals `1`, and `g._eff_cost(c, 2)` equals `2`.

### [`test_eff_cost_A_n_ary`](test_algorithms_gdba.py#L244)

Creates `g` with `GdbaComputation(x1, [phi], comp_def=MagicMock())`, sets `g._neighbors_values['x3']` to `2`, captures `frozenset({'x1': 0, 'x2': 1, 'x3': 2}.items())` in `asgt`, and sets `g.__constraints_modifiers__[c][asgt]` to `5`.

Checks that `g._eff_cost(c, 0)` equals `5`, `g._eff_cost(c, 1)` equals `2`, and `g._eff_cost(c, 2)` equals `1`.

### [`test_eff_cost_M_unary`](test_algorithms_gdba.py#L269)

Captures `list(range(3))` in `domain`, creates `g` with `GdbaComputation(x1, [phi], modifier='M', comp_def=MagicMock())`, captures `frozenset({'x1': 0}.items())` in `asgt`, and sets `g.__constraints_modifiers__[c][asgt]` to `5`.

Checks that `g._eff_cost(c, 0)` equals `0`, `g._eff_cost(c, 1)` equals `1`, and `g._eff_cost(c, 2)` equals `2`.

### [`test_eff_cost_M_n_ary`](test_algorithms_gdba.py#L286)

- Creates `g` with `GdbaComputation(x1, [phi], modifier='M', comp_def=MagicMock())`.
- Captures `frozenset({'x1': 1, 'x2': 1, 'x3': 2}.items())` in `asgt2`.
- Sets `g.__constraints_modifiers__[c][asgt]` to `5`.
- Sets `g.__constraints_modifiers__[c][asgt2]` to `5`.

Checks that `g._eff_cost(c, 0)` equals `0`, `g._eff_cost(c, 1)` equals `10`, and `g._eff_cost(c, 2)` equals `1`.

## `TestIncreaseCost`

### [`test_increase_E`](test_algorithms_gdba.py#L386)

Creates `g` with `GdbaComputation(x1, [phi], comp_def=MagicMock())`, sets `g._neighbors_values['x3']` to `2`, calls `g._increase_cost(c)`, and captures `frozenset(asgt.items())` in `modifier`.

Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

### [`test_increase_C_updates_local_column`](test_algorithms_gdba.py#L410)

Captures `list(range(2))` in `domain`, creates `x1` with `Variable('x1', domain)`, creates `g` with `GdbaComputation(x1, [phi], increase_mode='C', comp_def=MagicMock())`, and calls `g._increase_cost(c)`.

Checks that for each `val` in `x1.domain`, `g.__constraints_modifiers__[c][modifier]` equals `1`.

### [`test_increase_R_updates_local_row`](test_algorithms_gdba.py#L435)

Creates `g` with `GdbaComputation(x1, [phi], increase_mode='R', comp_def=MagicMock())`, sets `g._neighbors_values['x3']` to `2`, calls `g._increase_cost(c)`, and captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c]` contains `modifier` and `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

Captures `frozenset(asgt.items())` in `modifier`.
Checks that `g.__constraints_modifiers__[c][modifier]` equals `1`.

### [`test_increase_T`](test_algorithms_gdba.py#L484)

Captures `list(range(2))` in `domain`, sets `(c, _, _)` from `g.__constraints__[0]`, calls `g._increase_cost(c)`, and sets `modifiers` from `g.__constraints_modifiers__[c]`.

Checks that for each `(_, modifier)` in `modifiers.items()`, `modifier` equals `1`.

## Standalone tests

### [`test_communication_load`](test_algorithms_gdba.py#L506)

Creates `v1` with `Variable('v1', [0, 1])`, creates `node` with `VariableComputationNode(v1, [])`, and sets `expected` from `gdba.HEADER_SIZE + 2 * gdba.UNIT_SIZE`.

Checks that `gdba.communication_load(node, 'v2')` equals `expected` and `gdba.communication_load(node, 'another_neighbor')` equals `expected`.

### [`test_build_computation_default_params`](test_algorithms_gdba.py#L515)

Creates `v1` with `Variable('v1', [0, 1])`, creates `v2` with `Variable('v2', [0, 1])`, captures `constraint_from_str('c1', 'v1 + v2', [v1, v2])` in `c1`, and captures `_gdba_computation(v1, [c1])` in `computation`.

The test checks the following.

- `computation` is an instance of `GdbaComputation`.
- `computation.variable` equals `v1`.
- The optimization direction of `computation` equals `'min'`.
- `computation._modifier_mode` equals `'A'`.
- `computation._violation_mode` equals `'NZ'`.
- `computation._increase_mode` equals `'E'`.
- `computation.stop_cycle` equals `0`.
- `{v.name for v in computation.neighbors}` equals `{'v2'}`.

### [`test_build_computation_with_params`](test_algorithms_gdba.py#L532)

Creates `v1` with `Variable('v1', [0, 1])` and captures `_gdba_computation(v1, params={'modifier': 'M', 'violation': 'MX', 'increase_mode': 'T', 'stop_cycle': 5}, mode='max')` in `computation`.

The test checks the following.

- The optimization direction of `computation` equals `'max'`.
- `computation._modifier_mode` equals `'M'`.
- `computation._violation_mode` equals `'MX'`.
- `computation._increase_mode` equals `'T'`.
- `computation.stop_cycle` equals `5`.

### [`test_gdba_ok_message_properties`](test_algorithms_gdba.py#L552)

Creates `message` with `GdbaOkMessage('red')`.

The test checks the following.

- The type of `message` equals `'gdba_ok'`.
- `message.value` equals `'red'`.
- The size of `message` equals `1`.
- `str(message)` equals `'GdbaOkMessage(red)'`.
- `repr(message)` equals `'GdbaOkMessage(red)'`.
- `message` equals `GdbaOkMessage('red')`.
- `message` differs from `GdbaOkMessage('blue')`.
- `message` differs from `object()`.

### [`test_gdba_improve_message_properties`](test_algorithms_gdba.py#L565)

Creates `message` with `GdbaImproveMessage(3)`.

The test checks the following.

- The type of `message` equals `'gdba_improve'`.
- `message.improve` equals `3`.
- The size of `message` equals `1`.
- `str(message)` equals `'GdbaImproveMessage(3)'`.
- `repr(message)` equals `'GdbaImproveMessage(3)'`.
- `message` equals `GdbaImproveMessage(3)`.
- `message` differs from `GdbaImproveMessage(4)`.
- `message` differs from `object()`.

### [`test_on_start_without_neighbors_selects_optimal_value_and_finishes`](test_algorithms_gdba.py#L578)

Creates `v1` with `VariableWithCostFunc('v1', [0, 1, 2], lambda value: abs(value - 2))`, captures `_gdba_computation(v1, [])` in `computation`, and calls `computation.on_start()`.

Checks that the selected value of `computation` equals `2`, the current cost of `computation` equals `0`, and `computation.finished` is called exactly once with no arguments.

### [`test_on_start_uses_initial_value_and_sends_to_neighbors`](test_algorithms_gdba.py#L590)

Creates `v3` with `Variable('v3', [0, 1])`, captures `constraint_from_str('c1', 'v1 + v2 + v3', [v1, v2, v3])` in `c1`, captures `_gdba_computation(v1, [c1])` in `computation`, and calls `computation.start()`.
Checks that the selected value of `computation` equals `1`, `computation._waiting_mode` equals `'ok'`, and `computation.cycle_count` equals `1`.

Creates `expected` with `GdbaOkMessage(1)`.
Checks that `computation.message_sender` receives `[call('v1', 'v2', expected, None, None), call('v1', 'v3', expected, None, None)]` in any order and the call count of `computation.message_sender` equals `2`.

### [`test_send_current_value_sends_initial_value_before_stop_cycle`](test_algorithms_gdba.py#L614)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_gdba_computation(v1, [c1], params={'stop_cycle': 1})` in `computation`, calls `computation.value_selection(0, 0)`, and captures `computation._send_current_value()` in `sent`.

The test checks the following.

- `sent` is the same object as `True`.
- `computation.cycle_count` equals `1`.
- `computation.finished` receives no calls.
- `computation.message_sender` is called exactly once with `'v1', 'v2', GdbaOkMessage(0), None, None`.

### [`test_send_current_value_stops_at_stop_cycle_without_posting`](test_algorithms_gdba.py#L633)

Captures `_gdba_computation(v1, [c1], params={'stop_cycle': 1})` in `computation`, calls `computation.value_selection(0, 0)`, calls `computation.new_cycle()`, and captures `computation._send_current_value()` in `sent`.

The test checks the following.

- `sent` is the same object as `False`.
- `computation.cycle_count` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `computation.message_sender` receives no calls.

### [`test_improve_handling_does_not_process_postponed_ok_after_stop_cycle`](test_algorithms_gdba.py#L653)

Calls `computation.value_selection(0, 1)`, calls `computation.new_cycle()`, calls `computation.__postponed_ok_messages__.append(('v2', GdbaOkMessage(1)))`, and calls `computation._handle_improve_message('v2', GdbaImproveMessage(0))`.

The test checks the following.

- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `computation._handle_ok_message` receives no calls.
- `computation.message_sender` receives no calls.
- `computation.__postponed_ok_messages__` equals `[('v2', GdbaOkMessage(1))]`.

### [`test_ok_message_received_outside_ok_mode_is_postponed`](test_algorithms_gdba.py#L678)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_gdba_computation(v1, [c1])` in `computation`, sets `computation._waiting_mode` to `'improve'`, and calls `computation._on_ok_msg('v2', GdbaOkMessage(1), None)`.

Checks that the neighbor-value mapping of `computation` equals an empty mapping and `computation.__postponed_ok_messages__` equals `[('v2', GdbaOkMessage(1))]`.

### [`test_postponed_ok_message_is_processed_when_returning_to_ok_mode`](test_algorithms_gdba.py#L693)

Captures `_gdba_computation(v1, [c1])` in `computation`, calls `computation.value_selection(0, 1)`, calls `computation.__postponed_ok_messages__.append(('v2', GdbaOkMessage(1)))`, and calls `computation._go_to_wait_ok_mode()`.

The test checks the following.

- `computation._waiting_mode` equals `'improve'`.
- `computation.__postponed_ok_messages__` equals an empty list.
- The neighbor-value mapping of `computation` equals `{'v2': 1}`.
- `computation._my_improve` equals `1`.
- `computation._new_value` equals `1`.
- `computation.message_sender` is called exactly once with `'v1', 'v2', GdbaImproveMessage(1), None, None`.

### [`test_improve_message_received_outside_improve_mode_is_postponed`](test_algorithms_gdba.py#L714)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_gdba_computation(v1, [c1])` in `computation`, sets `computation._waiting_mode` to `'ok'`, and calls `computation._on_improve_message('v2', GdbaImproveMessage(1), None)`.

Checks that `computation._neighbors_improvements` equals an empty mapping and `computation.__postponed_improve_messages__` equals `[('v2', GdbaImproveMessage(1))]`.

### [`test_self_winning_improvement_changes_value_and_cost`](test_algorithms_gdba.py#L729)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_gdba_computation(v1, [c1])` in `computation`, calls `computation.value_selection(0, 1)`, and calls `computation._on_improve_message('v2', GdbaImproveMessage(0), None)`.

The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- `computation._waiting_mode` equals `'ok'`.
- `computation._neighbors_improvements` equals an empty mapping.
- The neighbor-value mapping of `computation` equals an empty mapping.
- `computation.message_sender` is called exactly once with `'v1', 'v2', GdbaOkMessage(1), None, None`.

### [`test_higher_neighbor_improvement_prevents_local_move`](test_algorithms_gdba.py#L754)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_gdba_computation(v1, [c1])` in `computation`, calls `computation.value_selection(0, 1)`, and calls `computation._on_improve_message('v2', GdbaImproveMessage(2), None)`.

Checks that the selected value of `computation` equals `0`, the current cost of `computation` equals `1`, and `computation.message_sender` is called exactly once with `'v1', 'v2', GdbaOkMessage(0), None, None`.

### [`test_zero_improvement_increases_violated_constraint_costs`](test_algorithms_gdba.py#L775)

- Captures `_gdba_computation(v1, [c1])` in `computation`.
- Calls `computation.value_selection(0, 1)`.
- Captures `frozenset({'v1': 0, 'v2': 1}.items())` in `assignment`.
- Calls `computation._on_improve_message('v2', GdbaImproveMessage(0), None)`.

Checks that `computation.__constraints_modifiers__[rel_mat][assignment]` equals `1` and `computation.message_sender` is called exactly once with `'v1', 'v2', GdbaOkMessage(0), None, None`.

### [`test_unary_violation_modes_are_discovered`](test_algorithms_gdba.py#L806)

- Creates `v1` with `Variable('v1', [0, 1, 2])`.
- Creates `phi` with `NAryMatrixRelation([v1], numpy.array([0, 1, 2]), name='phi')`.
- Creates `computation` with `GdbaComputation(v1, [phi], violation=violation_mode, comp_def=MagicMock())`.
- Sets `rel` from `computation.__constraints__[0]`.

Checks that `[computation._is_violated(rel, value) for value in v1.domain]` equals `expected`.
Runs for `NZ-expected0`, `NM-expected1`, and `MX-expected2`.

### [`test_nary_violation_modes_are_discovered`](test_algorithms_gdba.py#L825)

- Creates `v1` with `Variable('v1', [0, 1, 2])`.
- Creates `computation` with `GdbaComputation(v1, [phi], violation=violation_mode, comp_def=MagicMock())`.
- Sets `computation._neighbors_values['v2']` to `1`.
- Sets `computation._neighbors_values['v3']` to `2`.

Checks that `[computation._is_violated(rel, value) for value in v1.domain]` equals `expected`.
Runs for `NZ-expected0`, `NM-expected1`, and `MX-expected2`.

### [`test_break_ties_selects_lexicographically_first_name`](test_algorithms_gdba.py#L848)

Checks that `gdba.break_ties(['v10', 'v2', 'v1'])` equals `'v1'`.
