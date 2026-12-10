# Infrastructure events

Checks event registration and dispatch to callbacks. [test_events.py](test_events.py)

Run with `uv run python -m pytest tests/unit/test_events.py`.

## Tests

### [`test_simple_send`](test_events.py#L15)

Calls `event_bus.subscribe('evt-name', cb)` and calls `event_bus.send('evt-name', 42)`.

Checks that `cb` is called exactly once with `'evt-name', 42`.

### [`test_cb_not_called_when_not_subscribed`](test_events.py#L24)

Calls `event_bus.send('another', 48)`.

Checks that `cb` receives no calls.

### [`test_do_not_receive_evt_once_unsubscribed`](test_events.py#L30)

Calls `event_bus.subscribe('evts', cb)` and calls `event_bus.send('evts', 42)`.
Checks that `cb` is called exactly once with `'evts', 42`.

Calls `event_bus.unsubscribe(cb)` and calls `event_bus.send('evts', 43)`.
Checks that `cb` receives no calls.

### [`test_unsubscribe_from_single_topic`](test_events.py#L46)

Captures `event_bus.subscribe('evts', MagicMock())` in `cb1`, captures `event_bus.subscribe('evts', MagicMock())` in `cb2`, and calls `event_bus.send('evts', 42)`.
Checks that `cb1` is called exactly once with `'evts', 42` and `cb2` is called exactly once with `'evts', 42`.

Calls `event_bus.unsubscribe(cb2)` and calls `event_bus.send('evts', 43)`.
Checks that `cb1` is called exactly once with `'evts', 43` and `cb2` receives no calls.

### [`test_several_subscribers`](test_events.py#L64)

Captures `event_bus.subscribe('evt-name', MagicMock())` in `cb1`, captures `event_bus.subscribe('evt-name', MagicMock())` in `cb2`, captures `event_bus.subscribe('evt-name', MagicMock())` in `cb3`, and calls `event_bus.send('evt-name', 42)`.

Checks that `cb1` is called exactly once with `'evt-name', 42`, `cb2` is called exactly once with `'evt-name', 42`, and `cb3` is called exactly once with `'evt-name', 42`.

### [`test_receive_evt_from_sub_topics`](test_events.py#L76)

Captures `event_bus.subscribe('a.b.*', MagicMock())` in `cb1` and calls `event_bus.send('a.b.c', 42)`.
Checks that `cb1` is called exactly once with `'a.b.c', 42`.

Calls `event_bus.send('a.another.d.f', 42)`.
Checks that `cb1` receives no calls.

Calls `event_bus.send('a.bb.f', 42)`.
Checks that `cb1` receives no calls.
