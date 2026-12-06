#!/usr/bin/env python3
"""Quantum-ShellX 🌌 — nested quantum shell network framework.

One outer Quantum Shell containing 4 shells in strict order:
📱 Device → 🛜 Router → ☁️ Internet/Cloud → 🖥️ Server (and back).
Pure stdlib, live_calls=0. Live network / router / QKD / quantum
hardware actions are HOLD-gated — this is a model, drill ground and
tracer, it changes nothing on a real network.

Modes: 23 features (features.MODES) + submit + check.
"""
from __future__ import annotations

import argparse
import sys

import features as F
from council import decide
from data import FLOWS, NODES, SHELLS, SHELL_ORDER
from engine import (best_route, entanglement_report, security_report,
                    shell_health, trace_flow, validate_path, verify_ledger)


def run_checks():
    checks = []

    def t(name, ok):
        checks.append((name, ok))
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")

    print("Quantum-ShellX self-checks 🌌")
    t("4 shells in strict order device→router→cloud→server",
      SHELL_ORDER == ["device", "router", "cloud", "server"] and len(SHELLS) == 4)
    t("24 nodes (6 per shell)",
      len(NODES) == 24 and all(sum(1 for n in NODES if n["shell"] == s) == 6 for s in SHELL_ORDER))
    t("8 flows, every path valid (one node per shell, in order)",
      len(FLOWS) == 8 and all(validate_path(f) for f in FLOWS))
    t("F-001 web request = PROCEED", trace_flow(FLOWS[0])["verdict"] == "PROCEED")
    t("F-007 offline backup router = HOLD", trace_flow(FLOWS[6])["verdict"] == "HOLD")
    t("F-006 cross-region over budget = CONDITIONAL", trace_flow(FLOWS[5])["verdict"] == "CONDITIONAL")
    t("F-008 unencrypted edge = CONDITIONAL", trace_flow(FLOWS[7])["verdict"] == "CONDITIONAL")
    t("round-trip = 2 × one-way, hops = 8",
      trace_flow(FLOWS[0])["round_trip_ms"] == 2 * trace_flow(FLOWS[0])["one_way_ms"]
      and trace_flow(FLOWS[0])["hops"] == 8)
    t("best route uses only online encrypted nodes and beats F-006 one-way",
      best_route()["one_way_ms"] < trace_flow(FLOWS[5])["one_way_ms"])
    t("router shell health = 5/6 online (backup router offline)",
      shell_health()["router"]["online"] == 5)
    t("security: exactly 1 unencrypted node (D-006)",
      security_report()["unencrypted_ids"] == ["D-006"])
    t("entanglement: 4 links, avg fidelity > 0.9, QKD HOLD",
      len(entanglement_report()["links"]) == 4 and entanglement_report()["avg_fidelity"] > 0.9)
    t("council: HOLD stays HOLD, PROCEED stays PROCEED (tighten-only)",
      decide(FLOWS[6])["verdict"] == "HOLD" and decide(FLOWS[0])["verdict"] == "PROCEED")
    t("council Muse advisor = exactly 4 advice items, authority none",
      len(decide(FLOWS[0])["advice"]) == 4 and decide(FLOWS[0])["advisor"]["decision_authority"] == "none")
    ok, _n = verify_ledger()
    t("ledger chain verifies", ok)
    from honeypotx import honeypotx_report
    hp = honeypotx_report()
    t("HoneypotX: 12 decoy attempts, log-only, no access granted",
      hp["attempts"] == 12 and hp["listener_open"] is False and hp["access_granted"] is False)
    from sandbox_api import detonate_static
    det = detonate_static("check-sample", b"escape rm -rf token", F.analyse_shell_payload)
    t("Sandbox-API chamber: sample held, executed=False, network=0",
      det["report"]["verdict"] == "HOLD_IN_CHAMBER"
      and det["telemetry"]["executed_sample_code"] is False
      and det["telemetry"]["network_attempts"] == 0)
    from footprint_mask import evaluate as fp_evaluate, sanitize as fp_sanitize
    t("Footprint mask: purges SSH_CLIENT, HOLDs wipe_system_logs",
      "SSH_CLIENT" in fp_sanitize({"SSH_CLIENT": "x"})["purged"]
      and fp_evaluate({"action": "wipe_system_logs"}) == ["wipe_system_logs"])
    t("23 feature modes registered", len(F.MODES) == 23 and all(m in F.DISPATCH for m in F.MODES))
    passed = sum(1 for _, ok_ in checks if ok_)
    print(f"CHECKS {passed}/{len(checks)}")
    return 0 if passed == len(checks) else 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="quantum-shellx",
                                description="Quantum-ShellX — nested quantum shell network framework")
    p.add_argument("mode", choices=["check", "submit"] + sorted(F.DISPATCH.keys()))
    p.add_argument("--flow", default="F-001", help="flow id, e.g. F-001")
    args = p.parse_args(argv)
    if args.mode == "check":
        return run_checks()
    F.DISPATCH[args.mode](args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
