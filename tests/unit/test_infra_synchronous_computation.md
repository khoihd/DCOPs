# Synchronous computation cycles

Checks message buffering and how complete sets of neighbor messages advance a computation cycle. [test_infra_synchronous_computation.py](test_infra_synchronous_computation.py)

Run with `uv run python -m pytest tests/unit/test_infra_synchronous_computation.py`.

## Tests

### [`test_on_start_is_a_cycle`](test_infra_synchronous_computation.py#L44)

Creates `c` with `SynchC('test', ['bar'])`.
Checks that `c.current_cycle` equals `0`.

Calls `c.start()`.
Checks that `c.current_cycle` equals `0`.

### [`test_on_start_is_a_cycle_no_message_during_startup`](test_infra_synchronous_computation.py#L55)

Creates `c1` with `SynchC('t1', ['t2'])` and creates `c2` with `SynchC('t2', ['t1'])`.
Checks that `c1.current_cycle` equals `0` and `c2.current_cycle` equals `0`.

Calls `c1.start()`.
The test checks the following.

- `c1.current_cycle` equals `0` and `c1.started` evaluates to true.
- `c2.current_cycle` equals `0` and `c2.started` evaluates to false.
- `c1.on_new_cycle` receives no calls.
- `c2.on_new_cycle` receives no calls.
- At least one call to `c1.message_sender` uses `'t1', 't2', SynchronizationMsg(), None, None`.

Calls `c2.start()`.
Checks that `c1.current_cycle` equals `0` and `c1.started` evaluates to true, `c2.current_cycle` equals `0` and `c2.started` evaluates to true, and at least one call to `c2.message_sender` uses `'t2', 't1', SynchronizationMsg(), None, None`.

Sets `msg.cycle_id` to `0`, calls `c1.on_message('t2', msg, 42)`, and calls `c2.on_message('t1', msg, 42)`.
The test checks the following.

- `c1.current_cycle` equals `1`.
- `c2.current_cycle` equals `1`.
- At least one call to `c1.on_new_cycle` uses `{}, 0`.
- At least one call to `c2.on_new_cycle` uses `{}, 0`.

### [`test_on_start_is_a_cycle_both_message_during_startup`](test_infra_synchronous_computation.py#L98)

Creates `c1.on_start` with `types.MethodType(on_start_c1, c1)`, creates `c2` with `SynchC('t2', ['t1'])`, creates `c2.on_start` with `types.MethodType(on_start_c2, c2)`, and calls `c1.start()`.
The test checks the following.

- `c1.current_cycle` equals `0` and `c1.started` evaluates to true.
- `c2.current_cycle` equals `0` and `c2.started` evaluates to false.
- `c1.on_new_cycle` receives no calls.
- `c2.on_new_cycle` receives no calls.

Creates `msg1` with `FooMsg(1)` and sets `msg1.cycle_id` to `0`.
Checks that at least one call to `c1.message_sender` uses `'t1', 't2', msg1, None, None`.

Calls `c2.start()`, creates `msg2` with `FooMsg(2)`, and sets `msg2.cycle_id` to `0`.
Checks that at least one call to `c2.message_sender` uses `'t2', 't1', msg2, None, None`.

Calls `c1.on_message('t2', msg2, 42)` and calls `c2.on_message('t1', msg1, 42)`.
The test checks the following.

- `c1.current_cycle` equals `1`.
- `c2.current_cycle` equals `1`.
- At least one call to `c1.on_new_cycle` uses `{'t2': (msg2, 42)}, 0`.
- At least one call to `c2.on_new_cycle` uses `{'t1': (msg1, 42)}, 0`.

### [`test_on_start_is_a_cycle_some_message_during_startup`](test_infra_synchronous_computation.py#L148)

Creates `c1` with `SynchC('t1', ['t2'])`, creates `c1.on_start` with `types.MethodType(on_start_c1, c1)`, creates `c2` with `SynchC('t2', ['t1'])`, and calls `c1.start()`.
The test checks the following.

- `c1.current_cycle` equals `0` and `c1.started` evaluates to true.
- `c2.current_cycle` equals `0` and `c2.started` evaluates to false.
- `c1.on_new_cycle` receives no calls.
- `c2.on_new_cycle` receives no calls.

Creates `msg1` with `FooMsg(1)` and sets `msg1.cycle_id` to `0`.
Checks that at least one call to `c1.message_sender` uses `'t1', 't2', msg1, None, None`.

