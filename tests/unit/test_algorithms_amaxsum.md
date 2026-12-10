# Asynchronous MaxSum computations

Covers cost messages, factor and variable updates, damping, and local stopping behavior. [test_algorithms_amaxsum.py](test_algorithms_amaxsum.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_amaxsum.py`.

## Tests

### [`test_factor_computation_init_from_real_computation_def`](test_algorithms_amaxsum.py#L94)

Creates `x1` with `Variable('x1', domain)`, creates `x2` with `Variable('x2', domain)`, and captures `_factor_computation(phi)` in `f`.

The test checks the following.

- The name of `f` equals `'phi'`.
- `f.mode` equals `'min'`.
- `f.factor` equals `phi`.
- `f.variables` equals `[x1, x2]`.
- `f._costs` equals an empty mapping.
- `f.damping` equals `0.5`.
- `f.damping_nodes` equals `'both'`.
- `f.start_messages` equals `'all'`.
- `f.stop_cycle` equals `0`.
- `f.auto_stop` evaluates to true.
- `f.stable_cycles` equals `1`.

### [`test_variable_computation_init_from_real_computation_def`](test_algorithms_amaxsum.py#L118)

Creates `variable` with `Variable('v1', [0, 1])` and captures `_variable_computation(variable, ['f1', 'f2'], params={'damping': 0.25, 'damping_nodes': 'vars', 'stability': 0.2, 'start_messages': 'all'})` in `computation`.

The test checks the following.

- The name of `computation` equals `'v1'`.
- `computation.variable` equals `variable`.
- `computation._factors` equals `['f1', 'f2']`.
- `computation.mode` equals `'min'`.
- `computation.damping` equals `0.25`.
- `computation.damping_nodes` equals `'vars'`.
- `computation.stability_coef` equals `0.2`.
- `computation.start_messages` equals `'all'`.
- `computation.stop_cycle` equals `0`.
- `computation.auto_stop` evaluates to true.
- `computation.stable_cycles` equals `1`.
- `computation._costs` equals an empty mapping.

### [`test_amaxsum_rejects_missing_termination_condition`](test_algorithms_amaxsum.py#L146)

Creates `variable` with `Variable('v1', [0, 1])`.

Checks that `_variable_computation(variable, ['f1'], params={'auto_stop': 0})` raises `ValueError` with a message matching `'requires stop_cycle > 0 or auto_stop:1'`.

### [`test_build_computation_factory_creates_factor_and_variable_computations`](test_algorithms_amaxsum.py#L153)

- Creates `v1` with `Variable('v1', domain)`.
- Captures `relation_from_str('c1', '10 if v1 == v2 else 0', [v1, v2])` in `c1`.
- Captures `build_computation(ComputationDef(graph.computation('c1'), _algo_def()))` in `factor`.
- Captures `build_computation(ComputationDef(graph.computation('v1'), _algo_def()))` in `variable`.

The test checks the following.

- `factor` is an instance of `MaxSumFactorComputation`.
- The name of `factor` equals `'c1'`.
- `factor.factor` equals `c1`.
- `variable` is an instance of `MaxSumVariableComputation`.
- The name of `variable` equals `'v1'`.
- `variable.variable` equals `v1`.
- `variable._factors` equals `['c1']`.

### [`test_cost_for_unary_factor_in_min_mode`](test_algorithms_amaxsum.py#L176)

Creates `x1` with `Variable('x1', domain)`, captures `_factor_computation(cost, mode='min')` in `f`, and captures `factor_costs_for_var(cost, x1, f._costs, f.mode)` in `costs`.

Checks that `costs[0]` equals `0`, `costs[5]` equals `10`, and `set(costs)` equals `{0, 1, 5}`.

### [`test_cost_for_unary_factor_in_max_mode`](test_algorithms_amaxsum.py#L195)

Creates `x1` with `Variable('x1', domain)`, captures `_factor_computation(cost, mode='max')` in `f`, and captures `factor_costs_for_var(cost, x1, f._costs, f.mode)` in `costs`.

Checks that `costs[0]` equals `0`, `costs[5]` equals `10`, and `set(costs)` equals `{0, 1, 5}`.

### [`test_cost_for_binary_factor_in_min_mode`](test_algorithms_amaxsum.py#L214)

Creates `x1` with `Variable('x1', [0, 1, 2])`, creates `x2` with `Variable('x2', [0, 1])`, captures `_factor_computation(cost, mode='min')` in `f`, and captures `factor_costs_for_var(cost, x1, f._costs, f.mode)` in `costs`.

Checks that `costs` equals `{0: 0, 1: 0, 2: 1}`.

### [`test_cost_for_binary_factor_in_max_mode`](test_algorithms_amaxsum.py#L234)

Creates `x1` with `Variable('x1', [0, 1, 2])`, creates `x2` with `Variable('x2', [0, 1])`, captures `_factor_computation(cost, mode='max')` in `f`, and captures `factor_costs_for_var(cost, x1, f._costs, f.mode)` in `costs`.

Checks that `costs` equals `{0: 1, 1: 1, 2: 2}`.

### [`test_cost_for_binary_factor_includes_received_costs`](test_algorithms_amaxsum.py#L249)

Creates `x2` with `Variable('x2', [0, 1])`, captures `_factor_computation(cost, mode='min')` in `f`, sets `f._costs['x2']` to `{0: 5, 1: -1}`, and captures `factor_costs_for_var(cost, x1, f._costs, f.mode)` in `costs`.

Checks that `costs` equals `{0: 0, 1: 1, 2: 2}`.

### [`test_cost_for_binary_factor_includes_received_costs_in_max_mode`](test_algorithms_amaxsum.py#L265)

Creates `x2` with `Variable('x2', [0, 1])`, captures `_factor_computation(cost, mode='max')` in `f`, sets `f._costs['x2']` to `{0: -5, 1: 10}`, and captures `factor_costs_for_var(cost, x1, f._costs, f.mode)` in `costs`.

Checks that `costs` equals `{0: 9, 1: 10, 2: 11}`.

### [`test_approx_match_exact_costs`](test_algorithms_amaxsum.py#L281)

Sets `c1` to `{0: 0, 1: 0, 2: 0}` and sets `c2` to `{0: 0, 1: 0, 2: 0}`.

Checks that `approx_match(c1, c2, 0.1)` evaluates to true.

### [`test_approx_match_accepts_small_relative_variations`](test_algorithms_amaxsum.py#L288)

Sets `c1` to `{0: 10.0, 1: 20.0}` and sets `c2` to `{0: 10.4, 1: 19.5}`.

Checks that `approx_match(c1, c2, 0.1)` evaluates to true.

### [`test_approx_match_rejects_missing_previous_costs`](test_algorithms_amaxsum.py#L295)

Checks that `approx_match({0: 0}, None, 0.1)` evaluates to false.

### [`test_approx_match_rejects_large_variations`](test_algorithms_amaxsum.py#L299)

Sets `c1` to `{0: 0, 1: 0, 2: 0}` and sets `c2` to `{0: 0, 1: 1, 2: 0}`.

Checks that `approx_match(c1, c2, 0.1)` evaluates to false.

### [`test_approx_match_rejects_large_negative_to_zero_variations`](test_algorithms_amaxsum.py#L306)

Sets `c1` to `{0: -46.0, 1: -46.5, 2: -55.5, 3: -56.0, 4: -56.5, 5: -65.5, 6: -66.0, 7: -66.5, 8: -67.0, 9: -67.5}` and sets `c2` to `{0: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0, 6: 0.0, 7: 0.0, 8: 0.0, 9: 0.0}`.

Checks that `approx_match(c1, c2, 0.1)` evaluates to false.

### [`test_variable_memory_no_neighbor`](test_algorithms_amaxsum.py#L335)

Creates `d1` with `VariableDomain('d1', '', [1, 2, 3, 5])`, creates `v1` with `Variable('v1', d1)`, and creates `vn1` with `VariableComputationNode(v1, [])`.

Checks that `memory_footprint_estimate(vn1)` equals `0`.

### [`test_variable_memory_one_neighbor`](test_algorithms_amaxsum.py#L346)

Creates `d1` with `VariableDomain('d1', '', [1, 2, 3, 5])`, creates `v1` with `Variable('v1', d1)`, and creates `cv1` with `VariableComputationNode(v1, ['f1'])`.

Checks that `memory_footprint_estimate(cv1)` equals `VARIABLE_UNIT_SIZE * 4`.

### [`test_factor_memory_one_neighbor`](test_algorithms_amaxsum.py#L354)

Creates `d1` with `VariableDomain('d1', '', [1, 2, 3, 5])`, creates `v1` with `Variable('v1', d1)`, captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, and creates `cf1` with `FactorComputationNode(f1)`.

Checks that `memory_footprint_estimate(cf1)` equals `FACTOR_UNIT_SIZE * 4`.

### [`test_factor_memory_two_neighbors`](test_algorithms_amaxsum.py#L363)

Creates `d2` with `VariableDomain('d2', '', [1, 2, 3])`, creates `v2` with `Variable('v2', d2)`, captures `relation_from_str('f1', 'v1 * 0.5 + v2', [v1, v2])` in `f1`, and creates `cf1` with `FactorComputationNode(f1)`.

Checks that `memory_footprint_estimate(cf1)` equals `FACTOR_UNIT_SIZE * (5 + 3)`.

### [`test_variable_memory_two_neighbors`](test_algorithms_amaxsum.py#L374)

Creates `d1` with `VariableDomain('d1', '', [1, 2, 3, 5])`, creates `v1` with `Variable('v1', d1)`, and creates `cv1` with `VariableComputationNode(v1, ['f1', 'f2'])`.

Checks that `memory_footprint_estimate(cv1)` equals `VARIABLE_UNIT_SIZE * 4 * 2`.

### [`test_communication_load_from_variable_uses_variable_domain_size`](test_algorithms_amaxsum.py#L382)

Creates `d1` with `VariableDomain('d1', '', [1, 2, 3, 5])`, creates `v1` with `Variable('v1', d1)`, and creates `cv1` with `VariableComputationNode(v1, ['f1'])`.

Checks that `communication_load(cv1, 'f1')` equals `HEADER_SIZE + UNIT_SIZE * len(v1.domain)`.

### [`test_communication_load_from_factor_uses_target_variable_domain_size`](test_algorithms_amaxsum.py#L390)

Creates `v1` with `Variable('v1', d1)`, creates `v2` with `Variable('v2', d2)`, captures `relation_from_str('f1', 'v1 * 0.5 + v2', [v1, v2])` in `f1`, and creates `cf1` with `FactorComputationNode(f1)`.

Checks that `communication_load(cf1, 'v1')` equals `HEADER_SIZE + UNIT_SIZE * 4` and `communication_load(cf1, 'v2')` equals `HEADER_SIZE + UNIT_SIZE * 2`.

### [`test_communication_load_from_factor_rejects_unknown_target`](test_algorithms_amaxsum.py#L402)

Creates `d1` with `VariableDomain('d1', '', [1, 2, 3, 5])`, creates `v1` with `Variable('v1', d1)`, captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, and creates `cf1` with `FactorComputationNode(f1)`.

Checks that `communication_load(cf1, 'unknown')` raises `ValueError` with a message matching `'Could not find variable'`.

### [`test_maxsum_message_properties`](test_algorithms_amaxsum.py#L412)

Creates `message` with `MaxSumMessage({1: 10, 2: 20})`.

The test checks the following.

- The type of `message` equals `'max_sum'`.
- `message.costs` equals `{1: 10, 2: 20}`.
- The size of `message` equals `4`.
- `str(message)` equals `'MaxSumMessage({1: 10, 2: 20})'`.
- `repr(message)` equals `'MaxSumMessage({1: 10, 2: 20})'`.
- `message` equals `MaxSumMessage({1: 10, 2: 20})`.
- `message` differs from `MaxSumMessage({1: 10, 2: 21})`.
- `message` differs from `object()`.

### [`test_maxsum_message_serializes_integer_keys`](test_algorithms_amaxsum.py#L425)

Creates `msg` with `MaxSumMessage({1: 10, 2: 20})`, captures `json.dumps(r)` in `msg_json`, captures `json.loads(msg_json)` in `r2`, and reconstructs `msg2` from `r2`.

Checks that `msg` equals `msg2`.

### [`test_unary_factor_sends_initial_message_when_leaf_start_messages_enabled`](test_algorithms_amaxsum.py#L439)

Creates `v1` with `Variable('v1', d1)`, captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, captures `_factor_computation(f1, params={'start_messages': 'leafs'})` in `computation`, and calls `computation.start()`.

Checks that `message_sender` is called exactly once with `'f1', 'v1', MaxSumMessage({1: 0.5, 2: 1.0}), None, None`.

### [`test_binary_factor_sends_initial_messages_to_all_variables_when_configured`](test_algorithms_amaxsum.py#L454)

Creates `v2` with `Variable('v2', [0, 1])`, captures `relation_from_str('f1', 'abs(v1 - v2)', [v1, v2])` in `f1`, calls `computation.start()`, and creates `expected_message` with `MaxSumMessage({0: 0, 1: 0})`.

Checks that `message_sender` receives `[call('f1', 'v1', expected_message, None, None), call('f1', 'v2', expected_message, None, None)]` in any order and the call count of `message_sender` equals `2`.

### [`test_factor_resume_clears_state_and_restarts_leaf_messages`](test_algorithms_amaxsum.py#L475)

Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, captures `_factor_computation(f1)` in `computation`, calls `computation.pause()`, and calls `computation.pause(False)`.

Checks that `computation._costs` equals an empty mapping, `dict(computation._prev_messages)` equals an empty mapping, and `message_sender` is called exactly once with `'f1', 'v1', MaxSumMessage({1: 0.5, 2: 1.0}), None, None`.

### [`test_binary_factor_waits_for_all_variable_costs_before_sending`](test_algorithms_amaxsum.py#L494)

- Captures `relation_from_str('f1', 'abs(v1 - v2)', [v1, v2])` in `f1`.
- Captures `_factor_computation(f1)` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation._on_maxsum_msg('v1', MaxSumMessage({0: 0, 1: 0}), None)`.

Checks that `message_sender` receives no calls.

Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 0}), None)`.
Checks that `message_sender` is called exactly once with `'f1', 'v1', MaxSumMessage({0: 0, 1: 0}), None, None` and the `'v1'` entry in `computation._prev_messages` equals `({0: 0, 1: 0}, 1)`.

### [`test_factor_applies_damping_before_sending_message`](test_algorithms_amaxsum.py#L514)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Captures `relation_from_str('f1', 'v1 + v2', [v1, v2])` in `f1`.
- Captures `_factor_computation(f1, params={'damping': 0.5, 'damping_nodes': 'factors'})` in `computation`.
- Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 0}), None)`.

