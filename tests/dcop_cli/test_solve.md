# The distributed solve CLI

Runs distributed solvers as subprocesses against SECP, graph-coloring, and constraint-satisfaction fixtures. Cases vary the algorithm, distribution strategy, and thread or process mode. [test_solve.py](test_solve.py)

Run with `uv run python -m pytest tests/dcop_cli/test_solve.py`.

## `SimpleSecpDCOP1`

### [`test_maxsum_ilp_fgdp`](test_solve.py#L49)

Runs `'maxsum'` on `'secp_simple1.yaml'` with `'ilp_fgdp'` distribution in `'thread'` mode, with a `5`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned assignment is `l1=0, l2=3, l3=4, m1=3`.

### [`test_maxsum_ilp_fgdp_process`](test_solve.py#L54)

Runs `'maxsum'` on `'secp_simple1.yaml'` with `'ilp_fgdp'` distribution in `'process'` mode, with a `5`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned assignment is `l1=0, l2=3, l3=4, m1=3`.

### [`test_maxsum_adhoc`](test_solve.py#L59)

Runs `'maxsum'` on `'secp_simple1.yaml'` with `'adhoc'` distribution in `'thread'` mode, with a `5`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned assignment is `l1=0, l2=3, l3=4, m1=3`.

### [`test_maxsum_adhoc_process`](test_solve.py#L63)

Runs `'maxsum'` on `'secp_simple1.yaml'` with `'adhoc'` distribution in `'process'` mode, with a `5`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned assignment is `l1=0, l2=3, l3=4, m1=3`.

### [`test_maxsum_oneagent`](test_solve.py#L68)

Checks that `run_solve('maxsum', 'oneagent', 'secp_simple1.yaml', 5)` raises `CalledProcessError`.

### [`test_dpop_adhoc`](test_solve.py#L74)

Runs `'dpop'` on `'secp_simple1.yaml'` with `'adhoc'` distribution in `'thread'` mode, with a `5`-second solver timeout.

Checks that the JSON status is `'FINISHED'` and the returned assignment is `l1=0, l2=3, l3=4, m1=3`.

### [`test_dpop_adhoc_process`](test_solve.py#L78)

Runs `'dpop'` on `'secp_simple1.yaml'` with `'adhoc'` distribution in `'process'` mode, with a `5`-second solver timeout.

Checks that the JSON status is `'FINISHED'` and the returned assignment is `l1=0, l2=3, l3=4, m1=3`.

### [`test_dsa_adhoc`](test_solve.py#L82)

Runs `'dsa'` on `'secp_simple1.yaml'` with `'adhoc'` distribution in `'thread'` mode, with a `5`-second solver timeout.

Checks that the subprocess exits successfully. The helper attempts to parse its output, and this test makes no assertion about the parsed result.

### [`test_dsa_adhoc_process`](test_solve.py#L87)

Runs `'dsa'` on `'secp_simple1.yaml'` with `'adhoc'` distribution in `'process'` mode, with a `5`-second solver timeout.

Checks that the subprocess exits successfully. The helper attempts to parse its output, and this test makes no assertion about the parsed result.

## `GraphColoring1`

### [`test_maxsum_ilp_fgdp`](test_solve.py#L102)