Calls `c2.start()`, creates `msg2` with `SynchronizationMsg()`, and sets `msg2.cycle_id` to `0`.
Checks that at least one call to `c2.message_sender` uses `'t2', 't1', msg2, None, None`.

Calls `c1.on_message('t2', msg2, 42)` and calls `c2.on_message('t1', msg1, 42)`.
The test checks the following.

- `c1.current_cycle` equals `1`.
- `c2.current_cycle` equals `1`.
- At least one call to `c1.on_new_cycle` uses `{}, 0`.
- At least one call to `c2.on_new_cycle` uses `{'t1': (msg1, 42)}, 0`.

### [`test_receive_one_neighbor`](test_infra_synchronous_computation.py#L192)

Creates `c` with `SynchC('test', ['bar'])` and calls `c.start()`.
Checks that `c.current_cycle` equals `0`.

Creates `msg1` with `FooMsg(1)`, sets `msg1.cycle_id` to `0`, and calls `c.on_message('bar', msg1, 42)`.
Checks that `c.current_cycle` equals `1` and at least one call to `c.on_new_cycle` uses `{'bar': (msg1, 42)}, 0`.

Creates `msg2` with `FooMsg(2)`, sets `msg2.cycle_id` to `1`, and calls `c.on_message('bar', msg2, 43)`.
Checks that at least one call to `c.on_new_cycle` uses `{'bar': (msg2, 43)}, 1` and `c.cycle_count` equals `2`.

### [`test_receive_one_neighbor_notifies_cycle_hook`](test_infra_synchronous_computation.py#L216)

Creates `c` with `SynchC('test', ['bar'])`, calls `c.start()`, sets `msg1.cycle_id` to `0`, and calls `c.on_message('bar', msg1, 42)`.

Checks that `c._on_new_cycle` is called exactly once with `1`.

### [`test_receive_two_neighbors`](test_infra_synchronous_computation.py#L228)

Calls `c.start()`, calls `c.on_message('bar', msgbar1, 42)`, creates `msgyup1` with `FooMsg(1)`, and calls `c.on_message('yup', msgyup1, 43)`.

Checks that `c.cycle_count` equals `1` and `c.on_new_cycle` is called exactly once with `{'bar': (msgbar1, 42), 'yup': (msgyup1, 43)}, 0`.

### [`test_receive_2_neighbors_shifted`](test_infra_synchronous_computation.py#L248)

Creates `c` with `SynchC('test', ['bar', 'yup'])`, calls `c.start()`, calls `c.on_message('bar', msgbar1, 42)`, and calls `c.on_message('bar', msgbar2, 45)`.
Checks that `c.cycle_count` equals `0` and `c.on_new_cycle` receives no calls.

Creates `msgyup1` with `FooMsg(1)`, sets `msgyup1.cycle_id` to `0`, and calls `c.on_message('yup', msgyup1, 43)`.
Checks that `c.cycle_count` equals `1` and `c.on_new_cycle` is called exactly once with `{'bar': (msgbar1, 42), 'yup': (msgyup1, 43)}, 0`.

Creates `msgyup2` with `FooMsg(1)`, sets `msgyup2.cycle_id` to `1`, and calls `c.on_message('yup', msgyup2, 50)`.
Checks that `c.cycle_count` equals `2` and `c.on_new_cycle` is called exactly once with `{'bar': (msgbar2, 45), 'yup': (msgyup2, 50)}, 1`.

### [`test_sending_cycle_messages`](test_infra_synchronous_computation.py#L287)

Creates `c` with `SynchC('test', ['bar'])`, calls `c.start()`, calls `c.on_message('bar', msgbar1, 42)`, and creates `expected_msg_with_cycle` with `FooMsg(3)`.

Checks that `c.message_sender` is called exactly once with `'test', 'bar', expected_msg_with_cycle, None, None`.

### [`test_sending_automatic_cycle_sync_message`](test_infra_synchronous_computation.py#L312)

Creates `c` with `SynchC('test', ['bar'])`, calls `c.start()`, sets `msgbar1.cycle_id` to `0`, and calls `c.on_message('bar', msgbar1, 42)`.

Checks that `c.message_sender` is called exactly once with `'test', 'bar', SynchronizationMsg(), None, None`.

### [`test_receiving_automatic_sync_message`](test_infra_synchronous_computation.py#L337)

Creates `c` with `SynchC('test', ['bar'])`, calls `c.start()`, sets `sync_msg.cycle_id` to `0`, and calls `c.on_message('bar', sync_msg, 42)`.

