# Hosted replicas in runtime UI data

Checks whether the UI payload exposes the replicas hosted on an agent. [test_infra_ui.py](test_infra_ui.py)

Run with `uv run python -m pytest tests/unit/test_infra_ui.py`.

## Tests

### [`test_agent_data_has_no_replicas_without_replication_computation`](test_infra_ui.py#L27)

Builds the UI payload for an agent that has no replication computation. The payload’s list of hosted replicas must be empty.

### [`test_agent_data_includes_hosted_replicas`](test_infra_ui.py#L34)

Builds the UI payload for an agent hosting two replicas. It must include each replica’s computation name, origin agent, and footprint, with `c1` from `a2` at footprint `2` and `c2` from `a3` at footprint `4`.
