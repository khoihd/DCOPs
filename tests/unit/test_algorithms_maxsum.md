# MaxSum computations

Covers utility messages, factor and variable updates, damping, and stopping criteria for synchronous MaxSum. [test_algorithms_maxsum.py](test_algorithms_maxsum.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_maxsum.py`.

## Tests

### [`test_comp_creation`](test_algorithms_maxsum.py#L96)

- Captures `constraint_from_str('c1', '10 if v1 == v2 else 0', [v1, v2])` in `c1`.
- Captures `graph.computation('c1')` in `comp_node`.
- Captures `AlgorithmDef.build_with_default_param('maxsum')` in `algo_def`.
- Creates `comp` with `MaxSumFactorComputation(comp_def)`.

Checks that `comp` is present, the name of `comp` equals `'c1'`, and `comp.factor` equals `c1`.

Captures `graph.computation('v1')` in `comp_node`, captures `AlgorithmDef.build_with_default_param('maxsum')` in `algo_def`, and creates `comp` with `MaxSumVariableComputation(comp_def)`.
The test checks the following.

- `comp` is present.
- The name of `comp` equals `'v1'`.
- The name of `comp.variable` equals `'v1'`.
- `comp.factors` equals `['c1']`.

### [`test_factor_computation_init_from_real_computation_def`](test_algorithms_maxsum.py#L123)

Creates `x1` with `Variable('x1', [0, 1])`, creates `x2` with `Variable('x2', [0, 1])`, and captures `_factor_computation(phi)` in `computation`.

The test checks the following.

- The name of `computation` equals `'phi'`.
- `computation.mode` equals `'min'`.
- `computation.factor` equals `phi`.
- `computation.variables` equals `[x1, x2]`.
- `computation._costs` equals an empty mapping.
- `computation.damping` equals `0.5`.
- `computation.damping_nodes` equals `'both'`.
- `computation.start_messages` equals `'all'`.
- `computation.stop_cycle` equals `0`.
- `computation.auto_stop` evaluates to false.
- `computation.stable_cycles` equals `1`.

### [`test_variable_computation_init_from_real_computation_def`](test_algorithms_maxsum.py#L146)

- Creates `variable` with `Variable('v1', [0, 1])`.
- Captures `_variable_computation(variable, ['f1', 'f2'], params={'damping': 0.25, 'damping_nodes': 'vars', 'stability': 0.2, 'start_messages': 'all', 'stop_cycle': 3, 'auto_stop': 1, 'stable_cycles': 2})` in `computation`.

The test checks the following.

- The name of `computation` equals `'v1'`.
- `computation.variable` equals `variable`.
- `computation.factors` equals `['f1', 'f2']`.
- `computation.mode` equals `'min'`.
- `computation.damping` equals `0.25`.
- `computation.damping_nodes` equals `'vars'`.
- `computation.stability_coef` equals `0.2`.
- `computation.start_messages` equals `'all'`.
- `computation.stop_cycle` equals `3`.
- `computation.auto_stop` evaluates to true.
- `computation.stable_cycles` equals `2`.
- `computation.costs` equals an empty mapping.

### [`test_comp_creation_with_factory_method`](test_algorithms_maxsum.py#L177)

- Captures `constraint_from_str('c1', '10 if v1 == v2 else 0', [v1, v2])` in `c1`.
- Captures `graph.computation('c1')` in `comp_node`.
- Captures `AlgorithmDef.build_with_default_param('maxsum')` in `algo_def`.
- Captures `build_computation(comp_def)` in `comp`.

Checks that `comp` is present, the name of `comp` equals `'c1'`, and `comp.factor` equals `c1`.

Captures `graph.computation('v1')` in `comp_node`, captures `AlgorithmDef.build_with_default_param('maxsum')` in `algo_def`, and captures `build_computation(comp_def)` in `comp`.
The test checks the following.

- `comp` is present.
- The name of `comp` equals `'v1'`.
- The name of `comp.variable` equals `'v1'`.
- `comp.factors` equals `['c1']`.

### [`test_compute_factor_cost_at_start`](test_algorithms_maxsum.py#L204)

Creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, captures `constraint_from_str('c1', '10 if v1 == v2 else 0', [v1, v2])` in `c1`, and captures `factor_costs_for_var(c1, v1, {}, 'min')` in `obtained`.

Checks that the `'R'` entry in `obtained` equals `0`, the `'G'` entry in `obtained` equals `0`, and the length of `obtained` equals `2`.

### [`test_cost_for_unary_factor_in_min_mode`](test_algorithms_maxsum.py#L216)

Creates `x1` with `Variable('x1', [0, 1, 5])`, captures `_factor_computation(cost, mode='min')` in `computation`, and captures `factor_costs_for_var(cost, x1, computation._costs, computation.mode)` in `costs`.

Checks that `costs[0]` equals `0`, `costs[5]` equals `10`, and `set(costs)` equals `{0, 1, 5}`.

### [`test_cost_for_binary_factor_in_max_mode`](test_algorithms_maxsum.py#L232)

- Creates `x1` with `Variable('x1', [0, 1, 2])`.
- Creates `x2` with `Variable('x2', [0, 1])`.
- Captures `_factor_computation(cost, mode='max')` in `computation`.
- Captures `factor_costs_for_var(cost, x1, computation._costs, computation.mode)` in `costs`.

Checks that `costs` equals `{0: 1, 1: 1, 2: 2}`.

### [`test_cost_for_binary_factor_includes_received_costs_in_max_mode`](test_algorithms_maxsum.py#L247)

- Creates `x2` with `Variable('x2', [0, 1])`.
- Captures `_factor_computation(cost, mode='max')` in `computation`.
- Sets `computation._costs['x2']` to `{0: -5, 1: 10}`.
- Captures `factor_costs_for_var(cost, x1, computation._costs, computation.mode)` in `costs`.

Checks that `costs` equals `{0: 9, 1: 10, 2: 11}`.

### [`test_factor_costs_can_use_valid_assignments_in_min_mode`](test_algorithms_maxsum.py#L263)

- Creates `x1` with `Variable('x1', [0, 1])`.
- Creates `x2` with `Variable('x2', [0, 1])`.
- Sets `valid_assignments` to `[{'x1': 0, 'x2': 0}, {'x1': 1, 'x2': 1}]`.
- Captures `factor_costs_for_var(cost, x1, {'x2': {0: 10, 1: 0}}, 'min', valid_assignments=valid_assignments)` in `costs`.

Checks that `costs` equals `{0: 10, 1: 2}` and `valid_assignments` equals `[{'x1': 0, 'x2': 0}, {'x1': 1, 'x2': 1}]`.

### [`test_factor_costs_can_use_valid_assignments_in_max_mode`](test_algorithms_maxsum.py#L285)

Creates `x1` with `Variable('x1', [0, 1])`, creates `x2` with `Variable('x2', [0, 1])`, and captures `factor_costs_for_var(cost, x1, {'x2': {0: 0, 1: 5}}, 'max', valid_assignments=valid_assignments)` in `costs`.

Checks that `costs` equals `{0: 0, 1: 7}`.

### [`test_approx_match_accepts_small_relative_variations`](test_algorithms_maxsum.py#L306)

Checks that `approx_match({0: 10.0, 1: 20.0}, {0: 10.4, 1: 19.5}, 0.1)` evaluates to true.

### [`test_approx_match_rejects_missing_previous_costs`](test_algorithms_maxsum.py#L310)

Checks that `approx_match({0: 0}, None, 0.1)` evaluates to false.

### [`test_approx_match_rejects_large_variations`](test_algorithms_maxsum.py#L314)

Checks that `approx_match({0: 0, 1: 0, 2: 0}, {0: 0, 1: 1, 2: 0}, 0.1)` evaluates to false.

### [`test_approx_match_rejects_large_negative_to_zero_variations`](test_algorithms_maxsum.py#L318)

Sets `c1` to `{0: -46.0, 1: -46.5, 2: -55.5, 3: -56.0, 4: -56.5, 5: -65.5, 6: -66.0, 7: -66.5, 8: -67.0, 9: -67.5}` and captures `dict.fromkeys(c1, 0.0)` in `c2`.

Checks that `approx_match(c1, c2, 0.1)` evaluates to false.

### [`test_factor_costs_for_ternary_factor_includes_received_costs_once`](test_algorithms_maxsum.py#L336)

- Creates `v2` with `Variable('v2', d)`.
- Creates `v3` with `Variable('v3', d)`.
- Captures `constraint_from_str('c1', 'v1 + v2 + v3', [v1, v2, v3])` in `c1`.
- Captures `factor_costs_for_var(c1, v1, {'v2': {0: 3, 1: 0}, 'v3': {0: 1, 1: 4}}, 'min')` in `obtained`.

Checks that `obtained` equals `{0: 2, 1: 3}`.

### [`test_select_value_no_cost_var`](test_algorithms_maxsum.py#L353)

Creates `d` with `Domain('d', '', ['R', 'G', 'B'])`, creates `v1` with `Variable('v1', d)`, and captures `select_value(v1, {}, 'min')` in `(selected, cost)`.
Checks that `{'R', 'G', 'B'}` contains `selected` and `cost` equals `0`.

Creates `v1` with `VariableWithCostFunc('v1', [1, 2, 3], lambda v: (4 - v) / 10)` and captures `select_value(v1, {}, 'min')` in `(selected, cost)`.
Checks that `selected` equals `3` and `cost` equals `0.1`.

### [`test_select_value_max_mode_uses_cost_messages_and_variable_cost`](test_algorithms_maxsum.py#L368)

Creates `v1` with `VariableWithCostFunc('v1', [0, 1, 2], lambda v: v / 10)` and captures `select_value(v1, {'f1': {0: 4, 1: 2, 2: 1}, 'f2': {0: 0, 1: 5, 2: 1}}, 'max')` in `(selected, cost)`.

Checks that `selected` equals `1` and `cost` equals `7.1`.

### [`test_costs_for_factor_normalizes_complete_message`](test_algorithms_maxsum.py#L379)

Creates `v1` with `VariableWithCostFunc('v1', [0, 1], lambda v: v)` and captures `costs_for_factor(v1, 'f1', ['f1', 'f2'], costs)` in `obtained`.

Checks that `obtained` equals `{0: -1.5, 1: 1.5}` and `sum(obtained.values())` equals `0`.

### [`test_variable_memory_no_neighbor`](test_algorithms_maxsum.py#L389)

Creates `v1` with `Variable('v1', VariableDomain('d1', '', [1, 2, 3, 5]))` and creates `vn1` with `VariableComputationNode(v1, [])`.

Checks that `memory_footprint_estimate(vn1)` equals `0`.

### [`test_variable_memory_one_neighbor`](test_algorithms_maxsum.py#L396)

Creates `v1` with `Variable('v1', VariableDomain('d1', '', [1, 2, 3, 5]))` and creates `cv1` with `VariableComputationNode(v1, ['f1'])`.

Checks that `memory_footprint_estimate(cv1)` equals `VARIABLE_UNIT_SIZE * 4`.

### [`test_factor_memory_two_neighbors`](test_algorithms_maxsum.py#L403)

- Creates `v1` with `Variable('v1', VariableDomain('d1', '', [1, 2, 3, 4, 5]))`.
- Creates `v2` with `Variable('v2', VariableDomain('d2', '', [1, 2, 3]))`.
- Captures `relation_from_str('f1', 'v1 * 0.5 + v2', [v1, v2])` in `f1`.
- Creates `cf1` with `FactorComputationNode(f1)`.

Checks that `memory_footprint_estimate(cf1)` equals `FACTOR_UNIT_SIZE * (5 + 3)`.

### [`test_communication_load_from_variable_uses_variable_domain_size`](test_algorithms_maxsum.py#L412)

Creates `v1` with `Variable('v1', VariableDomain('d1', '', [1, 2, 3, 5]))` and creates `cv1` with `VariableComputationNode(v1, ['f1'])`.

Checks that `communication_load(cv1, 'f1')` equals `HEADER_SIZE + UNIT_SIZE * len(v1.domain)`.

### [`test_communication_load_from_factor_uses_target_variable_domain_size`](test_algorithms_maxsum.py#L419)

- Creates `v1` with `Variable('v1', VariableDomain('d1', '', [1, 2, 3, 5]))`.
- Creates `v2` with `Variable('v2', VariableDomain('d2', '', [1, 2]))`.
- Captures `relation_from_str('f1', 'v1 * 0.5 + v2', [v1, v2])` in `f1`.
- Creates `cf1` with `FactorComputationNode(f1)`.

Checks that `communication_load(cf1, 'v1')` equals `HEADER_SIZE + UNIT_SIZE * 4` and `communication_load(cf1, 'v2')` equals `HEADER_SIZE + UNIT_SIZE * 2`.

### [`test_communication_load_from_factor_rejects_unknown_target`](test_algorithms_maxsum.py#L429)

Creates `v1` with `Variable('v1', VariableDomain('d1', '', [1, 2, 3, 5]))`, captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, and creates `cf1` with `FactorComputationNode(f1)`.

Checks that `communication_load(cf1, 'unknown')` raises `ValueError` with a message matching `'Could not find variable'`.

### [`test_communication_load_rejects_invalid_computation_node`](test_algorithms_maxsum.py#L438)

Checks that `communication_load(object(), 'f1')` raises `ValueError` with a message matching `'maxsum communication_load only supports'`.

### [`test_maxsum_message_properties`](test_algorithms_maxsum.py#L443)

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

### [`test_maxsum_message_serializes_integer_keys`](test_algorithms_maxsum.py#L456)

Creates `msg` with `MaxSumMessage({1: 10, 2: 20})`, captures `json.dumps(simple_repr(msg))` in `msg_json`, and reconstructs `msg2` from `json.loads(msg_json)`.

Checks that `msg` equals `msg2`.

### [`test_unary_factor_sends_initial_message_when_leaf_start_messages_enabled`](test_algorithms_maxsum.py#L465)

- Creates `v1` with `Variable('v1', VariableDomain('d1', '', [1, 2]))`.
- Captures `relation_from_str('f1', 'v1 * 0.5', [v1])` in `f1`.
- Captures `_factor_computation(f1, params={'start_messages': 'leafs'})` in `computation`.
- Calls `computation.start()`.

Checks that `message_sender` is called exactly once with `'f1', 'v1', MaxSumMessage({1: 0.5, 2: 1.0}), None, None`.

### [`test_binary_factor_sends_initial_messages_to_all_variables_when_configured`](test_algorithms_maxsum.py#L479)

Creates `v2` with `Variable('v2', [0, 1])`, captures `relation_from_str('f1', 'abs(v1 - v2)', [v1, v2])` in `f1`, calls `computation.start()`, and creates `expected_message` with `MaxSumMessage({0: 0, 1: 0})`.

Checks that `message_sender` receives `[call('f1', 'v1', expected_message, None, None), call('f1', 'v2', expected_message, None, None)]` in any order and the call count of `message_sender` equals `2`.

### [`test_factor_cycle_sends_costs_to_all_variables`](test_algorithms_maxsum.py#L500)

- Captures `relation_from_str('f1', 'abs(v1 - v2)', [v1, v2])` in `f1`.
- Captures `_factor_computation(f1)` in `computation`.
- Calls `computation.on_new_cycle({'v2': (MaxSumMessage({0: 0, 1: 0}), 0)}, 1)`.
- Creates `expected_message` with `MaxSumMessage({0: 0, 1: 0})`.

The test checks the following.

- `message_sender` receives `[call('f1', 'v1', expected_message, None, None), call('f1', 'v2', expected_message, None, None)]` in any order.
- The call count of `message_sender` equals `2`.
- `computation._costs` equals `{'v2': {0: 0, 1: 0}}`.
- The `'v1'` entry in `computation._prev_messages` equals `({0: 0, 1: 0}, 1)`.
- The `'v2'` entry in `computation._prev_messages` equals `({0: 0, 1: 0}, 1)`.

### [`test_factor_cycle_applies_damping_before_sending_message`](test_algorithms_maxsum.py#L524)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Captures `relation_from_str('f1', 'v1 + v2', [v1, v2])` in `f1`.
- Captures `_factor_computation(f1, params={'damping': 0.5, 'damping_nodes': 'factors'})` in `computation`.
- Calls `computation.on_new_cycle({'v2': (MaxSumMessage({0: 0, 1: 0}), 0)}, 1)`.

The test checks the following.

- `message_sender` receives `[call('f1', 'v1', MaxSumMessage({0: 1.0, 1: 1.5}), None, None), call('f1', 'v2', MaxSumMessage({0: 0.0, 1: 0.5}), None, None)]` in any order.
- The call count of `message_sender` equals `2`.
- The `'v1'` entry in `computation._prev_messages` equals `({0: 1.0, 1: 1.5}, 1)`.

### [`test_factor_cycle_suppresses_stable_message_after_same_count`](test_algorithms_maxsum.py#L549)

- Captures `_factor_computation(f1)` in `computation`.
- Sets `computation._prev_messages['v1']` to `({0: 0, 1: 0}, SAME_COUNT)`.
- Sets `computation._prev_messages['v2']` to `({0: 0, 1: 0}, SAME_COUNT)`.
- Calls `computation.on_new_cycle({'v2': (MaxSumMessage({0: 0, 1: 0}), 0)}, 1)`.

Checks that `message_sender` receives no calls.

### [`test_factor_auto_stops_after_stable_cycle`](test_algorithms_maxsum.py#L564)

- Captures `_factor_computation(f1, params={'auto_stop': 1})` in `computation`.
- Calls `computation.start()`.
- Sets `computation._prev_messages['v2']` to `({0: 0, 1: 0}, SAME_COUNT)`.
- Calls `computation.on_new_cycle({'v2': (MaxSumMessage({0: 0, 1: 0}), 0)}, 1)`.

The test checks the following.

- `computation.is_running` evaluates to true.
- `computation._stable_cycle_count` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `message_sender` receives no calls.

### [`test_factor_auto_stop_waits_for_configured_stable_cycles`](test_algorithms_maxsum.py#L585)

- Captures `_factor_computation(f1, params={'auto_stop': 1, 'stable_cycles': 2})` in `computation`.
- Calls `computation.start()`.
- Sets `computation._prev_messages['v2']` to `({0: 0, 1: 0}, SAME_COUNT)`.
- Calls `computation.on_new_cycle({'v2': (MaxSumMessage({0: 0, 1: 0}), 0)}, 1)`.

Checks that `computation.is_running` evaluates to true, `computation._stable_cycle_count` equals `1`, and `computation.finished` receives no calls.

Calls `computation.on_new_cycle({'v2': (MaxSumMessage({0: 0, 1: 0}), 0)}, 2)`.
Checks that `computation.is_running` evaluates to true, `computation._stable_cycle_count` equals `2`, and `computation.finished` is called exactly once with no arguments.

### [`test_variable_sends_initial_leaf_message_on_start`](test_algorithms_maxsum.py#L613)

Creates `variable` with `Variable('v1', [0, 1], initial_value=1)`, captures `_variable_computation(variable, ['f1'])` in `computation`, sets `computation.message_sender` from `message_sender`, and calls `computation.start()`.

Checks that the selected value of `computation` equals `1` and `message_sender` is called exactly once with `'v1', 'f1', MaxSumMessage({0: 0.0, 1: 0.0}), None, None`.

### [`test_variable_sends_integrated_costs_on_start`](test_algorithms_maxsum.py#L627)

- Creates `variable` with `VariableWithCostFunc('v1', [0, 1, 2], lambda value: value * 2)`.
- Captures `_variable_computation(variable, ['f1'])` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation.start()`.

Checks that the selected value of `computation` equals `0`, the current cost of `computation` equals `0`, and `message_sender` is called exactly once with `'v1', 'f1', MaxSumMessage({0: -2.0, 1: 0.0, 2: 2.0}), None, None`.

### [`test_variable_cycle_selects_value_and_sends_costs_to_all_factors`](test_algorithms_maxsum.py#L642)

- Creates `variable` with `VariableWithCostFunc('v1', [0, 1], lambda value: value * 2)`.
- Captures `_variable_computation(variable, ['f1', 'f2'])` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation.on_new_cycle({'f1': (MaxSumMessage({0: 5, 1: 0}), 0)}, 1)`.

The test checks the following.

- `computation.costs` equals `{'f1': {0: 5, 1: 0}}`.
- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `2`.
- `message_sender` receives `[call('v1', 'f1', MaxSumMessage({0: -1.0, 1: 1.0}), None, None), call('v1', 'f2', MaxSumMessage({0: 1.5, 1: -1.5}), None, None)]` in any order.
- The call count of `message_sender` equals `2`.

### [`test_variable_cycle_applies_damping_before_sending_message`](test_algorithms_maxsum.py#L663)

- Captures `_variable_computation(variable, ['f1', 'f2'], params={'damping': 0.5, 'damping_nodes': 'vars'})` in `computation`.
- Sets `computation._prev_messages['f1']` to `({0: 0, 1: 0}, SAME_COUNT)`.
- Sets `computation._prev_messages['f2']` to `({0: 2, 1: 2}, 1)`.
- Calls `computation.on_new_cycle({'f1': (MaxSumMessage({0: 4, 1: 0}), 0)}, 1)`.

Checks that `message_sender` is called exactly once with `'v1', 'f2', MaxSumMessage({0: 2.0, 1: 0.0}), None, None` and the `'f2'` entry in `computation._prev_messages` equals `({0: 2.0, 1: 0.0}, 1)`.

### [`test_factor_stops_at_stop_cycle_before_sending_next_messages`](test_algorithms_maxsum.py#L681)

- Captures `relation_from_str('f1', 'abs(v1 - v2)', [v1, v2])` in `f1`.
- Captures `_factor_computation(f1, params={'stop_cycle': 1})` in `computation`.
- Calls `computation.start()`.
- Calls `computation.on_new_cycle({'v2': (MaxSumMessage({0: 0, 1: 0}), 0)}, 1)`.

Checks that `computation.is_running` evaluates to false and `message_sender` receives no calls.

### [`test_variable_stops_at_stop_cycle_after_selecting_final_value`](test_algorithms_maxsum.py#L697)

- Captures `_variable_computation(variable, ['f1', 'f2'], params={'stop_cycle': 1})` in `computation`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation.start()`.
- Calls `computation.on_new_cycle({'f1': (MaxSumMessage({0: 5, 1: 0}), 0)}, 1)`.

Checks that the selected value of `computation` equals `1`, `computation.is_running` evaluates to false, and `message_sender` receives no calls.

### [`test_variable_cycle_suppresses_stable_message_after_same_count`](test_algorithms_maxsum.py#L714)

- Captures `_variable_computation(variable, ['f1', 'f2'])` in `computation`.
- Sets `computation._prev_messages['f1']` to `({0: 0.0, 1: 0.0}, SAME_COUNT)`.
- Sets `computation._prev_messages['f2']` to `({0: 0.0, 1: 0.0}, SAME_COUNT)`.
- Calls `computation.on_new_cycle({'f1': (MaxSumMessage({0: 0, 1: 0}), 0)}, 1)`.

Checks that `message_sender` receives no calls.

### [`test_variable_auto_stop_requires_stable_selected_value`](test_algorithms_maxsum.py#L727)

- Captures `_variable_computation(variable, ['f1'], params={'auto_stop': 1})` in `computation`.
- Calls `computation.start()`.
- Sets `computation._prev_messages['f1']` to `({0: 0.0, 1: 0.0}, SAME_COUNT)`.
- Calls `computation.on_new_cycle({'f1': (MaxSumMessage({0: 5, 1: 0}), 0)}, 1)`.

The test checks the following.

- `computation.is_running` evaluates to true.
- The selected value of `computation` equals `1`.
- `computation._stable_cycle_count` equals `0`.
- `computation.finished` receives no calls.

Calls `computation.on_new_cycle({'f1': (MaxSumMessage({0: 5, 1: 0}), 0)}, 2)`.
The test checks the following.

- `computation.is_running` evaluates to true.
- The selected value of `computation` equals `1`.
- `computation._stable_cycle_count` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `message_sender` receives no calls.
