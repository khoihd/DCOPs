# Replication path queues

Checks path insertion, selection, and ordering, including performance comparisons. [test_replication_path_utils.py](test_replication_path_utils.py)

Run with `uv run python -m pytest tests/unit/test_replication_path_utils.py`.

Run the performance cases with `uv run python -m pytest tests/unit/test_replication_path_utils.py -m perf`.

## Tests

### [`test_path_head`](test_replication_path_utils.py#L45)

Sets `path` to `('a1', 'a2', 'a3')`.

Checks that `head(path)` equals `'a1'` and `head([])` is `None`.

### [`test_path_iter`](test_replication_path_utils.py#L52)

Captures `iter(path)` in `it`.

The test checks the following.

- `next(it)` equals `'a1'`.
- `next(it)` equals `'a2'`.
- `next(it)` equals `'a3'`.
- `next(it)` raises `StopIteration`.

### [`test_path_last`](test_replication_path_utils.py#L62)

Checks that `last(['a1', 'a2', 'a3'])` equals `'a3'` and `last([])` is `None`.

### [`test_path_before_last`](test_replication_path_utils.py#L68)

Checks that `before_last(['a1', 'a2', 'a3'])` equals `'a2'`, `before_last(['a1'])` raises `IndexError`, and `before_last([])` raises `IndexError`.

### [`test_filter_missing_agents_paths`](test_replication_path_utils.py#L78)

Captures `filter_missing_agents_paths(paths, removed)` in `filtered`.

Checks that the length of `filtered` equals `2`.

### [`test_filter_missing_agents_paths_2`](test_replication_path_utils.py#L93)

- Sets `paths` to `[(1, ('a28', 'a16')), (1, ('a28', 'a22')), (1, ('a28', 'a32')), (1, ('a28', 'a35')), (1, ('a28', 'a02')), (1, ('a28', 'a20')), (1, ('a28', 'a06')), (1, ('a28', 'a03')), (1, ('a28', 'a26')), (1, ('a28', 'a14')), (1, ('a28', 'a24')), (11, ('a28', 'a18', '__hosting__'))]`.
- Captures `filter_missing_agents_paths(paths, removed)` in `filtered`.

Checks that the length of `filtered` equals `len(paths)`.

### [`test_bench_filter_missing_agents_paths`](test_replication_path_utils.py#L116)

Calls `benchmark(to_bench)`.

Checks that `True` evaluates to true.
Marked `perf`. Use `-m perf` to select it.

### [`test_path_serialization`](test_replication_path_utils.py#L143)

Converts `p` to its simple representation in `r`.

Checks that `r` contains `'__qualname__'` and `r[0]` equals `'a2'`.

### [`test_path_unserialize`](test_replication_path_utils.py#L152)

Sets `given` to `('a2', 'a3', '__hosting__')`, converts `given` to its simple representation in `r`, and reconstructs `obtained` from `r`.

Checks that `given` equals `obtained`.

### [`test_remove_path`](test_replication_path_utils.py#L159)

- Sets `paths` to `[(3, ('a2', 'a9', 'a4', 'a8')), (2, ('a2', 'a3')), (3, ('a2', 'a3', 'a4')), (6, ('a5', 'a3', 'a4')), (4, ('a2', 'a3', 'a4', 'a12')), (9, ('a2', 'a4', 'a4')), (3, ('a2', 'a4', 'a4', 'a8')), (3, ('a2', 'a5', 'a4', 'a8')), (3, ('a2', 'a3', 'a4', 'a8')), (3, ('a1', 'a3', 'a4')), (4, ('a2', 'a3', 'a4', 'a1', 'a5'))]`.
- Calls `paths.sort()`.
- Calls `remove_path(paths, ('a2', 'a3', 'a4'))`.

Checks that the length of `paths` equals `10`.

Calls `remove_path(paths, ('a2', 'foo', 'a4'))`.
Checks that the length of `paths` equals `10`.

### [`test_remove_path_bench`](test_replication_path_utils.py#L182)

Calls `benchmark(to_bench)`.

Checks that `True` evaluates to true.
Marked `perf`. Use `-m perf` to select it.

### [`test_pathtable_serialize`](test_replication_path_utils.py#L209)

Converts `table` to its simple representation in `r`.

Checks that `r` evaluates to true.

### [`test_pathtable_unserialize`](test_replication_path_utils.py#L220)

Converts `table` to its simple representation in `r`.
Checks that `r` evaluates to true.

Reconstructs `obtained` from `r`.
Checks that `obtained` equals `table`.

### [`test_affordable_path_from`](test_replication_path_utils.py#L232)

Captures `affordable_path_from(('a2', 'a3'), 3, table)` in `paths`.

Checks that the length of `list(paths)` equals `3`.

### [`test_bench_affordable_path_from`](test_replication_path_utils.py#L252)

Calls `benchmark(to_bench)`.

Checks that `True` evaluates to true.
Marked `perf`. Use `-m perf` to select it.
