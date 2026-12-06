#!/usr/bin/env python3
"""Quantum-ShellX council — Gemini Pro DECIDER seat + Muse advisor.

Pattern: MAP -> MODEL -> STRESS -> DECIDE, thinking tiers by flow size,
tighten-only (a seat can only move PROCEED -> CONDITIONAL -> HOLD, never
loosen). Muse advisor gives exactly 4 advice items, decision_authority
none. Offline authoritative; the live Gemini door (gemini_door.py) is
key-gated and can only tighten. live_calls=0 in this module.
"""
from __future__ import annotations

from data import HOLD_GATES

LIVE_CALLS = 0
DECIDER = {"seat": "DECIDER", "engine": "gemini-2.5-pro",
           "model": "google/gemini-carbon-4-extended-pro-thinking",
           "phases": ["MAP", "MODEL", "STRESS", "DECIDE"]}
ADVISOR = {"seat": "ADVISOR", "name": "Muse (Meta)", "models": ["muse-spark-1.1", "muse-wonder-1.0"],
           "decision_authority": "none", "advice_items": 4}

MUSE_ADVICE = [
    "Keep the shell order strict — no flow may skip the Router or Cloud shell.",
    "Treat any offline node as a hard HOLD, never reroute silently in a sealed trace.",
    "Flag unencrypted hops even when latency is fine — security outranks speed.",
    "Live network, router, QKD and quantum-hardware actions stay HOLD-gated for a human.",
]


def thinking_tier(flow):
    n = len(flow["path"])
    if n <= 2:
        return 2048
    if n <= 4:
        return 8192
    return 32768


def decide(flow):
    from engine import trace_flow
    t = trace_flow(flow)
    verdict = t["verdict"]  # tighten-only: council never loosens this
    return {"verdict": verdict, "flow": flow["id"],
            "reasons": t["blockers"] + t["soft"],
            "decider": DECIDER, "advisor": ADVISOR, "advice": MUSE_ADVICE,
            "thinking_budget": thinking_tier(flow),
            "hold_gates": HOLD_GATES, "live_calls": LIVE_CALLS}