Checks that `message_sender` is called exactly once with `'f1', 'v1', MaxSumMessage({0: 1.0, 1: 1.5}), None, None` and the `'v1'` entry in `computation._prev_messages` equals `({0: 1.0, 1: 1.5}, 1)`.

### [`test_factor_suppresses_stable_message_after_same_count`](test_algorithms_amaxsum.py#L534)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Captures `_factor_computation(f1)` in `computation`.
- Sets `computation._prev_messages['v1']` to `({0: 0, 1: 0}, SAME_COUNT)`.
- Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 0}), None)`.

Checks that `message_sender` receives no calls and the `'v1'` entry in `computation._prev_messages` equals `({0: 0, 1: 0}, SAME_COUNT)`.

### [`test_factor_stop_cycle_counts_local_processing_updates`](test_algorithms_amaxsum.py#L550)

- Captures `relation_from_str('f1', 'abs(v1 - v2)', [v1, v2])` in `f1`.
- Captures `_factor_computation(f1, params={'stop_cycle': 1, 'auto_stop': 0})` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation._on_maxsum_msg('v1', MaxSumMessage({0: 0, 1: 0}), None)`.

Checks that `computation.cycle_count` equals `0`, `computation.finished` receives no calls, and `computation.stop` receives no calls.

Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 0}), None)`.
The test checks the following.

- `computation.cycle_count` equals `1`.
- `message_sender` is called exactly once with `'f1', 'v1', MaxSumMessage({0: 0, 1: 0}), None, None`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.

### [`test_factor_auto_stop_after_stable_local_updates`](test_algorithms_amaxsum.py#L576)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Captures `relation_from_str('f1', 'abs(v1 - v2)', [v1, v2])` in `f1`.
- Captures `_factor_computation(f1, params={'auto_stop': 1, 'stable_cycles': 2})` in `computation`.
- Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 0}), None)`.

