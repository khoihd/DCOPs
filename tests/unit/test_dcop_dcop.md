# The DCOP model

Checks how a DCOP is constructed and how variables, constraints, agents, and assignments are handled. [test_dcop_dcop.py](test_dcop_dcop.py)

Run with `uv run python -m pytest tests/unit/test_dcop_dcop.py`.

## Tests

### [`test_dcop_name_and_objective_are_required`](test_dcop_dcop.py#L40)

Checks that `DCOP()` raises `TypeError` and `DCOP('test')` raises `TypeError`.

### [`test_dcop_add_constraint_is_enough`](test_dcop_dcop.py#L47)

Creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, captures `constraint_from_str('c1', '0 if v1 != v2 else 1000', [v1, v2])` in `c1`, and calls `dcop.add_constraint(c1)`.

Checks that `dcop.constraints` equals `{'c1': c1}`, `dcop.variables` equals `{'v1': v1, 'v2': v2}`, and `dcop.domains` equals `{'test': d}`.

### [`test_dcop_add_constraint_easy_api`](test_dcop_dcop.py#L62)

Creates `d` with `VariableDomain('test', 'test', values=range(10))`, creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, and calls `dcop += ('c1', '0 if v1 != v2 else 1000', [v1, v2])`.

Checks that `dcop.constraints` contains `'c1'`, `dcop.variables` equals `{'v1': v1, 'v2': v2}`, and `dcop.domains` equals `{'test': d}`.

### [`test_dcop_add_single_agent`](test_dcop_dcop.py#L75)

Creates `dcop` with `DCOP('test', 'min')`, creates `a1` with `AgentDef('a1')`, and calls `dcop.add_agents(a1)`.

Checks that the name of `dcop.agent('a1')` equals `'a1'`.

### [`test_dcop_add_agents_from_list`](test_dcop_dcop.py#L81)

Creates `dcop` with `DCOP('test', 'min')`, creates `a1` with `AgentDef('a1')`, creates `a2` with `AgentDef('a2')`, and calls `dcop.add_agents([a1, a2])`.

Checks that the name of `dcop.agent('a1')` equals `'a1'` and the name of `dcop.agent('a2')` equals `'a2'`.

### [`test_dcop_add_agents_from_dict`](test_dcop_dcop.py#L89)

Creates `dcop` with `DCOP('test', 'min')`, captures `create_agents('a', [1, 2, 3])` in `agts`, and calls `dcop.add_agents(agts)`.

Checks that the name of `dcop.agent('a1')` equals `'a1'`, the name of `dcop.agent('a2')` equals `'a2'`, and the name of `dcop.agent('a3')` equals `'a3'`.

### [`test_filter_dcop`](test_dcop_dcop.py#L99)

Creates `v2` with `Variable('v2', d)`, creates `v3` with `Variable('v3', d)`, calls `dcop += ('c1', '0 if v1 != v2 else 1000', [v1, v2])`, and calls `dcop.add_variable(v3)`.
Checks that `dcop.variables` equals `{'v1': v1, 'v2': v2, 'v3': v3}`.

Captures `filter_dcop(dcop)` in `filtered`.
Checks that `filtered.variables` equals `{'v1': v1, 'v2': v2}`.

### [`test_filter_dcop_unary_constraint`](test_dcop_dcop.py#L116)

Creates `v2` with `Variable('v2', d)`, creates `v3` with `Variable('v3', d)`, calls `dcop += ('c1', '0 if v1 != v2 else 1000', [v1, v2])`, and calls `dcop += ('c2', 'v3 * 0.5', [v3])`.
Checks that `dcop.variables` equals `{'v1': v1, 'v2': v2, 'v3': v3}`.

Captures `filter_dcop(dcop)` in `filtered`.
Checks that `filtered.variables` equals `{'v1': v1, 'v2': v2}` and `'c2'` is absent from `filtered.constraints`.

### [`test_filter_dcop_unary_constraint_accepted`](test_dcop_dcop.py#L137)

Calls `dcop += ('c1', '0 if v1 != v2 else 1000', [v1, v2])`, calls `dcop += ('c2', 'v3 * 0.5', [v3])`, calls `dcop.add_variable(v4)`, and captures `filter_dcop(dcop, accept_unary=True)` in `filtered`.

Checks that `filtered.variables` contains `'v3'`, `filtered.constraints` contains `'c2'`, and `'v4'` is absent from `filtered.variables`.
