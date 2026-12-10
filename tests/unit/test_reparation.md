# Constraints for repairing a distribution

Checks the hosting, capacity, and communication constraints used to reassign computations after agent loss. [test_reparation.py](test_reparation.py)

Run with `uv run python -m pytest tests/unit/test_reparation.py`.

## Tests

### [`test_create_hosted_constraint_for_computation`](test_reparation.py#L38)

Captures `create_binary_variables('v_', (['c1'], ['a1', 'a2', 'a3']))` in `bin_vars` and captures `create_computation_hosted_constraint('c1', bin_vars)` in `constraint`.

The test checks the following.

- `set((v.name for v in constraint.dimensions))` equals `{'v_c1_a1', 'v_c1_a2', 'v_c1_a3'}`.
- `constraint(v_c1_a1=1, v_c1_a2=0, v_c1_a3=0)` equals `0`.
- `constraint(v_c1_a1=1, v_c1_a2=0, v_c1_a3=1)` differs from `0`.
- `constraint(v_c1_a1=1, v_c1_a2=1, v_c1_a3=1)` differs from `0`.

### [`test_create_capacity_constraint_for_agent`](test_reparation.py#L54)

Captures `create_binary_variables('x_', (candidates, ['a1']))` in `bin_vars` and captures `create_agent_capacity_constraint('a1', 50, footprint, bin_vars)` in `capa_c`.

The test checks the following.

- `set((v.name for v in capa_c.dimensions))` equals `{'x_c1_a1', 'x_c2_a1', 'x_c3_a1', 'x_c4_a1'}`.
- `capa_c(x_c1_a1=1, x_c2_a1=0, x_c3_a1=0, x_c4_a1=0)` equals `0`.
- `capa_c(x_c1_a1=1, x_c2_a1=1, x_c3_a1=0, x_c4_a1=0)` equals `0`.
- `capa_c(x_c1_a1=1, x_c2_a1=1, x_c3_a1=1, x_c4_a1=0)` differs from `0`.
- `capa_c(x_c1_a1=1, x_c2_a1=1, x_c3_a1=1, x_c4_a1=1)` differs from `0`.

### [`test_create_hosting_constraint_for_agent`](test_reparation.py#L77)

Captures `create_binary_variables('x_', (candidates, ['a1']))` in `bin_vars` and captures `create_agent_hosting_constraint('a1', hosting_cost_a1, bin_vars)` in `cost_c`.

The test checks the following.

- `set((v.name for v in cost_c.dimensions))` equals `{'x_c1_a1', 'x_c2_a1', 'x_c3_a1'}`.
- `cost_c(x_c1_a1=1, x_c2_a1=0, x_c3_a1=0)` equals `10`.
- `cost_c(x_c1_a1=1, x_c2_a1=1, x_c3_a1=0)` equals `10`.
- `cost_c(x_c1_a1=1, x_c2_a1=1, x_c3_a1=1)` equals `110`.
- `cost_c(x_c1_a1=0, x_c2_a1=1, x_c3_a1=1)` equals `100`.

### [`test_create_comm_constraint_for_agent_single_var`](test_reparation.py#L99)

Captures `create_binary_variables('x_', (['c1'], ['a1']))` in `bin_vars` and captures `create_agent_comp_comm_constraint('a1', 'c1', repair_info, comm, bin_vars)` in `comm_c`.

The test checks the following.

- `set((v.name for v in comm_c.dimensions))` equals `{'x_c1_a1', 'x_c4_a2', 'x_c4_a3'}`.
- `comm_c(x_c1_a1=1, x_c4_a2=1, x_c4_a3=0)` equals `20`.
- `comm_c(x_c1_a1=1, x_c4_a2=0, x_c4_a3=1)` equals `20`.
- `comm_c(x_c1_a1=0, x_c4_a2=0, x_c4_a3=1)` equals `0`.
- `comm_c(x_c1_a1=0, x_c4_a2=1, x_c4_a3=0)` equals `0`.
