# home-assistant.monitor

ASKED: monitor-watch. Keep the original owner's authority: MonitorTHAT.

INPUT: Bounded event and state receipt.

SET: 15-second candidate minimum; owner schedule, dedupe and alert policy.

DO: Use the existing candidate source binding: runtime/watch.mjs:watch. Only use the scope of the named fixed operation; no owner ingestion or real target is inferred.

RESULT: Candidate watch input and state/gap evidence.

REFUSE: No ACK or event continuity; absent owner grant.

RECOVER: Fresh read; owner correlates, deduplicates and configures watch.

EVIDENCE: Actual MonitorTHAT watch and delivered/acknowledged alert from authorized fixture. This is the required owner acceptance, not a claim that it occurred.
