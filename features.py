#!/usr/bin/env python3
"""Quantum-ShellX features — 23 CLI modes, one per capability. Pure stdlib."""
from __future__ import annotations

import json

from council import decide
from data import (ENTANGLEMENT_LINKS, FLOWS, NODES, SHELLS, get_flow,
                  get_node, nodes_in_shell)
from engine import (best_route, entanglement_report, seal_trace,
                    security_report, shell_health, superposition_route,
                    trace_flow, validate_path, verify_ledger)
from footprint_mask import mask_session
from gemini_door import door_status
from honeypotx import honeypotx_report
from sandbox_api import detonate_static

SHELL_PAYLOAD_MARKERS = ("shell_escape", "rm_rf", "credential", "exfil", "reverse_shell")

def analyse_shell_payload(data: bytes):
    text = data.decode("utf-8", errors="replace").lower()
    hits = []
    if "escape" in text or "breakout" in text: hits.append("shell_escape")
    if "rm -rf" in text: hits.append("rm_rf")
    if "password" in text or "token" in text or "secret" in text: hits.append("credential")
    if "exfil" in text or "upload to" in text: hits.append("exfil")
    if "reverse shell" in text or "/dev/tcp" in text: hits.append("reverse_shell")
    return {"fingerprints": hits, "node_count": len(text.split()),
            "verdict": "HOLD_IN_CHAMBER" if hits else "ALLOW_STATIC_STUDY"}


def _p(obj):
    print(json.dumps(obj, indent=2, sort_keys=True))


def m_shells(a): _p(SHELLS)
def m_devices(a): _p(nodes_in_shell("device"))
def m_routers(a): _p(nodes_in_shell("router"))
def m_cloud(a): _p(nodes_in_shell("cloud"))
def m_servers(a): _p(nodes_in_shell("server"))
def m_nodes(a): _p(NODES)
def m_flows(a): _p(FLOWS)
def m_trace(a): _p(trace_flow(get_flow(a.flow)))
def m_route(a): _p(best_route())
def m_superposition(a): _p(superposition_route(get_flow(a.flow)))
def m_latency(a): _p({f["id"]: trace_flow(f)["round_trip_ms"] for f in FLOWS})
def m_health(a): _p(shell_health())
def m_security(a): _p(security_report())
def m_quantum(a): _p(entanglement_report())
def m_topology(a):
    _p({"outer": "Quantum Shell 🌌", "shells": [
        {"shell": s["id"], "emoji": s["emoji"],
         "nodes": [n["id"] for n in nodes_in_shell(s["id"])]} for s in SHELLS]})
def m_failover(a):
    t = trace_flow(get_flow(a.flow))
    alt = best_route()
    _p({"flow": a.flow, "primary_verdict": t["verdict"],
        "failover_route": alt["route"], "failover_one_way_ms": alt["one_way_ms"],
        "note": "failover is a model — live rerouting is HOLD-gated"})
def m_audit(a):
    _p({f["id"]: {"valid_path": validate_path(f), "verdict": trace_flow(f)["verdict"]} for f in FLOWS})
def m_ledger(a):
    ok, n = verify_ledger(); _p({"chain_ok": ok, "records": n})
def m_decide(a): _p(decide(get_flow(a.flow)))
def m_submit(a): _p(seal_trace(a.flow))
def m_gemini(a): _p(door_status())
def m_honeypot(a): _p(honeypotx_report())
def m_sandbox(a):
    samples = [
        ("flow-F-001.txt", b"web request device router cloud server app"),
        ("escape-attempt.txt", b"container escape then rm -rf / and exfil token"),
        ("sensor-note.txt", b"temperature sensor reading 21c nominal"),
    ]
    out = {}
    for name, data in samples:
        r = detonate_static(name, data, analyse_shell_payload)
        out[name] = {"verdict": r["report"]["verdict"], "fingerprints": r["report"]["fingerprints"],
                     "executed": r["telemetry"]["executed_sample_code"],
                     "network_attempts": r["telemetry"]["network_attempts"]}
    _p(out)
def m_footprint(a):
    demo_env = {"USER": "darion", "SSH_CLIENT": "10.0.0.2 51234 22", "HISTFILE": "/home/darion/.bash_history", "PATH": "/usr/bin"}
    _p(mask_session(demo_env, {"action": "trace", "own_system": True}))

DISPATCH = {
    "shells": m_shells, "devices": m_devices, "routers": m_routers,
    "cloud": m_cloud, "servers": m_servers, "nodes": m_nodes,
    "flows": m_flows, "trace": m_trace, "route": m_route,
    "superposition": m_superposition, "latency": m_latency,
    "health": m_health, "security": m_security, "quantum": m_quantum,
    "topology": m_topology, "failover": m_failover, "audit": m_audit,
    "ledger": m_ledger, "decide": m_decide, "submit": m_submit,
    "gemini": m_gemini, "honeypot": m_honeypot, "sandbox": m_sandbox,
    "footprint": m_footprint,
}
MODES = ["shells", "devices", "routers", "cloud", "servers", "nodes",
         "flows", "trace", "route", "superposition", "latency", "health",
         "security", "quantum", "topology", "failover", "audit", "ledger",
         "decide", "gemini", "honeypot", "sandbox", "footprint"]  # 23 modes; submit + check are actions