The test checks the following.

- `computation.cycle_count` equals `1`.
- `computation._stable_cycle_count` equals `1`.
- `message_sender` is called exactly once with `'f1', 'v1', MaxSumMessage({0: 0, 1: 0}), None, None`.
- `computation.finished` receives no calls.
- `computation.stop` receives no calls.

Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 0}), None)`.
The test checks the following.

- `computation.cycle_count` equals `2`.
- `computation._stable_cycle_count` equals `2`.
- The call count of `message_sender` equals `2`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` receives no calls.

Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 10}), None)`.
The test checks the following.

- `computation._stable_cycle_count` equals `0`.
- `computation._auto_stop_notified` evaluates to false.
- `computation.finished` receives `[call(), call('running')]` in that order.
- `computation.stop` receives no calls.

### [`test_factor_quiet_auto_stop_after_changed_update`](test_algorithms_amaxsum.py#L616)

- Captures `_factor_computation(f1, params={'auto_stop': 1, 'stable_cycles': 1})` in `computation`.
- Sets `computation._costs['v1']` to `{0: 0, 1: 0}`.
- Sets `computation._running` to `True`.
- Calls `computation._on_maxsum_msg('v2', MaxSumMessage({0: 0, 1: 0}), None)`.

Checks that `computation.finished` receives no calls and `computation._auto_stop_update_seen` evaluates to true.

Calls `computation._quiet_auto_stop_check()`.
Checks that `computation.finished` receives no calls and `computation._auto_stop_update_seen` evaluates to false.

Calls `computation._quiet_auto_stop_check()`.
Checks that `computation.finished` is called exactly once with no arguments and `computation._auto_stop_notified` evaluates to true.

### [`test_variable_sends_initial_leaf_message_on_start`](test_algorithms_amaxsum.py#L644)

Creates `variable` with `Variable('v1', [0, 1], initial_value=1)`, captures `_variable_computation(variable, ['f1'])` in `computation`, sets `computation.message_sender` from `message_sender`, and calls `computation.start()`.

Checks that the selected value of `computation` equals `1` and `message_sender` is called exactly once with `'v1', 'f1', MaxSumMessage({0: 0.0, 1: 0.0}), None, None`.

### [`test_variable_sends_integrated_costs_on_start`](test_algorithms_amaxsum.py#L658)

- Creates `variable` with `VariableWithCostFunc('v1', [0, 1, 2], lambda value: value * 2)`.
- Captures `_variable_computation(variable, ['f1'])` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation.start()`.

