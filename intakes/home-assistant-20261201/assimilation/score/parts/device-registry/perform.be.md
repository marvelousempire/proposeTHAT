# home-assistant.device-registry

ASKED: device-register. Keep the original owner's authority: Home Assistant / TableTHAT.

INPUT: Explicit selected controller/entity identity.

SET: Stable controller and entity ID; no automatic discovery.

DO: Use the existing candidate source binding: runtime/custody.mjs:validateConfig. Only use the scope of the named fixed operation; no owner ingestion or real target is inferred.

RESULT: Local enrolled entity descriptors.

REFUSE: Unknown or duplicate identity.

RECOVER: Existing HA device registry and TableTHAT owner reconcile.

EVIDENCE: Actual approved device/area/registry relationship readback. This is the required owner acceptance, not a claim that it occurred.
