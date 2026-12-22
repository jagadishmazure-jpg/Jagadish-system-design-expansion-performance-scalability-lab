# Notes - Performance and Scalability

- Performance = one user, empty system. Scalability = many users, shared work.
- Latency vs throughput; batching trades one for the other.
- Little's Law: in-flight = arrival rate x latency.
- Amdahl's Law: the serial fraction is the wall; hunt the bottleneck.
- Estimation: per-day -> per-second -> peak; read/write split; storage/day.
- Latency ladder: memory ~100ns, disk ~1000x, same building ~0.5ms, cross-ocean ~150ms.
- Learners: work through our Confluence pages and this portfolio lab together.