Runs `'maxsum'` on `'graph_coloring1.yaml'` with `'ilp_fgdp'` distribution in `'thread'` mode, with a `5`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_maxsum_adhoc`](test_solve.py#L106)

Runs `'maxsum'` on `'graph_coloring1.yaml'` with `'adhoc'` distribution in `'thread'` mode, with a `1`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_maxsum_adhoc_process`](test_solve.py#L110)

Runs `'maxsum'` on `'graph_coloring1.yaml'` with `'adhoc'` distribution in `'process'` mode, with a `3`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_maxsum_oneagent`](test_solve.py#L115)

Runs `'maxsum'` on `'graph_coloring1.yaml'` with `'oneagent'` distribution in `'thread'` mode, with a `1`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_maxsum_oneagent_process`](test_solve.py#L119)

Runs `'maxsum'` on `'graph_coloring1.yaml'` with `'oneagent'` distribution in `'process'` mode, with a `3`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_dpop_adhoc`](test_solve.py#L124)

Runs `'dpop'` on `'graph_coloring1.yaml'` with `'adhoc'` distribution in `'thread'` mode, with a `2`-second solver timeout.

Checks that the JSON status is `'FINISHED'` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_dpop_adhoc_process`](test_solve.py#L128)

Runs `'dpop'` on `'graph_coloring1.yaml'` with `'adhoc'` distribution in `'process'` mode, with a `3`-second solver timeout.

Checks that the JSON status is `'FINISHED'` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_dpop_oneagent`](test_solve.py#L133)

Runs `'dpop'` on `'graph_coloring1.yaml'` with `'oneagent'` distribution in `'thread'` mode, with a `2`-second solver timeout.

Checks that the JSON status is `'FINISHED'` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_dpop_oneagent_process`](test_solve.py#L137)

Runs `'dpop'` on `'graph_coloring1.yaml'` with `'oneagent'` distribution in `'process'` mode, with a `3`-second solver timeout.

Checks that the JSON status is `'FINISHED'` and the returned coloring is `v1=R, v2=G, v3=R`.

### [`test_dpop_ilp_fgdp`](test_solve.py#L142)

Checks that `run_solve('dpop', 'ilp_fgdp', 'graph_coloring1.yaml', 1)` raises `CalledProcessError`.

### [`test_dsa_adhoc`](test_solve.py#L147)

Runs `'dsa'` on `'graph_coloring1.yaml'` with `'adhoc'` distribution in `'thread'` mode, with a `1`-second solver timeout.

Checks that the subprocess exits successfully. The helper attempts to parse its output, and this test makes no assertion about the parsed result.

### [`test_dsa_adhoc_process`](test_solve.py#L153)

Runs `'dsa'` on `'graph_coloring1.yaml'` with `'adhoc'` distribution in `'process'` mode, with a `3`-second solver timeout.

Checks that the subprocess exits successfully. The helper attempts to parse its output, and this test makes no assertion about the parsed result.

### [`test_dsa_oneagent`](test_solve.py#L160)

Runs `'dsa'` on `'graph_coloring1.yaml'` with `'oneagent'` distribution in `'thread'` mode, with a `1`-second solver timeout.

Checks that the subprocess exits successfully. The helper attempts to parse its output, and this test makes no assertion about the parsed result.

### [`test_dsa_oneagent_process`](test_solve.py#L166)

Runs `'dsa'` on `'graph_coloring1.yaml'` with `'oneagent'` distribution in `'process'` mode, with a `3`-second solver timeout.

Checks that the subprocess exits successfully. The helper attempts to parse its output, and this test makes no assertion about the parsed result.

### [`test_dsa_ilp_fgdp`](test_solve.py#L173)

Checks that `run_solve('dsa', 'ilp_fgdp', 'graph_coloring1.yaml', 1)` raises `CalledProcessError`.

## `GraphColoring10`

### [`test_mgm_adhoc`](test_solve.py#L185)

Runs `'mgm'` on `'graph_coloring_10_4_15_0.1.yml'` with `'adhoc'` distribution in `'thread'` mode, with a `2`-second solver timeout.

Checks that the JSON status is `TIMEOUT` and the returned cost is `0`.

### [`test_dpop_oneagent`](test_solve.py#L189)

Runs `'dpop'` on `'graph_coloring_10_4_15_0.1.yml'` with `'oneagent'` distribution in `'thread'` mode, with a `3`-second solver timeout.

Checks that the `'status'` entry in `results` equals `'FINISHED'` and the `'cost'` entry in `results` equals `0`.

## `GraphColoringCsp`

### [`test_dba_adhoc`](test_solve.py#L201)

Runs `'dba'` on `'graph_coloring_csp.yaml'` with `'adhoc'` distribution in `'thread'` mode, with a `3`-second solver timeout.

Checks that the JSON status is `FINISHED` and the returned cost is `0`.

### [`test_dba_adhoc_process`](test_solve.py#L205)

Runs `'dba'` on `'graph_coloring_csp.yaml'` with `'adhoc'` distribution in `'process'` mode, with a `3`-second solver timeout.

Checks that the JSON status is `FINISHED` and the returned cost is `0`.

### [`test_dba_oneagent`](test_solve.py#L210)

Runs `'dba'` on `'graph_coloring_csp.yaml'` with `'oneagent'` distribution in `'thread'` mode, with a `3`-second solver timeout.

Checks that the JSON status is `FINISHED` and the returned cost is `0`.

### [`test_dba_oneagent_params`](test_solve.py#L214)

Runs `'dba'` on `'graph_coloring_csp.yaml'` with `'oneagent'` distribution in `'thread'` mode, with a `3`-second solver timeout and parameters `['infinity:10000', 'max_distance:3']`.

Checks that the JSON status is `FINISHED` and the returned cost is `0`.

### [`test_dba_oneagent_params_process`](test_solve.py#L219)

Runs `'dba'` on `'graph_coloring_csp.yaml'` with `'oneagent'` distribution in `'process'` mode, with a `4`-second solver timeout and parameters `['infinity:10000', 'max_distance:3']`.

Checks that the JSON status is `FINISHED` and the returned cost is `0`.
