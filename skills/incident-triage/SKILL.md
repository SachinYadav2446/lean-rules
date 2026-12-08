---
name: incident-triage
category: skill
description: Fast, structured production incident triage prioritizing recovery over guessing.
prevents: Prolonged outages, blind restarts, and lost forensic evidence.
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Incident Triage

1. **Assess blast radius:** Identify what is failing, who is impacted, and when it started (correlate with recent deploys or config changes).
2. **Stabilize first:** If a recent deploy/flag caused the regression, roll back or toggle the feature flag before debugging root cause.
3. **Preserve evidence:** Capture relevant logs, error rates, and metrics before restarting or scaling pods.
4. **Isolate the failing dependency:** Check health of DB, cache, queues, external APIs, and resource limits (CPU, memory, disk, connections).
5. **Document follow-ups:** Record the timeline, root cause, and a concrete regression test or alert to prevent recurrence.
