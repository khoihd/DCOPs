# Agent startup and message exchange

Exercises small computations through the agent framework and checks the resulting lifecycle and message behavior. [test_agentfw.py](test_agentfw.py)

Run with `uv run python -m pytest tests/unit/test_agentfw.py`.

## `AgentFwTest`

### [`test_sendmsg_counts`](test_agentfw.py#L42)

Registers computations `c1` and `c2` on two agents and checks that the counters and destination queue start empty. Posting from `c1` to `c2` increments the sender’s count and queues one message, while the destination’s sent count stays zero. Pulling the message from the queue must preserve its source, destination, and payload.

### [`test_sendmsg_two_neighbors`](test_agentfw.py#L73)

Starts three local agents. The first sends one message each to `c2` and `c3` on startup. Both handlers must report receipt within one second, and the sender must record exactly two sends.

### [`test_send_received_from`](test_agentfw.py#L133)

Posts a message from a computation on `a1` and waits for the receiver on `a2`. The handler must report receipt within one second and identify `a1` as the source agent.