Checks that the selected value of `computation` equals `0`, the current cost of `computation` equals `0`, and `message_sender` is called exactly once with `'v1', 'f1', MaxSumMessage({0: -2.0, 1: 0.0, 2: 2.0}), None, None`.

### [`test_variable_sends_initial_messages_to_all_factors_when_configured`](test_algorithms_amaxsum.py#L673)

- Captures `_variable_computation(variable, ['f1', 'f2'], params={'start_messages': 'all'})` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation.start()`.
- Creates `expected_message` with `MaxSumMessage({0: 0.0, 1: 0.0})`.

Checks that `message_sender` receives `[call('v1', 'f1', expected_message, None, None), call('v1', 'f2', expected_message, None, None)]` in any order and the call count of `message_sender` equals `2`.

### [`test_variable_resume_clears_state_and_restarts_leaf_messages`](test_algorithms_amaxsum.py#L694)

Captures `_variable_computation(variable, ['f1'])` in `computation`, sets `computation._prev_messages['f1']` to `({0: 10, 1: -10}, SAME_COUNT)`, calls `computation.pause()`, and calls `computation.pause(False)`.

Checks that `computation._costs` equals an empty mapping, `dict(computation._prev_messages)` equals an empty mapping, and `message_sender` is called exactly once with `'v1', 'f1', MaxSumMessage({0: 0.0, 1: 0.0}), None, None`.

### [`test_variable_selects_value_and_sends_costs_to_other_factors`](test_algorithms_amaxsum.py#L712)

- Creates `variable` with `VariableWithCostFunc('v1', [0, 1], lambda value: value * 2)`.
- Captures `_variable_computation(variable, ['f1', 'f2'])` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 5, 1: 0}), None)`.

