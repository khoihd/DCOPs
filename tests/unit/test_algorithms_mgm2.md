# MGM2 computations

Covers two-variable improvement offers, answers and gains, and how each protocol phase handles incoming messages. [test_algorithms_mgm2.py](test_algorithms_mgm2.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_mgm2.py`.

## Tests

### [`test_communication_load`](test_algorithms_mgm2.py#L55)

- Creates `v2` with `Variable('v2', list(range(10)))`.
- Captures `constraint_from_str('c2', ' v1 == v3', [v1, v3])` in `c2`.
- Captures `constraint_from_str('c3', ' v1 == v4', [v1, v4])` in `c3`.
- Creates `v1_node` with `VariableComputationNode(v1, [c1, c2, c3])`.

Checks that `mgm2.UNIT_SIZE * 10 * 10 * 3 + mgm2.HEADER_SIZE` equals `mgm2.communication_load(v1_node, 'v2')`.

### [`test_memory_footprint_estimate_one_constraint`](test_algorithms_mgm2.py#L70)

- Creates `v2` with `Variable('v2', list(range(10)))`.
- Creates `v3` with `Variable('v3', list(range(10)))`.
- Captures `constraint_from_str('c1', ' v1 + v2 == v3', [v1, v2, v3])` in `c1`.
- Creates `v1_node` with `VariableComputationNode(v1, [c1])`.

Checks that `mgm2.memory_footprint_estimate(v1_node)` equals `mgm2.UNIT_SIZE * 2 * 2`.

### [`test_memory_footprint_estimate_two_constraints`](test_algorithms_mgm2.py#L81)

- Captures `constraint_from_str('c1', ' v1 == v2', [v1, v2])` in `c1`.
- Captures `constraint_from_str('c2', ' v1 == v3', [v1, v3])` in `c2`.
- Captures `constraint_from_str('c3', ' v1 == v4', [v1, v4])` in `c3`.
- Creates `v1_node` with `VariableComputationNode(v1, [c1, c2, c3])`.

Checks that `mgm2.memory_footprint_estimate(v1_node)` equals `mgm2.UNIT_SIZE * 3 * 2`.

### [`test_memory_footprint_estimate_uses_exact_variable_names`](test_algorithms_mgm2.py#L95)

- Creates `v1` with `Variable('v1', list(range(10)))`.
- Creates `v10` with `Variable('v10', list(range(10)))`.
- Captures `constraint_from_str('c1', ' v1 == v10', [v1, v10])` in `c1`.
- Creates `v10_node` with `VariableComputationNode(v10, [c1])`.

Checks that `mgm2.memory_footprint_estimate(v10_node)` equals `mgm2.UNIT_SIZE * 2`.

### [`test_offer_message_equality_includes_offer_flag`](test_algorithms_mgm2.py#L104)

Checks that `Mgm2OfferMessage({}, False)` equals `Mgm2OfferMessage({}, False)`, `Mgm2OfferMessage({}, True)` equals `Mgm2OfferMessage({}, True)`, and `Mgm2OfferMessage({}, False)` differs from `Mgm2OfferMessage({}, True)`.

### [`test_no_neighbors`](test_algorithms_mgm2.py#L110)

- Creates `x1` with `Variable('x1', list(range(10)))`.
- Captures `constraint_from_str('cost_x1', 'x1 *2 ', [x1])` in `cost_x1`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [cost_x1]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Captures `computation._compute_best_value()` in `(vals, cost)`.

Checks that `cost` equals `18` and `set(vals)` equals `{9}`.

Calls `computation.on_start()`.
Checks that `computation.value_selection` is called exactly once with `9, 18`, `computation.finished` is called exactly once with no arguments, and `computation.stop` is called exactly once with no arguments.

### [`test_send_value_sends_initial_value_before_stop_cycle`](test_algorithms_mgm2.py#L134)

- Creates `x2` with `Variable('x2', [0, 1])`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [c1]), AlgorithmDef.build_with_default_param('mgm2', params={'stop_cycle': 1})))`.
- Calls `computation.value_selection(0, 0)`.
- Captures `computation._send_value()` in `sent`.

The test checks the following.

- `sent` is the same object as `True`.
- `computation.cycle_count` equals `1`.
- `computation.finished` receives no calls.
- `message_sender` is called exactly once with `'x1', 'x2', Mgm2ValueMessage(0), None, None`.

### [`test_send_value_stops_at_stop_cycle_without_posting`](test_algorithms_mgm2.py#L159)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [c1]), AlgorithmDef.build_with_default_param('mgm2', params={'stop_cycle': 1})))`.
- Calls `computation.value_selection(0, 0)`.
- Calls `computation.new_cycle()`.
- Captures `computation._send_value()` in `sent`.

The test checks the following.

- `sent` is the same object as `False`.
- `computation.cycle_count` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `message_sender` receives no calls.

### [`test_handle_gain_messages_does_not_enter_value_state_after_stop_cycle`](test_algorithms_mgm2.py#L185)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [c1]), AlgorithmDef.build_with_default_param('mgm2', params={'stop_cycle': 1})))`.
- Calls `computation.value_selection(0, 0)`.
- Calls `computation.new_cycle()`.
- Calls `computation._handle_gain_messages()`.

The test checks the following.

- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `computation._enter_state` receives no calls.
- `message_sender` receives no calls.

### [`test_no_neighbors_uses_integrated_variable_cost`](test_algorithms_mgm2.py#L212)

- Creates `x1` with `VariableWithCostFunc('x1', list(range(5)), lambda x: abs(x - 3))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, []), AlgorithmDef.build_with_default_param('mgm2')))`.
- Captures `computation._compute_best_value()` in `(vals, cost)`.

Checks that `vals` equals `[3]` and `cost` equals `0`.

### [`test_compute_cost_includes_integrated_variable_cost_once`](test_algorithms_mgm2.py#L228)

- Creates `x1` with `VariableWithCostFunc('x1', [0, 1], lambda x: 10 if x == 1 else 0)`.
- Creates `x2` with `VariableWithCostFunc('x2', [0, 1], lambda x: 5 if x == 1 else 0)`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.

Checks that `computation._compute_cost(**{'x1': 1, 'x2': 1})` equals `17`.

## `TestsValueComputation`

### [`test_best_unary`](test_algorithms_mgm2.py#L247)

- Creates `phi` with `UnaryFunctionRelation('phi', x, lambda x_: 1 if x_ in [0, 2, 3] else 0)`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation.__value__` to `0`.
- Captures `computation._compute_best_value()` in `(bests, best)`.

Checks that `best` equals `0` and `bests` equals `[1, 4]`.

### [`test_binary_func_min`](test_algorithms_mgm2.py#L263)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._neighbors_values['x2']` to `1`.
- Captures `computation._compute_best_value()` in `(bests, best)`.

Checks that `bests` equals `[0]` and `best` equals `1`.

### [`test_binary_func_max`](test_algorithms_mgm2.py#L284)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation._neighbors_values['x2']` to `1`.
- Captures `computation._compute_best_value()` in `(bests, best)`.

Checks that `bests` equals `[1]` and `best` equals `2`.

### [`test_3_ary_func_min`](test_algorithms_mgm2.py#L304)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._neighbors_values['x2']` to `1`.
- Sets `computation._neighbors_values['x3']` to `1`.
- Captures `computation._compute_best_value()` in `(bests, best)`.

Checks that `bests` equals `[0]` and `best` equals `2`.

### [`test_3_ary_func_max`](test_algorithms_mgm2.py#L326)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation._neighbors_values['x2']` to `1`.
- Sets `computation._neighbors_values['x3']` to `1`.
- Captures `computation._compute_best_value()` in `(bests, best)`.

Checks that `bests` equals `[1]` and `best` equals `3`.

## `TestsCostComputation`

### [`test_unary_function_relation`](test_algorithms_mgm2.py#L350)

- Creates `x` with `Variable('x', list(range(5)))`.
- Creates `phi` with `UnaryFunctionRelation('phi', x, lambda x_: 1 if x_ in [0, 2, 3] else 0)`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation.__value__` to `0`.

Checks that `computation._compute_cost(**{'x': 0})` equals `1`.

### [`test_binary_func`](test_algorithms_mgm2.py#L368)

- Creates `x1` with `Variable('x1', list(range(2)))`.
- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.

The test checks the following.

- `computation._compute_cost(**{'x1': 0, 'x2': 0})` equals `0`.
- `computation._compute_cost(**{'x1': 0, 'x2': 1})` equals `1`.
- `computation._compute_cost(**{'x1': 1, 'x2': 0})` equals `1`.
- `computation._compute_cost(**{'x1': 1, 'x2': 1})` equals `2`.

### [`test_3_ary_func`](test_algorithms_mgm2.py#L387)

- Creates `x1` with `Variable('x1', list(range(2)))`.
- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `x3` with `Variable('x3', [1])`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.

The test checks the following.

- `computation._compute_cost(**{'x1': 0, 'x2': 0, 'x3': 1})` equals `1`.
- `computation._compute_cost(**{'x1': 0, 'x2': 1, 'x3': 1})` equals `2`.
- `computation._compute_cost(**{'x1': 1, 'x2': 0, 'x3': 1})` equals `2`.
- `computation._compute_cost(**{'x1': 1, 'x2': 1, 'x3': 1})` equals `3`.

### [`test_current_local_cost_unary`](test_algorithms_mgm2.py#L407)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation.__value__` to `0`.
- Creates `computation2` with `Mgm2Computation(ComputationDef(VariableComputationNode(x, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation2.__value__` to `1`.

Checks that `computation._current_local_cost()` equals `1` and `computation2._current_local_cost()` equals `0`.

### [`test_current_local_cost_binary`](test_algorithms_mgm2.py#L433)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Creates `computation2` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation2.__value__` to `0`.
- Sets `computation2._neighbors_values['x2']` to `0`.

Checks that `computation._current_local_cost()` equals `1` and `computation2._current_local_cost()` equals `0`.

### [`test_current_local_cost_3_ary`](test_algorithms_mgm2.py#L461)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Creates `computation2` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation2._neighbors_values['x2']` to `0`.
- Sets `computation2._neighbors_values['x3']` to `1`.

Checks that `computation._current_local_cost()` equals `2` and `computation2._current_local_cost()` equals `1`.

## `TestsChangeState`

### [`test_enter_value_state`](test_algorithms_mgm2.py#L494)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation._postponed_msg['value']` to `[('x2', Mgm2ValueMessage(5), 1)]`.
- Calls `computation._enter_state('value')`.

Checks that the protocol state of `computation` equals `'value'`, the `'value'` entry in `computation._postponed_msg` equals an empty list, and the `'x2'` entry in `computation._neighbors_values` equals `5`.

### [`test_enter_offer_state`](test_algorithms_mgm2.py#L520)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation._postponed_msg['offer']` to `[('x2', Mgm2OfferMessage({(1, 1): 5}, is_offering=True), 1)]`.
- Calls `computation._enter_state('offer')`.

Checks that the protocol state of `computation` equals `'offer'`, the `'offer'` entry in `computation._postponed_msg` equals an empty list, and `computation._offers` equals `[('x2', Mgm2OfferMessage({(1, 1): 5}, True))]`.

### [`test_enter_answer_state`](test_algorithms_mgm2.py#L549)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `x3` with `Variable('x3', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Calls `computation._enter_state('answer?')`.

Checks that the protocol state of `computation` equals `'answer?'`.

### [`test_enter_gain_state`](test_algorithms_mgm2.py#L570)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation._postponed_msg['gain']` to `[('x2', Mgm2GainMessage(3), 1)]`.
- Calls `computation._enter_state('gain')`.

Checks that the protocol state of `computation` equals `'gain'`, the `'gain'` entry in `computation._postponed_msg` equals an empty list, and the `'x2'` entry in `computation._neighbors_gains` equals `3`.

### [`test_enter_go_state`](test_algorithms_mgm2.py#L595)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `x3` with `Variable('x3', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Calls `computation._enter_state('go?')`.

Checks that the protocol state of `computation` equals `'go?'`.

## `TestsOffersComputations`

### [`test_compute_offers_min_mode`](test_algorithms_mgm2.py#L618)

Sets `computation._neighbors_values` to `{'x2': 0, 'x3': 0}`, sets `computation.__value__` to `0`, sets `computation.__cost__` to `2`, and captures `computation._compute_offers_to_send()` in `offers`.

Checks that `offers` equals `{(1, 0): 2, (1, 1): 1}`.

### [`test_compute_offers_max_mode`](test_algorithms_mgm2.py#L646)

Sets `computation._neighbors_values` to `{'x2': 0, 'x3': 0}`, sets `computation.__value__` to `1`, sets `computation.__cost__` to `0`, and captures `computation._compute_offers_to_send()` in `offers`.

Checks that `offers` equals `{(0, 0): -2, (0, 1): -2, (1, 1): -1}`.

### [`test_find_best_offer_min_mode_one_offerer`](test_algorithms_mgm2.py#L674)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Sets `computation.__cost__` to `3`.
- Captures `computation._find_best_offer([('x2', {(0, 0): 1, (0, 1): 5, (1, 0): 3})])` in `(bests, best_gain)`.
- Captures `computation._find_best_offer([('x2', {(0, 0): 1, (0, 1): 5, (1, 0): 6})])` in `(bests2, best_gain2)`.

The test checks the following.

- `bests` equals `[(0, 1, 'x2')]`.
- `best_gain` equals `6`.
- `set(bests2)` equals `{(0, 1, 'x2'), (1, 0, 'x2')}`.
- `best_gain2` equals `6`.

### [`test_find_best_offer_max_mode_one_offerer`](test_algorithms_mgm2.py#L717)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Sets `computation.__cost__` to `1`.
- Captures `computation._find_best_offer([('x2', {(0, 0): -1, (0, 1): -5, (1, 0): -3})])` in `(bests, best_gain)`.
- Captures `computation._find_best_offer([('x2', {(0, 0): -1, (0, 1): -5, (1, 0): -6})])` in `(bests2, best_gain2)`.

The test checks the following.

- `bests` equals `[(0, 1, 'x2')]`.
- `best_gain` equals `-6`.
- `set(bests2)` equals `{(0, 1, 'x2'), (1, 0, 'x2')}`.
- `best_gain2` equals `-6`.

### [`test_find_best_offer_max_mode_subtracts_shared_link_gain`](test_algorithms_mgm2.py#L763)

Creates `late` with `Variable('late', ['7', '1'])`, sets `computation.__value__` to `'7'`, sets `computation.__cost__` to `1`, and captures `computation._find_best_offer([('late', {('1', '1'): -9})])` in `(bests, best_gain)`.

Checks that `bests` equals `[('1', '1', 'late')]` and `best_gain` equals `-9`.

### [`test_find_best_offer_min_mode_2_offerers`](test_algorithms_mgm2.py#L793)

- Creates `x4` with `Variable('x4', list(range(2)))`.
- Sets `computation.__value__` to `0`.
- Sets `computation.__cost__` to `3`.
- Captures `computation._find_best_offer([('x2', {(0, 0): 1, (0, 1): 5, (1, 0): 3}), ('x4', {(1, 0): 7, (0, 1): 2, (1, 1): 3})])` in `(bests, best_gain)`.

Checks that `bests` equals `[(1, 0, 'x4')]` and `best_gain` equals `7`.

### [`test_find_best_offer_max_mode_2_offerers`](test_algorithms_mgm2.py#L834)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Sets `computation.__value__` to `0`.
- Sets `computation.__cost__` to `1`.
- Captures `computation._find_best_offer([('x2', {(0, 0): -1, (0, 1): -5, (1, 0): -3}), ('x4', {(1, 0): -5, (0, 1): -4, (1, 1): -3})])` in `(bests, best_gain)`.

Checks that `bests` equals `[(0, 1, 'x2')]` and `best_gain` equals `-6`.

## `TestsHandleMessage`

### [`test_value_not_all_neighbors_received`](test_algorithms_mgm2.py#L878)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation._state` to `'value'`.
- Calls `computation.on_value_msg('x2', Mgm2ValueMessage(0), 1)`.

Checks that the protocol state of `computation` equals `'value'` and the `'x2'` entry in `computation._neighbors_values` equals `0`.

### [`test_value_all_neighbors_received`](test_algorithms_mgm2.py#L899)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation.__value__` to `1`.
- Calls `computation.on_value_msg('x2', Mgm2ValueMessage(0), 1)`.

The test checks the following.

- The protocol state of `computation` equals `'offer'`.
- The `'x2'` entry in `computation._neighbors_values` equals `0`.
- `computation._potential_gain` equals `1`.
- `computation._potential_value` equals `0`.

- Creates `computation2` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation2.__value__` to `1`.
- Calls `computation2.on_value_msg('x2', Mgm2ValueMessage(0), 1)`.

The test checks the following.

- The protocol state of `computation2` equals `'offer'`.
- The `'x2'` entry in `computation2._neighbors_values` equals `0`.
- `computation2._potential_gain` equals `0`.
- `computation2._potential_value` equals `1`.

### [`test_offer_has_no_partner_yet`](test_algorithms_mgm2.py#L938)

- Creates `x3` with `Variable('x3', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._state` to `'offer'`.
- Calls `computation.on_offer_msg('x2', Mgm2OfferMessage(), 1)`.

Checks that the protocol state of `computation` equals `'offer'` and the length of `computation._offers` equals `1`.

Sets `(sender, offer)` from `computation._offers[0]`.
Checks that `sender` equals `'x2'` and `offer.is_offering` evaluates to false.

- Creates `computation2` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Calls `computation2.on_offer_msg('x2', Mgm2OfferMessage(), 1)`.
- Calls `computation2.on_offer_msg('x3', Mgm2OfferMessage(), 1)`.

Checks that the protocol state of `computation2` equals `'gain'`, the length of `computation2._offers` equals `2`, and `all((not offer.is_offering for _, offer in computation2._offers))` evaluates to true.

- Creates `computation3` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation3._state` to `'offer'`.
- Calls `computation3.on_offer_msg('x2', Mgm2OfferMessage({(1, 1): 8}, is_offering=True), 1)`.

Checks that the protocol state of `computation3` equals `'offer'` and the length of `computation3._offers` equals `1`.

Sets `(sender, offer)` from `computation3._offers[0]`.
Checks that `sender` equals `'x2'`, `offer.is_offering` evaluates to true, and `offer.offers` equals `{(1, 1): 8}`.

- Creates `computation4` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Calls `computation4.on_offer_msg('x2', Mgm2OfferMessage({(1, 1): 8}, is_offering=True), 1)`.
- Calls `computation4.on_offer_msg('x3', Mgm2OfferMessage(), 1)`.

Checks that the length of `computation4._offers` equals `2`.

Sets `(sender, offer)` from `computation4._offers[0]`.
The test checks the following.

- `sender` equals `'x2'`.
- `offer.is_offering` evaluates to true.
- `offer.offers` equals `{(1, 1): 8}`.
- The protocol state of `computation4` equals `'gain'`.
- `computation4._potential_gain` equals `8`.
- `computation4._potential_value` equals `1`.

### [`test_offer_already_has_partner`](test_algorithms_mgm2.py#L1020)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._state` to `'offer'`.
- Sets `computation._is_offerer` to `True`.
- Calls `computation.on_offer_msg('x2', Mgm2OfferMessage(), 1)`.

Checks that the protocol state of `computation` equals `'offer'` and the length of `computation._offers` equals `1`.

Sets `(sender, offer)` from `computation._offers[0]`.
Checks that `sender` equals `'x2'` and `offer.is_offering` evaluates to false.

- Creates `computation2` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Calls `computation2.on_offer_msg('x2', Mgm2OfferMessage(), 1)`.
- Calls `computation2.on_offer_msg('x3', Mgm2OfferMessage(), 1)`.

Checks that the protocol state of `computation2` equals `'answer?'`, the length of `computation2._offers` equals `2`, and `all((not offer.is_offering for _, offer in computation2._offers))` evaluates to true.

- Creates `computation3` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation3.__cost__` to `15`.
- Calls `computation3.on_offer_msg('x2', Mgm2OfferMessage({(1, 1): 8}, is_offering=True), 1)`.

Checks that the protocol state of `computation3` equals `'offer'` and the length of `computation3._offers` equals `1`.

Sets `(sender, offer)` from `computation3._offers[0]`.
The test checks the following.

- `sender` equals `'x2'`.
- `offer.is_offering` evaluates to true.
- `offer.offers` equals `{(1, 1): 8}`.
- `computation3._potential_gain` equals `0`.
- `computation3._potential_value` is `None`.

- Creates `computation4` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Calls `computation4.on_offer_msg('x2', Mgm2OfferMessage({(1, 1): 8}, is_offering=True), 1)`.
- Calls `computation4.on_offer_msg('x3', Mgm2OfferMessage(), 1)`.

Checks that the length of `computation4._offers` equals `2`.

Sets `(sender, offer)` from `computation4._offers[0]`.
The test checks the following.

- `sender` equals `'x2'`.
- `offer.is_offering` evaluates to true.
- `offer.offers` equals `{(1, 1): 8}`.
- The protocol state of `computation4` equals `'answer?'`.
- `computation4._potential_gain` equals `0`.
- `computation4._potential_value` is `None`.
- `computation4.message_sender` is called exactly once with `'x1', 'x2', Mgm2ResponseMessage(False), None, None`.

### [`test_response_accept`](test_algorithms_mgm2.py#L1108)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._potential_gain` to `9`.
- Sets `computation._potential_value` to `2`.
- Calls `computation.on_answer_msg('x3', Mgm2ResponseMessage(True, value=0, gain=10), 1)`.

Checks that the protocol state of `computation` equals `'gain'`, `computation._potential_gain` equals `10`, and `computation._potential_value` equals `0`.

### [`test_response_reject`](test_algorithms_mgm2.py#L1147)

- Creates `x3` with `Variable('x3', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._potential_value` to `2`.
- Calls `computation.on_answer_msg('x3', Mgm2ResponseMessage(False), 1)`.

The test checks the following.

- The protocol state of `computation` equals `'gain'`.
- `computation._potential_gain` equals `9`.
- `computation._potential_value` equals `2`.
- `computation._partner` equals `x3`.
- `computation._committed` evaluates to false.

### [`test_go_accept_no_postponed_value_message`](test_algorithms_mgm2.py#L1188)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._potential_gain` to `10`.
- Sets `computation._potential_value` to `0`.
- Calls `computation.on_go_msg('x3', Mgm2GoMessage(True), 1)`.

Checks that the protocol state of `computation` equals `'value'`.

Calls `self.test_clear_agent()`.
Checks that the selected value of `computation` equals `1`.

Sets `computation._can_move` to `True`, sets `computation._potential_value` to `0`, and calls `computation.on_go_msg('x3', Mgm2GoMessage(True), 1)`.
Checks that the selected value of `computation` equals `0`.

### [`test_go_accept_with_postponed_value_message`](test_algorithms_mgm2.py#L1233)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._potential_value` to `0`.
- Calls `computation.on_go_msg('x3', Mgm2GoMessage(True), 1)`.

The test checks the following.

- The protocol state of `computation` equals `'value'`.
- `computation._potential_gain` equals `0`.
- `computation._potential_value` is `None`.
- The neighbor-value mapping of `computation` equals `{'x2': 1}`.
- `computation._neighbors_gains` equals `dict()`.
- `computation._offers` equals an empty list.
- `computation._partner` is `None`.
- `computation.__nb_received_offers__` equals `0`.
- `computation._committed` evaluates to false.
- `computation._is_offerer` evaluates to false.
- `computation._can_move` evaluates to false.
- The selected value of `computation` equals `1`.

Sets `computation._state` to `'go?'`, sets `computation._potential_value` to `0`, and calls `computation.on_go_msg('x3', Mgm2GoMessage(True), 1)`.
Checks that the selected value of `computation` equals `0`.

### [`test_go_reject_no_postponed_value_message`](test_algorithms_mgm2.py#L1290)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._state` to `'go?'`.
- Calls `computation._handle_go_message('x3', Mgm2GoMessage(False))`.
- Calls `self.test_clear_agent()`.

Checks that the protocol state of `computation` equals `'value'` and `computation.__value__` equals `1`.

### [`test_go_reject_with_postponed_value_message`](test_algorithms_mgm2.py#L1327)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._potential_value` to `0`.
- Calls `computation.on_go_msg('x3', Mgm2GoMessage(False), 1)`.

The test checks the following.

- The protocol state of `computation` equals `'value'`.
- The protocol state of `computation` equals `'value'`.
- `computation._potential_gain` equals `0`.
- `computation._potential_value` is `None`.
- The neighbor-value mapping of `computation` equals `{'x2': 1}`.
- `computation._neighbors_gains` equals `dict()`.
- `computation._offers` equals an empty list.
- `computation._partner` is `None`.
- `computation.__nb_received_offers__` equals `0`.
- `computation._committed` evaluates to false.
- `computation._is_offerer` evaluates to false.
- `computation._can_move` evaluates to false.
- `computation.__value__` equals `1`.

### [`test_gain_not_all_received`](test_algorithms_mgm2.py#L1375)

- Creates `x2` with `Variable('x2', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._state` to `'gain'`.
- Calls `computation.on_gain_msg('x2', Mgm2GainMessage(5), 1)`.

Checks that `computation._neighbors_gains` equals `{'x2': 5}`.

### [`test_gain_all_received`](test_algorithms_mgm2.py#L1405)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._state` to `'gain'`.
- Sets `computation._neighbors_gains['x3']` to `2`.
- Calls `computation.on_gain_msg('x2', Mgm2GainMessage(5), 1)`.

Checks that the selected value of `computation` equals `1`, the protocol state of `computation` equals `'value'`, and the current cost of `computation` equals `1`.

Sets `computation._neighbors_gains['x3']` to `10`, sets `computation._potential_value` to `0`, and calls `computation.on_gain_msg('x2', Mgm2GainMessage(5), 1)`.
The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `1`.
- `computation._can_move` evaluates to true.
- The protocol state of `computation` equals `'go?'`.

Sets `computation._neighbors_gains['x3']` to `1`, sets `computation._potential_value` to `0`, and calls `computation.on_gain_msg('x2', Mgm2GainMessage(5), 1)`.
The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `1`.
- `computation._can_move` evaluates to false.
- The protocol state of `computation` equals `'go?'`.

Calls `self.test_clear_agent()`, sets `computation._potential_value` to `0`, and calls `computation.on_gain_msg('x2', Mgm2GainMessage(5), 1)`.
Checks that the selected value of `computation` equals `1`, the current cost of `computation` equals `1`, and the protocol state of `computation` equals `'value'`.

### [`test_clear_agent`](test_algorithms_mgm2.py#L1491)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi, psi]), AlgorithmDef.build_with_default_param('mgm2')))`.
- Sets `computation._is_offerer` to `True`.
- Sets `computation._can_move` to `True`.
- Calls `computation._clear_agent()`.

The test checks the following.

- `computation._potential_gain` equals `0`.
- The neighbor-value mapping of `computation` equals `dict()`.
- `computation._neighbors_gains` equals `dict()`.
- `computation._offers` equals an empty list.
- `computation._partner` is `None`.
- `computation.__nb_received_offers__` equals `0`.
- `computation._committed` evaluates to false.
- `computation._is_offerer` evaluates to false.
- `computation._can_move` evaluates to false.
- `computation._potential_value` is `None`.
- `computation.current_value` is a non-`None` value.

## Standalone tests

### [`test_gain_all_received_applies_better_unilateral_gain_in_max_mode`](test_algorithms_mgm2.py#L1545)

- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Sets `computation.__cost__` to `0`.
- Sets `computation._potential_value` to `1`.
- Calls `computation.on_gain_msg('x2', Mgm2GainMessage(-3), 1)`.

Checks that the selected value of `computation` equals `1`, the current cost of `computation` equals `4`, and the protocol state of `computation` equals `'value'`.

### [`test_committed_gain_uses_best_neighbor_gain_in_max_mode`](test_algorithms_mgm2.py#L1575)

- Creates `x1` with `Variable('x1', list(range(2)))`.
- Creates `x3` with `Variable('x3', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Calls `computation.on_gain_msg('x2', Mgm2GainMessage(-2), 1)`.

Checks that `computation._can_move` evaluates to true, the protocol state of `computation` equals `'go?'`, and `computation.message_sender` is called exactly once with `'x1', 'x3', Mgm2GoMessage(True), None, None`.

### [`test_committed_gain_rejects_better_neighbor_gain_in_max_mode`](test_algorithms_mgm2.py#L1609)

- Creates `x1` with `Variable('x1', list(range(2)))`.
- Creates `x3` with `Variable('x3', list(range(2)))`.
- Creates `computation` with `Mgm2Computation(ComputationDef(VariableComputationNode(x1, [phi]), AlgorithmDef.build_with_default_param('mgm2', mode='max')))`.
- Calls `computation.on_gain_msg('x2', Mgm2GainMessage(-2), 1)`.

Checks that `computation._can_move` evaluates to false, the protocol state of `computation` equals `'go?'`, and `computation.message_sender` is called exactly once with `'x1', 'x3', Mgm2GoMessage(False), None, None`.
