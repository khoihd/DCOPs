# Distribution mappings

Checks the mapping between computation names and agent names and the lookups supported in each direction. [test_distribution_objects.py](test_distribution_objects.py)

Run with `uv run python -m pytest tests/unit/test_distribution_objects.py`.

## `TestDistributionObject`

### [`test_dist`](test_distribution_objects.py#L38)

Creates `d` with `Distribution({'a1': ['v1'], 'a2': ['v2']})`.

The test checks the following.

- The length of `d.computations_hosted('a1')` equals `1`.
- The length of `d.computations_hosted('a2')` equals `1`.
- `d.computations_hosted('a1')` contains `'v1'`.
- `d.computations_hosted('a2')` contains `'v2'`.
- `d.agent_for('v1')` equals `'a1'`.
- `d.agent_for('v2')` equals `'a2'`.

### [`test_dist_2`](test_distribution_objects.py#L49)

Creates `d` with `Distribution({'a1': ['v1', 'v2'], 'a2': ['v3']})`.

The test checks the following.

- The length of `d.computations_hosted('a1')` equals `2`.
- The length of `d.computations_hosted('a2')` equals `1`.
- `d.computations_hosted('a1')` contains `'v1'`.
- `d.computations_hosted('a1')` contains `'v2'`.
- `d.agent_for('v1')` equals `'a1'`.
- `d.agent_for('v2')` equals `'a1'`.
- `d.agent_for('v3')` equals `'a2'`.

### [`test_raise_on_invalid_mapping`](test_distribution_objects.py#L61)

Checks that `Distribution({'a1': 'v1', 'a2': 'v2'})` raises `ValueError`.

### [`test_host_on_agent`](test_distribution_objects.py#L64)

Creates `d` with `Distribution({'a1': ['v1', 'v2'], 'a2': ['v3']})` and calls `d.host_on_agent('a1', ['v4'])`.

The test checks the following.

- `d.agent_for('v4')` equals `'a1'`.
- `d.agent_for('v1')` equals `'a1'`.
- `d.computations_hosted('a1')` contains `'v4'`.
- `d.computations_hosted('a1')` contains `'v1'`.
- `d.computations_hosted('a1')` contains `'v2'`.

### [`test_host_on_agent_raises_on_already_hosted_comp`](test_distribution_objects.py#L76)

Creates `d` with `Distribution({'a1': ['v1', 'v2'], 'a2': ['v3']})`.

Checks that `d.host_on_agent('a1', ['v3'])` raises `ValueError`.

### [`test_host_on_new_agent`](test_distribution_objects.py#L80)

Creates `d` with `Distribution({'a1': ['v1', 'v2'], 'a2': ['v3']})` and calls `d.host_on_agent('a3', ['v4'])`.

Checks that `d.agent_for('v4')` equals `'a3'`, `d.agents` contains `'a3'`, and `d.computations_hosted('a3')` contains `'v4'`.

### [`test_is_hosted_single_computation`](test_distribution_objects.py#L90)

Creates `d` with `Distribution({'a1': ['v1'], 'a2': ['v2']})`.

Checks that `d.is_hosted('v1')` evaluates to true, `d.is_hosted('v2')` evaluates to true, and `d.is_hosted('v3')` evaluates to false.

### [`test_is_hosted_several_computation`](test_distribution_objects.py#L96)

Creates `d` with `Distribution({'a1': ['v1'], 'a2': ['v2']})`.

The test checks the following.

- `d.is_hosted(['v1', 'v2'])` evaluates to true.
- `d.is_hosted(['v2', 'v1'])` evaluates to true.
- `d.is_hosted(['v3'])` evaluates to false.
- `d.is_hosted(['v1', 'v3'])` evaluates to false.
- `d.is_hosted(['v3', 'v2'])` evaluates to false.

## `TestDistributionHints`

### [`test_must_host`](test_distribution_objects.py#L108)

Creates `dh` with `DistributionHints(must_host={'a1': ['v1']})`.

Checks that `dh.must_host('a1')` contains `'v1'`.

### [`test_must_host_return_empty_when_not_specified`](test_distribution_objects.py#L112)

Creates `dh` with `DistributionHints(must_host={'a1': ['v1']})`.

Checks that the length of `dh.must_host('a2')` equals `0`.

### [`test_host_with`](test_distribution_objects.py#L116)

Creates `dh` with `DistributionHints(host_with={'c1': ['v1']})`.

Checks that `dh.host_with('v1')` contains `'c1'` and `dh.host_with('c1')` contains `'v1'`.

### [`test_host_with_several`](test_distribution_objects.py#L122)

Creates `dh` with `DistributionHints(host_with={'c1': ['v1', 'v2']})`.

The test checks the following.

- `dh.host_with('v1')` contains `'c1'`.
- `dh.host_with('c1')` contains `'v1'`.
- `dh.host_with('c1')` contains `'v2'`.
- `dh.host_with('c1')` contains `'v2'`.