The test checks the following.

- `computation._costs` equals `{'f1': {0: 5, 1: 0}}`.
- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `2`.
- `message_sender` is called exactly once with `'v1', 'f2', MaxSumMessage({0: 1.5, 1: -1.5}), None, None`.
- The `'f2'` entry in `computation._prev_messages` equals `({0: 1.5, 1: -1.5}, 1)`.

### [`test_variable_does_not_send_back_to_message_sender`](test_algorithms_amaxsum.py#L729)

- Creates `variable` with `Variable('v1', [0, 1])`.
- Captures `_variable_computation(variable, ['f1'])` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 2, 1: 0}), None)`.

Checks that the selected value of `computation` equals `1`, the current cost of `computation` equals `0`, and `message_sender` receives no calls.

### [`test_variable_applies_damping_before_sending_message`](test_algorithms_amaxsum.py#L742)

- Captures `_variable_computation(variable, ['f1', 'f2'], params={'damping': 0.5, 'damping_nodes': 'vars'})` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Sets `computation._prev_messages['f2']` to `({0: 2, 1: 2}, 1)`.
- Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 4, 1: 0}), None)`.

Checks that `message_sender` is called exactly once with `'v1', 'f2', MaxSumMessage({0: 2.0, 1: 0.0}), None, None` and the `'f2'` entry in `computation._prev_messages` equals `({0: 2.0, 1: 0.0}, 1)`.

