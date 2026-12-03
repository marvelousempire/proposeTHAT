# home-assistant.sensor

ASKED: sensor-ingest. Keep the original owner's authority: ESPHome / Home Assistant.

INPUT: Approved sensor entity and declared unit.

SET: Numeric unit, local controller and supported device.

DO: Use the existing candidate source binding: runtime/observation.mjs:normalize. Only use the scope of the named fixed operation; no owner ingestion or real target is inferred.

RESULT: Normalized sensor value and provenance.

REFUSE: Unknown sensor or invalid unit.

RECOVER: Owner qualifies actual ESPHome/MQTT source; no discovery by default.

EVIDENCE: Actual sensor read and independent measurement comparison. This is the required owner acceptance, not a claim that it occurred.
