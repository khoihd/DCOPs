# Dynamic MaxSum computations

Checks how asynchronous factor-graph computations respond when an external value, relation, or set of neighbors changes. [test_algorithms_dynamic_maxsum.py](test_algorithms_dynamic_maxsum.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_dynamic_maxsum.py`.

## `DynamicFunctionFactorComputationTest`

### [`test_init`](test_algorithms_dynamic_maxsum.py#L65)

Captures `list(range(10))` in `domain`, creates `x1` with `Variable('x1', domain)`, creates `x2` with `Variable('x2', domain)`, and creates `f` with `DynamicFunctionFactorComputation(comp_def=_factor_comp_def(phi))`.

Checks that the name of `f` equals `'phi'`.

### [`test_change_function_name`](test_algorithms_dynamic_maxsum.py#L78)

Captures `list(range(10))` in `domain`, creates `x2` with `Variable('x2', domain)`, creates `f` with `DynamicFunctionFactorComputation(comp_def=_factor_comp_def(phi))`, and calls `f.change_factor_function(phi2)`.

Checks that the name of `f` equals `'phi'`.

### [`test_change_function_different_order`](test_algorithms_dynamic_maxsum.py#L97)

Captures `list(range(10))` in `domain`, creates `x2` with `Variable('x2', domain)`, creates `f` with `DynamicFunctionFactorComputation(comp_def=_factor_comp_def(phi))`, and calls `f.change_factor_function(phi2)`.

Checks that the name of `f` equals `'phi'`.

### [`test_change_function_wrong_dimensions_len`](test_algorithms_dynamic_maxsum.py#L116)

- Captures `list(range(10))` in `domain`.
- Creates `x3` with `Variable('x3', domain)`.
- Creates `f` with `DynamicFunctionFactorComputation(comp_def=_factor_comp_def(phi))`.
- Creates `f.post_msg` with `types.MethodType(lambda w, x, y, z: None, f)`.

Checks that `f.change_factor_function(phi2)` raises `ValueError`.

## Standalone tests

### [`test_dynamic_function_change_sends_updated_costs`](test_algorithms_dynamic_maxsum.py#L137)

- Creates `x1` with `Variable('x1', [0, 1])`.
- Creates `x2` with `Variable('x2', [0, 1])`.
- Creates `computation` with `DynamicFunctionFactorComputation(comp_def=_factor_comp_def(phi))`.
- Captures `computation.change_factor_function(phi2)` in `(msg_count, msg_size)`.

The test checks the following.

- The name of `computation` equals `'phi'`.
- `computation.factor` equals `phi2`.
- `msg_count` equals `2`.
- `msg_size` equals `8`.
- `message_sender` receives `[call('phi', 'x1', MaxSumMessage({0: 0, 1: 1}), None, None), call('phi', 'x2', MaxSumMessage({0: 0, 1: 2}), None, None)]` in any order.

### [`test_read_only_factor_waits_for_value_then_slices_relation`](test_algorithms_dynamic_maxsum.py#L168)

- Creates `x` with `Variable('x', [0, 1])`.
- Creates `sensor` with `Variable('sensor', [False, True])`.
- Creates `computation` with `FactorWithReadOnlyVariableComputation(rule, [sensor])`.
- Sets `computation.message_sender` from `message_sender`.

Checks that the ordered scope of `computation.factor` equals `[x]`, `computation.factor(x=0)` equals `0`, and `computation.factor(x=1)` equals `0`.

Captures `computation._on_new_var_value_msg('sensor', Message('VARIABLE_VALUE', True), None)` in `result`.
The test checks the following.

- The ordered scope of `computation.factor` equals `[x]`.
- `computation.factor(x=0)` equals `0`.
- `computation.factor(x=1)` equals `1`.
- The `'num_msg_out'` entry in `result` equals `1`.
- The `'size_msg_out'` entry in `result` equals `4`.
- `message_sender` is called exactly once with `'rule', 'x', MaxSumMessage({0: 0, 1: 1}), None, None`.

### [`test_read_only_factor_rejects_read_only_variable_outside_scope`](test_algorithms_dynamic_maxsum.py#L198)

Creates `x` with `Variable('x', [0, 1])` and creates `sensor` with `Variable('sensor', [False, True])`.

Checks that `FactorWithReadOnlyVariableComputation(rule, [sensor])` raises `ValueError` with a message matching `'Read only sensor variable'`.

### [`test_dynamic_factor_sends_add_and_remove_when_external_scope_changes`](test_algorithms_dynamic_maxsum.py#L210)

- Creates `condition` with `NAryFunctionRelation(lambda external: external, [external], name='cond')`.
- Creates `relation` with `ConditionalRelation(condition, active_rule, name='dynamic_rule')`.
- Creates `computation` with `DynamicFactorComputation(relation)`.
- Sets `computation.message_sender` from `message_sender`.

Checks that the name of `computation` equals `'dynamic_rule'` and the ordered scope of `computation.factor` equals an empty list.

Calls `computation._on_new_var_value_msg('external', Message('VARIABLE_VALUE', True), None)`.
Checks that `computation.factor` equals `active_rule` and `message_sender` is called exactly once with `'dynamic_rule', 'x', Message('ADD', {0: 0, 1: 1}), None, None`.

Calls `computation._on_new_var_value_msg('external', Message('VARIABLE_VALUE', False), None)`.
Checks that the ordered scope of `computation.factor` equals an empty list and `message_sender` is called exactly once with `'dynamic_rule', 'x', Message('REMOVE', None), None, None`.

### [`test_dynamic_factor_scope_change_updates_retained_variables`](test_algorithms_dynamic_maxsum.py#L248)

Creates `y` with `Variable('y', [0, 1])`, creates `z` with `Variable('z', [0, 1])`, creates `computation` with `DynamicFactorComputation(phi)`, and captures `computation.change_factor_function(phi2)` in `(msg_count, msg_size)`.

The test checks the following.

- `computation.factor` equals `phi2`.
- `computation.variables` equals `[x, z]`.
- `msg_count` equals `3`.
- `msg_size` equals `8`.
- `message_sender` receives `[call('phi', 'y', Message('REMOVE', None), None, None), call('phi', 'z', Message('ADD', {0: 0, 1: 2}), None, None), call('phi', 'x', MaxSumMessage({0: 0, 1: 1}), None, None)]` in that order.
- The `'z'` entry in `computation._prev_messages` equals `({0: 0, 1: 2}, 1)`.
- The `'x'` entry in `computation._prev_messages` equals `({0: 0, 1: 1}, 1)`.

### [`test_dynamic_variable_processes_add_message_as_factor_costs`](test_algorithms_dynamic_maxsum.py#L282)

- Creates `variable` with `Variable('x', [0, 1])`.
- Creates `computation` with `DynamicFactorVariableComputation(variable, ['old_factor'])`.
- Sets `computation.message_sender` from `message_sender`.
- Calls `computation._on_add_msg('new_factor', Message('ADD', {0: 5, 1: 0}), None)`.

The test checks the following.

- `computation.factors` equals `['old_factor', 'new_factor']`.
- `computation._costs` equals `{'new_factor': {0: 5, 1: 0}}`.
- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- `message_sender` is called exactly once with `'x', 'old_factor', MaxSumMessage({0: 2.5, 1: -2.5}), None, None`.

### [`test_dynamic_variable_add_message_is_idempotent`](test_algorithms_dynamic_maxsum.py#L299)

- Creates `variable` with `Variable('x', [0, 1])`.
- Creates `computation` with `DynamicFactorVariableComputation(variable, ['old_factor'])`.
- Calls `computation._on_add_msg('new_factor', Message('ADD', {0: 5, 1: 0}), None)`.
- Calls `computation._on_add_msg('new_factor', Message('ADD', {0: 2, 1: 0}), None)`.

Checks that `computation.factors` equals `['old_factor', 'new_factor']` and `computation._costs` equals `{'new_factor': {0: 2, 1: 0}}`.

### [`test_dynamic_variable_removes_factor_and_recomputes_remaining_messages`](test_algorithms_dynamic_maxsum.py#L311)

- Creates `computation` with `DynamicFactorVariableComputation(variable, ['old_factor', 'removed_factor'])`.
- Sets `computation._costs['removed_factor']` to `{0: 0, 1: 10}`.
- Sets `computation._prev_messages['old_factor']` to `({0: 1, 1: -1}, 1)`.
- Captures `computation._on_remove_msg('removed_factor', Message('REMOVE', None), None)` in `(msg_count, msg_size)`.

The test checks the following.

- `computation.factors` equals `['old_factor']`.
- `computation._costs` equals `{'old_factor': {0: 3, 1: 0}}`.
- `dict(computation._prev_messages)` equals `{'old_factor': ({0: 0.0, 1: 0.0}, 1)}`.
- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- `msg_count` equals `1`.
- `msg_size` equals `4`.
- `message_sender` is called exactly once with `'x', 'old_factor', MaxSumMessage({0: 0.0, 1: 0.0}), None, None`.

### [`test_dynamic_variable_remove_forgets_removed_factor_previous_message`](test_algorithms_dynamic_maxsum.py#L340)

- Creates `computation` with `DynamicFactorVariableComputation(variable, ['old_factor', 'removed_factor'])`.
- Sets `computation._prev_messages['old_factor']` to `({0: 0.0, 1: 0.0}, SAME_COUNT)`.
- Sets `computation._prev_messages['removed_factor']` to `({0: 5, 1: -5}, 1)`.
- Captures `computation._on_remove_msg('removed_factor', Message('REMOVE', None), None)` in `(msg_count, msg_size)`.

The test checks the following.

- `computation.factors` equals `['old_factor']`.
- `computation._costs` equals `{'old_factor': {0: 3, 1: 0}}`.
- `dict(computation._prev_messages)` equals `{'old_factor': ({0: 0.0, 1: 0.0}, SAME_COUNT)}`.
- `msg_count` equals `0`.
- `msg_size` equals `0`.
- `message_sender` receives no calls.

### [`test_change_function_wrong_dimensions_var`](test_algorithms_dynamic_maxsum.py#L365)

Captures `list(range(10))` in `domain`, creates `x2` with `Variable('x2', domain)`, creates `x3` with `Variable('x3', domain)`, and creates `f` with `DynamicFunctionFactorComputation(comp_def=_factor_comp_def(phi))`.

Checks that `f.change_factor_function(phi2)` raises `ValueError`.
