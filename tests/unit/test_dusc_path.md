# D-UC search paths

Checks how the replication search represents and extends paths through agent neighborhoods. [test_dusc_path.py](test_dusc_path.py)

Run with `uv run python -m pytest tests/unit/test_dusc_path.py`.

## Tests

### [`test_linear`](test_dusc_path.py#L215)

Calls `G.add_edge('A', 'B', cost=1)`, calls `G.add_edge('B', 'C', cost=1)`, calls `G.add_edge('C', 'D', cost=1)`, and captures `init('A')` in `visited`.

Checks that `visited` equals `['A', 'B', 'C', 'D']`.

### [`test_one_branch`](test_dusc_path.py#L229)

Calls `G.add_edge('B', 'C', cost=1)`, calls `G.add_edge('B', 'D', cost=1)`, calls `G.add_edge('C', 'E', cost=1)`, and captures `init('A')` in `visited`.

Checks that `visited` equals `['A', 'B', 'D', 'C', 'E']` or `visited` equals `['A', 'B', 'C', 'D', 'E']`.

### [`test_no_cheapest_neighbor_first`](test_dusc_path.py#L246)

Calls `G.add_edge('B', 'F', cost=1)`, calls `G.add_edge('C', 'E', cost=5)`, calls `G.add_edge('C', 'D', cost=4)`, and captures `init('A')` in `visited`.

Checks that `visited` equals `['A', 'C', 'B', 'F', 'D', 'E']`.

### [`test_one_loop`](test_dusc_path.py#L266)

Calls `G.add_edge('A', 'B', cost=1)`, calls `G.add_edge('A', 'C', cost=2)`, calls `G.add_edge('B', 'C', cost=1)`, and captures `init('A')` in `visited`.

Checks that `visited` equals `['A', 'B', 'C']` or `visited` equals `visited` and `visited` equals `['A', 'C', 'B']`.

### [`test_one_loop_2`](test_dusc_path.py#L279)

Calls `G.add_edge('D', 'E', cost=2)`, calls `G.add_edge('E', 'F', cost=5)`, calls `G.add_edge('D', 'G', cost=1)`, and captures `init('A')` in `visited`.

Checks that `visited` equals `['A', 'B', 'C', 'D', 'E', 'G', 'F']` or `visited` equals `['A', 'B', 'C', 'D', 'G', 'E', 'F']`.

### [`test_complex`](test_dusc_path.py#L299)

Calls `G.add_edge('D', 'I', cost=3)`, calls `G.add_edge('E', 'I', cost=1)`, calls `G.add_edge('E', 'G', cost=2)`, and captures `init('A')` in `visited`.

The test checks the following.

- `visited[0]` equals `'A'`.
- `visited[1]` equals `'B'`.
- `visited[2]` equals `'C'` and `visited[3]` equals `'E'` or `visited[3]` equals `'C'` and `visited[2]` equals `'E'`.
- `visited[4]` equals `'I'`.
- `visited[5]` equals `'D'` and `visited[6]` equals `'G'` or `visited[6]` equals `'D'` and `visited[5]` equals `'G'`.
- `visited[7]` equals `'H'`.
- `visited[8]` equals `'F'`.
