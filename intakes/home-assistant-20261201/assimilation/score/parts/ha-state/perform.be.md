# home-assistant.ha-state

ASKED: state-read. Keep the original owner's authority: Home Assistant.

INPUT: Registered entity + local credential.

SET: Entity/unit/value allowlist; 4s; 128KiB.

DO: Use the existing candidate source binding: runtime/observation.mjs:readEntity. Only use the scope of the named fixed operation; no owner ingestion or real target is inferred.

RESULT: Numeric or enum state, observation time and exact evidence.

REFUSE: Wrong entity, unsupported state, denied or stale time.

RECOVER: Fresh authorized read; no physical inference.

EVIDENCE: Actual isolated HA REST read and independent value comparison. This is the required owner acceptance, not a claim that it occurred.
