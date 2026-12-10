# Replication search with hosting costs

Checks how distributed uniform-cost search evaluates the cost of hosting computation replicas. [test_replication_dist_ucs_hostingcosts.py](test_replication_dist_ucs_hostingcosts.py)

Run with `uv run python -m pytest tests/unit/test_replication_dist_ucs_hostingcosts.py`.

## Tests

### [`test_tracker_add_computations`](test_replication_dist_ucs_hostingcosts.py#L37)

Creates `tracker` with `ReplicationTracker()` and calls `tracker.add(['c1', 'c2', 'c3'])`.

Checks that `tracker.is_empty()` evaluates to false and `set(tracker.in_progress())` equals `{'c1', 'c2', 'c3'}`.

### [`test_tracker_add_computation_several_time_must_increase_count`](test_replication_dist_ucs_hostingcosts.py#L45)

Creates `tracker` with `ReplicationTracker()`, calls `tracker.add(['c1', 'c2', 'c3'])`, and calls `tracker.add(['c1', 'c3'])`.

The test checks the following.

- `tracker.is_empty()` evaluates to false.
- The `'c1'` entry in `tracker.replicating` equals `2`.
- The `'c2'` entry in `tracker.replicating` equals `1`.
- The `'c3'` entry in `tracker.replicating` equals `2`.

### [`test_tracker_remove_computation_must_decrease_count`](test_replication_dist_ucs_hostingcosts.py#L56)

Creates `tracker` with `ReplicationTracker()`, calls `tracker.add(['c1', 'c2', 'c3'])`, calls `tracker.add(['c1', 'c2', 'c3'])`, and calls `tracker.remove(['c1', 'c3'])`.

The test checks the following.

- `tracker.is_empty()` evaluates to false.
- `tracker.is_done('c1')` evaluates to false.
- `tracker.is_done('c2')` evaluates to false.
- `tracker.is_done('c3')` evaluates to false.
- The `'c1'` entry in `tracker.replicating` equals `1`.
- The `'c2'` entry in `tracker.replicating` equals `2`.
- The `'c3'` entry in `tracker.replicating` equals `1`.

### [`test_tracker_when_reaching_0_computation_is_removed`](test_replication_dist_ucs_hostingcosts.py#L71)

Creates `tracker` with `ReplicationTracker()`, calls `tracker.add(['c1', 'c2', 'c3'])`, and calls `tracker.remove(['c1', 'c3'])`.
Checks that `tracker.is_done('c1')` evaluates to true, the `'c2'` entry in `tracker.replicating` equals `1`, and `tracker.is_done('c3')` evaluates to true.

Calls `tracker.remove(['c2'])`.
Checks that `tracker.is_empty()` evaluates to true.

### [`test_serialization_message`](test_replication_dist_ucs_hostingcosts.py#L84)

Creates `msg` with `UCSReplicateMessage('msg_type', 0, 0, p1, table, ['1', '2'], None, 5, 2, [])` and converts `msg` to its simple representation in `r`.
Checks that `r` evaluates to true.

Captures `json.dumps(r)` in `json_msg`.
Checks that `json_msg` evaluates to true.

### [`test_unserialization_msg`](test_replication_dist_ucs_hostingcosts.py#L97)

Creates `msg` with `UCSReplicateMessage('msg_type', 0, 0, p1, table, ['1', '2'], None, 5, 2, [])` and converts `msg` to its simple representation in `r`.
Checks that `r` evaluates to true.

Captures `json.dumps(r)` in `json_msg`, captures `json.loads(json_msg)` in `loaded`, and reconstructs `obtained` from `loaded`.
Checks that `obtained` evaluates to true and `obtained` equals `msg`.