Checks that `c.cycle_count` equals `1` and `c.on_new_cycle` is called exactly once with `{}, 0`.

### [`test_sending_automatic_cycle_sync_message_2_neighbors`](test_infra_synchronous_computation.py#L351)

Creates `c` with `SynchC('test', ['bar', 'yup'])`, calls `c.start()`, calls `c.on_message('bar', msgbar1, 42)`, and calls `c.on_message('yup', msgyup1, 42)`.

Checks that at least one call to `c.message_sender` uses `'test', 'yup', SynchronizationMsg(), None, None` and the call count of `c.message_sender` equals `2`.

### [`test_receiving_duplicate_message_fails`](test_infra_synchronous_computation.py#L377)

Creates `c` with `SynchC('test', ['bar', 'yup'])`, calls `c.start()`, calls `c.on_message('bar', msgbar1, 42)`, and creates `msgbar2` with `FooMsg(2)`.

Checks that `c.on_message('bar', msgbar2, 42)` raises `ComputationException` and `str(comp_exception.value)` contains `'two messages from bar'`.

### [`test_receiving_out_of_order_messages_fails`](test_infra_synchronous_computation.py#L394)

Creates `c` with `SynchC('test', ['bar', 'yup'])`, calls `c.start()`, creates `msgbar2` with `FooMsg(2)`, and sets `msgbar2.cycle_id` to `3`.

Checks that `c.on_message('bar', msgbar2, 42)` raises `ComputationException` and `str(comp_exception.value)` contains `'but received message for cycle 3'`.

### [`test_receiving_message_from_unknown_computation_fails`](test_infra_synchronous_computation.py#L407)

Creates `c` with `SynchC('test', ['bar', 'yup'])`, calls `c.start()`, creates `msgbar2` with `FooMsg(2)`, and sets `msgbar2.cycle_id` to `0`.

Checks that `c.on_message('wrong', msgbar2, 42)` raises `ComputationException` and `str(comp_exception.value)` contains `'a message from wrong'`.

### [`test_cycle_id_is_added_when_using_post_msg`](test_infra_synchronous_computation.py#L420)

Creates `c` with `SynchC('test', ['bar', 'yup'])`, calls `c.post_msg('foo', FooMsg(1))`, creates `expected` with `FooMsg(1)`, and sets `expected.cycle_id` to `0`.

Checks that at least one call to `c.message_sender` uses `'test', 'foo', expected, None, None`.

### [`test_mixing_message_from_post_and_return`](test_infra_synchronous_computation.py#L431)

This placeholder contains only `pass`. It is collected but does not exercise mixing posted and returned messages.

### [`test_receive_one_neighbor_dcop_computation`](test_infra_synchronous_computation.py#L452)

Creates `c` with `SynchDcopC('test', comp_def)`, calls `c.start()`, creates `msg1` with `FooMsg(1)`, and calls `c.on_message('bar', msg1, 42)`.
Checks that `c.cycle_count` equals `1` and at least one call to `c.on_new_cycle` uses `{'bar': (msg1, 42)}, 0`.

Creates `msg2` with `FooMsg(2)`, sets `msg2.cycle_id` to `1`, and calls `c.on_message('bar', msg2, 43)`.
Checks that at least one call to `c.on_new_cycle` uses `{'bar': (msg2, 43)}, 1` and `c.cycle_count` equals `2`.

### [`test_receive_two_neighbors_dcop_computation`](test_infra_synchronous_computation.py#L479)

Calls `c.start()`, calls `c.on_message('bar', msgbar1, 42)`, creates `msgyup1` with `FooMsg(1)`, and calls `c.on_message('yup', msgyup1, 43)`.

Checks that `c.cycle_count` equals `1` and `c.on_new_cycle` is called exactly once with `{'bar': (msgbar1, 42), 'yup': (msgyup1, 43)}, 0`.

### [`test_cycle_id_is_added_when_using_post_to_all_neighbors_dcop_computation`](test_infra_synchronous_computation.py#L502)

Creates `c` with `SynchDcopC('test', comp_def)`, calls `c.start()`, calls `c.post_to_all_neighbors(FooMsg(1))`, and creates `expected` with `FooMsg(1)`.

Checks that at least one call to `c.message_sender` uses `'test', 'yup', expected, None, None` and at least one call to `c.message_sender` uses `'test', 'bar', expected, None, None`.
