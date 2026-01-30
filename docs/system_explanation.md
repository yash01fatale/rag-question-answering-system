Chunk Size Explanation

We used 500 characters with 50 overlap because:

Large enough for semantic meaning

Small enough to avoid embedding noise

Overlap preserves context across boundaries

Improves retrieval continuity

Retrieval Failure Case

Observed failure:

Question: “What is the refund deadline?”

Relevant chunk was split between two segments.

Result:
Retriever returned incomplete context → partial answer.

Solution:
Overlap chunking improved recall.

Metric Tracked

Metric: Query Latency

Measured average:
~320ms retrieval + ~1.5s generation

Used to ensure production readiness.