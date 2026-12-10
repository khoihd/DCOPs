# DPOP computations

Covers utility aggregation and projection, assignment propagation down the pseudotree, and min/max behavior. [test_algorithms_dpop.py](test_algorithms_dpop.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_dpop.py`.

## Tests

### [`test_communication_load_not_implemented`](test_algorithms_dpop.py#L45)

Checks that `dpop.communication_load()` raises `NotImplementedError` with a message matching `'communication_load'`.

### [`test_build_computation_factory_creates_dpop_algo`](test_algorithms_dpop.py#L50)

Creates `variable` with `Variable('x0', ['a', 'b'])` and captures `dpop.build_computation(dpop_computation_def(variable, [], []))` in `computation`.

The test checks the following.

- `computation` is an instance of `dpop.DpopAlgo`.
- `computation.variable` equals `variable`.
- `computation` is the root.
- `computation` is a leaf.

### [`test_memory_footprint_estimate_root`](test_algorithms_dpop.py#L60)

Constructs a root with one child and a two-value domain. Its footprint estimate is two entries, one per local value.

### [`test_memory_footprint_estimate_parent_separator`](test_algorithms_dpop.py#L69)

Gives the computation a three-value domain and a local relation with its two-value parent. It expects six entries, the product of the local and parent domain sizes.

### [`test_memory_footprint_estimate_parent_and_pseudo_parent_separator`](test_algorithms_dpop.py#L80)

Includes a parent and a pseudo-parent in the separator. All three domain sizes enter the estimate, producing `2 × 3 × 5 = 30` entries.

### [`test_memory_footprint_estimate_rejects_invalid_node_type`](test_algorithms_dpop.py#L97)

Checks that `dpop.memory_footprint_estimate(object())` raises `ValueError` with a message matching `'PseudoTreeComputation'`.

### [`test_memory_footprint_estimate_requires_separator_variable_in_constraints`](test_algorithms_dpop.py#L102)

Wires `x0` as a parent but leaves the computation without a constraint mentioning `x0`. Footprint estimation must raise a `ValueError` identifying the missing separator variable.

### [`test_dpop_message_util_size`](test_algorithms_dpop.py#L113)

Creates `variable` with `Variable('x0', ['a', 'b'])`, creates `util` with `NAryMatrixRelation([variable], np.array([2, 4]))`, and creates `message` with `DpopMessage('UTIL', util)`.

The test checks the following.

- The type of `message` equals `'UTIL'`.
- `message.content` equals `util`.
- The size of `message` equals `2`.
- `str(message)` equals `f'DpopMessage(UTIL, {util})'`.

### [`test_dpop_message_value_size`](test_algorithms_dpop.py#L124)

Creates `variable` with `Variable('x0', ['a', 'b'])` and creates `message` with `DpopMessage('VALUE', ([variable], ['b']))`.

Checks that the type of `message` equals `'VALUE'`, `message.content` equals `([variable], ['b'])`, and the size of `message` equals `2`.

### [`test_constructor_filters_descendant_constraints_without_removing_from_copy`](test_algorithms_dpop.py#L159)

- Creates `parent_relation` with `NAryMatrixRelation([x0, x1], name='parent_relation')`.
- Creates `own_relation` with `NAryMatrixRelation([x1], name='own_relation')`.
- Creates `pseudo_child_relation` with `NAryMatrixRelation([x1, x3], name='pseudo_child_relation')`.
- Creates `computation` with `dpop.DpopAlgo(dpop_computation_def(x1, constraints=[parent_relation, child_relation, own_relation, pseudo_child_relation], links=[PseudoTreeLink('parent', x1.name, x0.name), PseudoTreeLink('children', x1.name, x2.name), PseudoTreeLink('pseudo_children', x1.name, x3.name)]))`.

Checks that `computation._constraints` equals `[own_relation, parent_relation]`.

### [`test_constructor_orders_local_constraints_by_join_size`](test_algorithms_dpop.py#L192)

Passes ternary, binary, and unary costs to the constructor in a different order from their join sizes. The computation must store them in unary, binary, then ternary order.

### [`test_stop_condition_changes_after_value_selection`](test_algorithms_dpop.py#L219)

Checks the stopping predicate before and after selecting a value. The computation must report `ALGO_CONTINUE` before selection and `ALGO_STOP` after selecting `a`.

### [`test_select_value_and_finish_stops_and_marks_finished`](test_algorithms_dpop.py#L230)

Completes a DPOP computation with value `b` and cost `12.5`. It must record both values, call `stop` exactly once, and signal `finished` exactly once.

### [`test_root_leaf_selects_optimal_value_from_local_constraint`](test_algorithms_dpop.py#L244)

- Creates `x0` with `Variable('x0', ['a', 'b'])`.
- Creates `unary_relation` with `NAryMatrixRelation([x0], np.array([5, 1]), name='unary')`.
- Creates `computation` with `dpop.DpopAlgo(dpop_computation_def(x0, [unary_relation], [], mode='min'))`.
- Calls `computation.on_start()`.

The test checks the following.

- The selected value of `computation` equals `'b'`.
- The current cost of `computation` equals `1.0`.
- `computation.stop` is called exactly once with no arguments.
- `computation.finished` is called exactly once with no arguments.

### [`test_root_leaf_selects_optimal_value_from_variable_cost`](test_algorithms_dpop.py#L261)

Creates `x0` with `VariableWithCostFunc('x0', ['a', 'b'], lambda value: 5 if value == 'a' else 1)`, creates `computation` with `dpop.DpopAlgo(dpop_computation_def(x0, [], [], mode='min'))`, and calls `computation.on_start()`.

The test checks the following.

- The selected value of `computation` equals `'b'`.
- The current cost of `computation` equals `1.0`.
- `computation.stop` is called exactly once with no arguments.
- `computation.finished` is called exactly once with no arguments.

### [`test_unexpected_util_sender_raises`](test_algorithms_dpop.py#L277)

- Creates `x1` with `Variable('x1', ['a', 'b'])`.
- Creates `x2` with `Variable('x2', ['a', 'b'])`.
- Creates `computation` with `dpop.DpopAlgo(dpop_computation_def(x0, constraints=[], links=[PseudoTreeLink('children', x0.name, x1.name)]))`.
- Creates `util` with `NAryMatrixRelation([x0], np.array([0, 1]))`.

Checks that `computation._on_util_message(x2.name, DpopMessage('UTIL', util), 0)` raises `ValueError` with a message matching `'not in list'`.

### [`test_intermediate_node_sends_util_after_child_message`](test_algorithms_dpop.py#L294)

- Creates `x1` with `Variable('x1', ['a', 'b'])`.
- Creates `x2` with `Variable('x2', ['a', 'b'])`.
- Creates `computation` with `dpop.DpopAlgo(dpop_computation_def(x1, constraints=[parent_relation], links=[PseudoTreeLink('parent', x1.name, x0.name), PseudoTreeLink('children', x1.name, x2.name)]))`.
- Calls `computation._on_util_message(x2.name, DpopMessage('UTIL', child_util), 0)`.

The test checks the following.

- `computation._waited_children` equals an empty list.
- `computation._children_separator` equals `{x2.name: [x1]}`.
- `sender.util_sender_var` equals `x1.name`.
- `sender.util_dest_var` equals `x0.name`.
- The ordered scope of `sender.util_msg_data` equals `[x0]`.
- `sender.util_msg_data('a')` equals `11`.
- `sender.util_msg_data('b')` equals `14`.

### [`test_intermediate_node_carries_child_util_ancestor_context`](test_algorithms_dpop.py#L326)

- Creates `x1` with `Variable('x1', [0, 1])`.
- Creates `x2` with `Variable('x2', [0, 1])`.
- Creates `computation` with `dpop.DpopAlgo(dpop_computation_def(x1, constraints=[parent_relation], links=[PseudoTreeLink('parent', x1.name, x0.name), PseudoTreeLink('children', x1.name, x2.name)]))`.
- Calls `computation._on_util_message(x2.name, DpopMessage('UTIL', child_util), 0)`.

The test checks the following.

- `computation._children_separator` equals `{x2.name: [x1, x0]}`.
- `sender.util_sender_var` equals `x1.name`.
- `sender.util_dest_var` equals `x0.name`.
- The ordered scope of `sender.util_msg_data` equals `[x0]`.
- `sender.util_msg_data(0)` equals `7`.
- `sender.util_msg_data(1)` equals `13`.

### [`test_value_message_preserves_child_separator_order`](test_algorithms_dpop.py#L359)

Creates `x1` with `Variable('x1', ['a', 'b'])`, creates `x2` with `Variable('x2', ['child'])`, creates `x3` with `Variable('x3', [10, 20])`, and calls `computation._on_value_message(x0.name, msg, 0)`.

Checks that `sender.value_dest_var` equals `x2.name` and `sender.value_msg_data` equals `([x1, x3, x0], ['b', 20, 0])`.

## `TestAlgoExampleTwoVars`

### [`test_onstart_two_vars`](test_algorithms_dpop.py#L424)

Calls `self.a0.on_start()`.
The test checks the following.

- `self.a0` is the root.
- `self.a0` is not a leaf.
- `self.sender0.util_msg_data` is `None`.
- `self.sender0.value_msg_data` is `None`.

Calls `self.a1.on_start()`.
The test checks the following.

- `self.a1` is a leaf.
- `self.a1` is not the root.
- `self.sender1.util_sender_var` equals `'x1'`.
- `self.sender1.util_dest_var` equals `'x0'`.
- The ordered scope of `self.sender1.util_msg_data` equals `[self.x0]`.
- `self.sender1.util_msg_data('a')` equals `2`.
- `self.sender1.util_msg_data('b')` equals `4`.

### [`test_on_util_root_two_vars`](test_algorithms_dpop.py#L443)

Calls `self.a0.on_start()`, calls `self.a1.on_start()`, calls `self.a0._on_util_message(self.x1.name, msg, 0)`, and creates `msg` with `DpopMessage('VALUE', ([self.x0], ['b']))`.

The test checks the following.

- `self.sender0.value_sender_var` equals `'x0'`.
- `self.sender0.value_dest_var` equals `'x1'`.
- `self.sender0.value_msg_data` equals `msg.content`.
- The selected value of `self.a0` equals `'b'`.
- The current cost of `self.a0` equals `4.0`.

### [`test_value_leaf_two_vars`](test_algorithms_dpop.py#L463)

Calls `self.a0.on_start()`, calls `self.a1.on_start()`, creates `msg` with `DpopMessage('VALUE', ([self.x0], ['b']))`, and calls `self.a1._on_value_message(self.x0.name, msg, 0)`.

Checks that the selected value of `self.a1` equals `'a'` and the current cost of `self.a1` equals `4.0`.

## `TestAlgoExampleThreeVars`

### [`test_on_start`](test_algorithms_dpop.py#L522)

Calls `self.a0.on_start()`.
The test checks the following.

- `self.a0` is the root.
- `self.a0` is not a leaf.
- `self.a0._waited_children` equals `['x1', 'x2']`.
- `self.sender0.util_msg_data` is `None`.
- `self.sender0.value_msg_data` is `None`.

Calls `self.a1.on_start()`.
The test checks the following.

- `self.sender1.util_sender_var` equals `'x1'`.
- `self.sender1.util_dest_var` equals `'x0'`.
- The ordered scope of `self.sender1.util_msg_data` equals `[self.x0]`.
- `self.sender1.util_msg_data('a')` equals `2`.
- `self.sender1.util_msg_data('b')` equals `3`.

Calls `self.a2.on_start()`.
The test checks the following.

- `self.sender2.util_sender_var` equals `'x2'`.
- `self.sender2.util_dest_var` equals `'x0'`.
- The ordered scope of `self.sender2.util_msg_data` equals `[self.x0]`.
- `self.sender2.util_msg_data('a')` equals `5`.
- `self.sender2.util_msg_data('b')` equals `3`.

### [`test_on_util_root_two_vars`](test_algorithms_dpop.py#L548)

Calls `self.a0.on_start()`, calls `self.a1.on_start()`, creates `msg` with `DpopMessage('UTIL', u1_0)`, and calls `self.a0._on_util_message(self.x1.name, msg, 0)`.
Checks that `self.sender0.value_msg_data` is `None`, `self.sender0.util_msg_data` is `None`, and `self.a0._waited_children` equals `['x2']`.

Creates `u2_0` with `NAryMatrixRelation([self.x0], np.array([5, 3]))`, creates `msg` with `DpopMessage('UTIL', u2_0)`, and calls `self.a0._on_util_message(self.x2.name, msg, 0)`.
The test checks the following.

- `self.sender0.value_msg_data` equals `([self.x0], ['a'])`.
- `{'x1', 'x2'}` contains `self.sender0.value_dest_var`.
- The selected value of `self.a0` equals `'a'`.
- The current cost of `self.a0` equals `7.0`.

### [`test_value_leaf_two_vars`](test_algorithms_dpop.py#L575)

Calls `self.a0.on_start()`, calls `self.a1.on_start()`, calls `self.a2.on_start()`, and calls `self.a1._on_value_message(self.x0.name, msg, 0)`.
Checks that the selected value of `self.a1` equals `'b'` and the current cost of `self.a1` equals `2.0`.

Creates `msg` with `DpopMessage('VALUE', ([self.x0], ['a']))` and calls `self.a2._on_value_message(self.x0.name, msg, 0)`.
Checks that the selected value of `self.a2` equals `'a'` and the current cost of `self.a2` equals `5.0`.

## `TestSmartLightSample`

### [`test_4variables`](test_algorithms_dpop.py#L592)

Creates `l1` with `Variable('l1', list(range(10)))`, creates `l2` with `Variable('l2', list(range(10)))`, creates `l3` with `Variable('l3', list(range(10)))`, and creates `y1` with `Variable('y1', list(range(10)))`.
Checks that `scene_rel(9, 6, 0, 5)` equals `0` and `scene_rel(3, 6, 0, 5)` equals `10000`.

Captures `pydcop.dcop.relations.join(scene_rel, cost_l3)` in `joined`.
Checks that `joined(9, 6, 0, 5)` equals `0` and `joined(3, 6, 0, 5)` equals `10000`.

Captures `pydcop.dcop.relations.projection(joined, l3, 'min')` in `util`.
Checks that the ordered scope of `util` equals `[l1, l2, y1]`, `util(l1=9, l2=6, y1=5)` equals `0`, and `util(l1=3, l2=6, y1=5)` equals `5`.
