# Research review

- Date: 2026-11-23 (America/New_York)
- Source: ClusterThat measurements on 2026-11-23 (owner-approved close-out, boss message t48u)
- Why Guide: Since about 2026-11-11 the NAS default route is via 10.77.0.2 on eth1 (Spark's 10GbE link), so NAS internet depends on Spark's nas-egress-via-dgx NAT service.
- Declaration of intent: Make the LAN router the preferred gateway so Gitea's GitHub mirrors do not depend on Spark.
- Existing stackTHAT matches: Gitea push mirrors, Spark nas-egress-via-dgx.service, boss/clusterthat receipts/github-push-mirrors-20261123/
- Super Rick / Scrappy-Doo / Queen Yeah Right / Ace Roundup: pending (no quality review requested this filing)
- Decision: HOLD — needs UGOS admin; no passwordless sudo for abrownsanta; not attempted
- Actual install/test: not performed

Read-only state measured 2026-11-23 about 11:52 AM ET over SSH (port 74, abrownsanta):
- `ip -4 route`: `default via 10.77.0.2 dev eth1`; `192.168.5.0/24 dev eth0 src 192.168.5.119`.
- `/etc/network/ugos.d/multi-gateway`: `v4: eth1 eth0` (eth1 first).
- `sudo -n true`: "a password is required".

Why not done: changing the default route from a session that may itself ride that route can cut off Gitea and the SSH session, the change has to persist through UGOS's own network manager (a raw `ip route` edit is lost on reboot), and there is no non-interactive admin path. The boss ruled out rebooting the NAS.

Safe path for the owner: in the UGOS web UI (https://192.168.5.119:9443) > Control Panel > Network, set eth0 (LAN, 192.168.5.x) as the default/preferred gateway and keep eth1 (10.77.0.1/30) for the Spark link without a gateway. Then check from the NAS that `ip route` shows `default via <router> dev eth0`, `curl -I https://github.com` succeeds, and one push-mirror sync works. Only after that can Spark's `nas-egress-via-dgx.service` be disabled (keep it until then).
