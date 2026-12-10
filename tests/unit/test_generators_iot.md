# IoT generator

Checks repeatability for power-law graph variables, constraints, and generated agent hosting costs. [test_generators_iot.py](test_generators_iot.py)

Run with `uv run python -m pytest tests/unit/test_generators_iot.py`.

## Tests

### [`test_seed_makes_powerlaw_variables_and_constraints_reproducible`](test_generators_iot.py#L10)

Captures `generate_powerlaw_var_constraints(8, 3, 10, Random(12))` in `(variables1, constraints1, domain1)` and captures `generate_powerlaw_var_constraints(8, 3, 10, Random(12))` in `(variables2, constraints2, domain2)`.

Checks that `domain1` equals `domain2`, `variables1` equals `variables2`, and `constraints1` equals `constraints2`.

### [`test_seed_makes_agent_hosting_costs_reproducible`](test_generators_iot.py#L23)

- Creates `var_comp` with `SimpleNamespace(name='v001')`.
- Creates `cg` with `SimpleNamespace(nodes=[SimpleNamespace(name='v001'), SimpleNamespace(name='v002'), SimpleNamespace(name='c001_002')])`.
- Captures `agt_hosting_costs(var_comp, cg, Random(12))` in `costs1`.
- Captures `agt_hosting_costs(var_comp, cg, Random(12))` in `costs2`.

Checks that `costs1` equals `costs2` and the `'v001'` entry in `costs1` equals `0`.