### [`test_variable_suppresses_stable_message_after_same_count`](test_algorithms_amaxsum.py#L759)

- Captures `_variable_computation(variable, ['f1', 'f2'])` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Sets `computation._prev_messages['f2']` to `({0: 0.0, 1: 0.0}, SAME_COUNT)`.
- Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 0, 1: 0}), None)`.

Checks that `message_sender` receives no calls and the `'f2'` entry in `computation._prev_messages` equals `({0: 0.0, 1: 0.0}, SAME_COUNT)`.

### [`test_variable_stop_cycle_counts_local_message_updates`](test_algorithms_amaxsum.py#L772)

- Creates `variable` with `Variable('v1', [0, 1])`.
- Captures `_variable_computation(variable, ['f1', 'f2'], params={'stop_cycle': 1, 'auto_stop': 0})` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 2, 1: 0}), None)`.

The test checks the following.

- `computation.cycle_count` equals `1`.
- The selected value of `computation` equals `1`.
- `message_sender` is called exactly once with `'v1', 'f2', MaxSumMessage({0: 1.0, 1: -1.0}), None, None`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.

### [`test_variable_auto_stop_after_stable_local_updates`](test_algorithms_amaxsum.py#L793)

- Captures `_variable_computation(variable, ['f1', 'f2'], params={'auto_stop': 1, 'stable_cycles': 2})` in `computation`.
- Calls `computation.value_selection(0, 0)`.
- Sets `computation._prev_messages['f2']` to `({0: 0.0, 1: 0.0}, 1)`.
- Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 0, 1: 0}), None)`.

The test checks the following.

- `computation.cycle_count` equals `1`.
- `computation._stable_cycle_count` equals `1`.
- `message_sender` is called exactly once with `'v1', 'f2', MaxSumMessage({0: 0.0, 1: 0.0}), None, None`.
- `computation.finished` receives no calls.
- `computation.stop` receives no calls.

Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 0, 1: 0}), None)`.
The test checks the following.

- `computation.cycle_count` equals `2`.
- `computation._stable_cycle_count` equals `2`.
- The call count of `message_sender` equals `2`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` receives no calls.

Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 2, 1: 0}), None)`.
The test checks the following.

- `computation._stable_cycle_count` equals `0`.
- `computation._auto_stop_notified` evaluates to false.
- `computation.finished` receives `[call(), call('running')]` in that order.
- `computation.stop` receives no calls.

### [`test_variable_quiet_auto_stop_after_changed_update`](test_algorithms_amaxsum.py#L831)

- Creates `variable` with `Variable('v1', [0, 1])`.
- Captures `_variable_computation(variable, ['f1', 'f2'], params={'auto_stop': 1, 'stable_cycles': 1})` in `computation`.
- Sets `computation._running` to `True`.
- Calls `computation._on_maxsum_msg('f1', MaxSumMessage({0: 2, 1: 0}), None)`.

Checks that `computation.finished` receives no calls and `computation._auto_stop_update_seen` evaluates to true.

Calls `computation._quiet_auto_stop_check()`.
Checks that `computation.finished` receives no calls and `computation._auto_stop_update_seen` evaluates to false.

Calls `computation._quiet_auto_stop_check()`.
Checks that `computation.finished` is called exactly once with no arguments and `computation._auto_stop_notified` evaluates to true.
