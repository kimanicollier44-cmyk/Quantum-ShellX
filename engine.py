#!/usr/bin/env python3
"""Quantum-ShellX engine — trace, route, latency, health, security, ledger.

A flow must cross the shells in order: Device → Router → Cloud → Server,
then the answer returns Server → Cloud → Router → Device.
Verdicts: PROCEED (clean) / CONDITIONAL (soft issue) / HOLD (blocker).
Pure stdlib, live_calls=0, no real network is touched.
"""
from __future__ import annotations

import hashlib
import json
import os

from data import (ENTANGLEMENT_LINKS, FLOWS, NODES, SHELL_ORDER, SHELLS,
                  get_flow, get_node, nodes_in_shell)

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER_PATH = os.path.join(HERE, "ledger.jsonl")


def validate_path(flow):
    """Path must hold exactly one node per shell, in shell order."""
    shells = [get_node(nid)["shell"] for nid in flow["path"]]
    return shells == SHELL_ORDER


def trace_flow(flow):
    """Full round-trip trace for one flow."""
    nodes = [get_node(nid) for nid in flow["path"]]
    one_way = sum(n["latency_ms"] for n in nodes)
    blockers, soft = [], []
    for n in nodes:
        if n["status"] != "online":
            blockers.append(f"node offline: {n['id']} ({n['name']}) in {n['shell']} shell")
        if not n["encrypted"]:
            soft.append(f"unencrypted node: {n['id']} ({n['name']}) in {n['shell']} shell")
    if one_way * 2 > flow["budget_ms"]:
        soft.append(f"round-trip latency {one_way * 2}ms over budget {flow['budget_ms']}ms")
    if blockers:
        verdict = "HOLD"
    elif soft:
        verdict = "CONDITIONAL"
    else:
        verdict = "PROCEED"
    return {
        "flow": flow["id"], "name": flow["name"],
        "outbound": [n["id"] for n in nodes],
        "return": [n["id"] for n in reversed(nodes)],
        "hops": len(nodes) * 2,
        "one_way_ms": one_way, "round_trip_ms": one_way * 2,
        "budget_ms": flow["budget_ms"],
        "blockers": blockers, "soft": soft, "verdict": verdict,
    }


def best_route(shell_from="device", shell_to="server"):
    """Lowest-latency online encrypted node per shell, in order."""
    chosen = []
    for sid in SHELL_ORDER:
        cands = [n for n in nodes_in_shell(sid)
                 if n["status"] == "online" and n["encrypted"]]
        chosen.append(min(cands, key=lambda n: n["latency_ms"]))
    return {"route": [n["id"] for n in chosen],
            "one_way_ms": sum(n["latency_ms"] for n in chosen)}


def superposition_route(flow):
    """Quantum-flavoured routing model: evaluate the flow's path AND the
    best route 'in superposition', collapse to the faster one.
    This is a classical model — no quantum advantage is claimed."""
    a = trace_flow(flow)
    b = best_route()
    winner = flow["path"] if a["one_way_ms"] <= b["one_way_ms"] else b["route"]
    return {"candidates": [flow["path"], b["route"]],
            "latencies_ms": [a["one_way_ms"], b["one_way_ms"]],
            "collapsed": winner, "live_quantum_hardware": False}


def shell_health():
    out = {}
    for s in SHELLS:
        ns = nodes_in_shell(s["id"])
        online = sum(1 for n in ns if n["status"] == "online")
        out[s["id"]] = {"nodes": len(ns), "online": online,
                        "health": round(online / len(ns), 3) if ns else 0.0}
    return out


def security_report():
    total = len(NODES)
    enc = sum(1 for n in NODES if n["encrypted"])
    return {"nodes": total, "encrypted": enc, "unencrypted": total - enc,
            "coverage": round(enc / total, 3),
            "unencrypted_ids": [n["id"] for n in NODES if not n["encrypted"]]}


def entanglement_report():
    avg = round(sum(l["fidelity"] for l in ENTANGLEMENT_LINKS) / len(ENTANGLEMENT_LINKS), 4)
    return {"links": ENTANGLEMENT_LINKS, "avg_fidelity": avg,
            "qkd": "HOLD — plan-only, live QKD is a HOLD gate",
            "live_quantum_hardware": False}


def _chain_hash(prev, payload):
    return hashlib.sha256((prev + json.dumps(payload, sort_keys=True)).encode()).hexdigest()


def seal_trace(flow_id):
    """Seal a trace into the sha256 hash-chained ledger — PROCEED only."""
    from council import decide
    flow = get_flow(flow_id)
    verdict = decide(flow)
    if verdict["verdict"] != "PROCEED":
        return {"sealed": False, "verdict": verdict["verdict"]}
    prev = "GENESIS"
    if os.path.exists(LEDGER_PATH):
        with open(LEDGER_PATH, encoding="utf-8") as fh:
            lines = [l for l in fh.read().splitlines() if l.strip()]
            if lines:
                prev = json.loads(lines[-1])["hash"]
    payload = {"flow": flow_id, "route": flow["path"],
               "round_trip_ms": trace_flow(flow)["round_trip_ms"]}
    rec = {"prev": prev, "payload": payload, "hash": _chain_hash(prev, payload)}
    with open(LEDGER_PATH, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")
    return {"sealed": True, "verdict": "PROCEED", "hash": rec["hash"]}


def verify_ledger():
    if not os.path.exists(LEDGER_PATH):
        return True, 0
    prev, n = "GENESIS", 0
    with open(LEDGER_PATH, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec["prev"] != prev or rec["hash"] != _chain_hash(prev, rec["payload"]):
                return False, n
            prev, n = rec["hash"], n + 1
    return True, n
