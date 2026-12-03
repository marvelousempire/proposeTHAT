# home-assistant.sah

ASKED: sah-evidence. Keep the original owner's authority: SH / SAH.

INPUT: Sanitized observations and existing local SAH snapshot.

SET: 30s observation TTL; owner source revision.

DO: Use the existing candidate source binding: runtime/owners.mjs:writeObservations,readOwners,handoff. Only use the scope of the named fixed operation; no owner ingestion or real target is inferred.

RESULT: Exact primary observation envelope + sidecar digest; snapshot freshness.

REFUSE: Unverified source, stale snapshot, digest mismatch.

RECOVER: Re-read existing owner and register adapter via SAH.

EVIDENCE: SAH accepts/reopens exact observation in its real store; no new scheduler. This is the required owner acceptance, not a claim that it occurred.
