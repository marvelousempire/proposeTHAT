# Universal ACT V5 projection plan — executable read-only slice

This implements the **selector only**, not the ACT Canvas renderer or installation system.

```sh
python3 -m unittest discover -s tests -v
python3 plan_projection.py --input fixtures/lemo-unverified.json
```

The input names the subject, exact source/output verification, and real owner-observed seats/receivers. Source and output must be verified; seats must have fresh owner-backed health, compatible capabilities and authorization; receivers must have qualified revision and health. The response offers **Bone Fast Look** and/or **Full Grand Canvas** only when the corresponding receiver is independently verified. It never substitutes an ordinary Fast Look for Bone.

**Safety:** It never fetches sources, runs code, allocates ports, installs tools, or says that a live target is operating. The Lemo-Opuscar fixture intentionally HOLDS because no film has been rendered on the machine. The passing test fixture is simulated and is not real hardware evidence.

Owner alignment: ACT V5 Grand Canvas handbook; Adapter Engine RL-ADAPTER-ENGINE-001; SkillTHAT research packet; stackTHAT inventory; ClusterTHAT, NetworkTHAT, MonitorTHAT owner witnesses; Automata separate approval/dispatch. Follow-up implementation must consume real owner APIs, render a native ACT cassette and independently prove save/Return/restore.
