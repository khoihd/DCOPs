# Replication model objects

Checks representations and operations used to track computation replicas. [test_replication_objects.py](test_replication_objects.py)

Run with `uv run python -m pytest tests/unit/test_replication_objects.py`.

## Tests

### [`test_replica_distribution_builds_computation_and_agent_lookups`](test_replication_objects.py#L37)

Creates `distribution` with `ReplicaDistribution({'c1': ['a1', 'a2'], 'c2': ['a2']})`.

The test checks the following.

- `distribution.agents_for_computation('c1')` equals `['a1', 'a2']`.
- `distribution.agents_for_computation('c2')` equals `['a2']`.
- `distribution.replicas_on('a1')` equals `['c1']`.
- `distribution.replicas_on('a2')` equals `['c1', 'c2']`.

### [`test_replicas_on_unknown_agent_returns_empty_list_by_default`](test_replication_objects.py#L48)

Creates `distribution` with `ReplicaDistribution({'c1': ['a1']})`.

Checks that `distribution.replicas_on('unknown')` equals an empty list.

### [`test_replicas_on_unknown_agent_can_raise_keyerror`](test_replication_objects.py#L54)

Creates `distribution` with `ReplicaDistribution({'c1': ['a1']})`.

Checks that `distribution.replicas_on('unknown', raise_on_unknown=True)` raises `KeyError`.

### [`test_agents_for_unknown_computation_raises_keyerror`](test_replication_objects.py#L61)

Creates `distribution` with `ReplicaDistribution({'c1': ['a1']})`.

Checks that `distribution.agents_for_computation('unknown')` raises `KeyError`.

### [`test_duplicate_replica_for_same_computation_and_agent_is_rejected`](test_replication_objects.py#L68)

Checks that `ReplicaDistribution({'c1': ['a1', 'a1']})` raises `ValueError` with a message matching `'hosting several replica'`.

### [`test_replica_distribution_copies_input_mapping`](test_replication_objects.py#L73)

Creates `distribution` with `ReplicaDistribution(mapping)` and calls `mapping['c1'].append('a2')`.

Checks that `distribution.agents_for_computation('c1')` equals `['a1']` and `distribution.replicas_on('a2')` equals an empty list.
