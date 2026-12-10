# The centralized PuLP solver

Checks exact solutions against known optima and tests how backend configuration and solver statuses map to the DCOP result. [test_solvers_pulp.py](test_solvers_pulp.py)

Run with `uv run python -m pytest tests/unit/test_solvers_pulp.py`.

## Tests

### [`test_pulp_solver_matches_known_solution`](test_solvers_pulp.py#L45)

Solves each fixture whose optimal assignment is known. It checks that the solve finishes with proof of optimality, returns the recorded assignment, and reports an objective close to the recorded optimal cost.

Runs for `api_graphcoloring_3`, `yaml_graph_coloring1`, `yaml_secp_simple1`, `syncbb_min`, `syncbb_max`, `dynamic_graphcoloring_r1`, and `dynamic_graphcoloring_r1_2`.

### [`test_pulp_solver_matches_known_cost`](test_solvers_pulp.py#L61)

Solves each fixture that specifies only the optimal cost. The solve must finish and reach that cost within floating-point tolerance. The fixture may have multiple optimal assignments.

Runs for `yaml_graph_coloring_10_4_15` and `yaml_graph_coloring_csp`.

### [`test_pulp_solver_solves_random_graph_instance`](test_solvers_pulp.py#L70)

Loads the six-variable random-graph fixture and solves it through the normal PuLP entry point. The fixture’s known optimal cost is `35`, and the result must report `FINISHED`.

### [`test_pulp_solver_marks_unproven_incumbent_as_feasible`](test_solvers_pulp.py#L79)

Uses a fake solver to return an integer-feasible assignment with PuLP’s coarse status of `Optimal` and its solution status of `Solution Found`. The DCOP result must preserve those backend fields and the assignment while reporting top-level `FEASIBLE`.

### [`test_pulp_solver_defaults_to_highs`](test_solvers_pulp.py#L106)

Checks the default backend constant. A solve that leaves backend selection to the project is configured to use `highs`.

### [`test_pulp_solver_prefers_cbc_from_path`](test_solvers_pulp.py#L110)

Simulates CBC at `/opt/bin/cbc` on an eight-CPU machine. The builder must choose the PATH executable through `COIN_CMD` and pass the executable path, eight threads, a 12-second limit, and disabled solver logs.

### [`test_pulp_solver_falls_back_to_bundled_cbc`](test_solvers_pulp.py#L137)

Simulates an empty executable lookup for CBC. The builder must use PuLP’s bundled CBC, preserve the requested four threads, leave the time limit unset, and disable solver logs.

### [`test_pulp_solver_rejects_cbc_when_no_backend_is_available`](test_solvers_pulp.py#L157)

Simulates the absence of both a CBC executable on PATH and PuLP’s bundled CBC. The builder must raise `PulpDcopSolverError` and identify the missing CBC solver in the message.

### [`test_pulp_solver_uses_cpu_count_for_highs_default_threads`](test_solvers_pulp.py#L165)

Simulates a HiGHS executable at `/opt/bin/highs` and an eight-CPU machine. With no thread override, the builder must configure the fake HiGHS command with eight threads, the executable path, a 12-second limit, and disabled solver logs.

### [`test_pulp_solver_passes_explicit_threads_to_highs`](test_solvers_pulp.py#L192)

Simulates HiGHS on an eight-CPU machine and requests four threads. The fake HiGHS wrapper must receive four threads, the discovered executable path, no time limit, and disabled solver logs.

### [`test_pulp_solver_rejects_highs_when_no_backend_is_available`](test_solvers_pulp.py#L218)

Simulates a missing HiGHS executable even though a PuLP wrapper exists. The builder must raise `PulpDcopSolverError` and identify HiGHS as missing.

### [`test_pulp_solver_rejects_threads_for_glpk`](test_solvers_pulp.py#L226)

Requests GLPK with a two-thread override. Since that option is unsupported for this backend, the builder must raise `PulpDcopSolverError` and mention GLPK.
