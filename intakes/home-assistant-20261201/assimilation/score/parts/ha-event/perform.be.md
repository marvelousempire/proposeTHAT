# home-assistant.ha-event

ASKED: event-subscribe. Keep the original owner's authority: Home Assistant.

INPUT: Approved entity list and authenticated local event socket.

SET: Seconds 1–60; max 100 events.

DO: Use the existing candidate source binding: runtime/watch.mjs:watch. Only use the scope of the named fixed operation; no owner ingestion or real target is inferred.

RESULT: Bounded state_changed window; ACK, gaps, normalized events.

REFUSE: Bad auth, malformed frame or disconnect.

RECOVER: Stop and retain gap; new independent read.

EVIDENCE: Actual HA event with matching independently read state. This is the required owner acceptance, not a claim that it occurred.
