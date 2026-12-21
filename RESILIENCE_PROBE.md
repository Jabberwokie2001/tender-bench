# Browser Session Recovery Probe

When a long browser-hosted assistant thread stops returning answers while local files remain intact, separate session availability from project state before rebuilding anything:

1. **Test A (minimal reply):** Send a context-free check (for example, `Reply with BLUE`). A failure indicates the active thread or service path is blocked.
2. **Test B (fresh thread):** Repeat Test A in a new session on the same interface. Success in the new thread points to a thread-specific stall rather than a service outage.
3. **Test C (state recall):** Once a thread responds, verify one concrete file hash or recent commit against disk before running any mutating command.

Keep failure labels separate: `hiccup` (stalled reply, disk intact), `hydration_fail` (initial seed failed to load), `state_divergence` (thread model disagrees with disk), and `context_collapse` (prior constraints dropped).
