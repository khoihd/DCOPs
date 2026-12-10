# The PuLP solve CLI

Checks the centralized solver’s JSON results, optimal assignments or costs, and command-line backend and thread options. [test_solve_pulp.py](test_solve_pulp.py)

Run with `uv run python -m pytest tests/dcop_cli/test_solve_pulp.py`.

## Tests

### [`test_solve_accepts_pulp_as_algorithm`](test_solve_pulp.py#L42)

Runs `solve -a pulp` on the small graph-coloring YAML and parses stdout as JSON. It expects `FINISHED`, solver `pulp`, default backend `highs`, and backend solution status `Optimal Solution Found`. The coloring must be `v1=R, v2=G, v3=R` with cost approximately `-0.1`.

### [`test_solve_pulp_handles_random_graph_instance`](test_solve_pulp.py#L68)

Runs the CLI with PuLP on the six-variable random-graph fixture. JSON must report a finished solve with the default HiGHS backend and the known optimal cost of `35`.

### [`test_solve_pulp_accepts_threads_parameter`](test_solve_pulp.py#L92)

Runs PuLP on the coloring fixture with `-p threads:4`. The JSON result must report a finished optimal solution from HiGHS and record four solver threads.

### [`test_solve_pulp_accepts_highs_backend`](test_solve_pulp.py#L123)

Selects HiGHS explicitly with `-p solver:highs` and requests two threads. The CLI must return the expected coloring, report a finished optimal solve, and record both settings in the JSON.

Skipped when `shutil.which('highs') is None or 'HiGHS_CMD' not in listSolvers()` (`'HiGHS command solver is not available'`).
