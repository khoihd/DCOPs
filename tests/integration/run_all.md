# Standalone integration test runner

Source [run_all.py](run_all.py). The runner sits alongside historical integration scripts and is outside the default pytest collection.

## [`run_all_integ_tests`](run_all.py#L37)

Looks for Python files directly inside `tests/integration`, imports each module, and calls its `run_test` function if present. The scan is one level deep, so it does not reach the `end2end` subfolder.

The summary counts a return value equal to `0` as success and any other return value as failure. An exception from `run_test` is recorded as an error. A module with no `run_test` is listed separately. Imports occur before this exception handling, so a broken import can stop the runner before it prints the summary.
