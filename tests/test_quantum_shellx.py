#!/usr/bin/env python3
"""Quantum-ShellX tests — shells, traces, routing, security, council, ledger."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from council import MUSE_ADVICE, decide, thinking_tier
from data import (ENTANGLEMENT_LINKS, FLOWS, NODES, SHELL_ORDER, SHELLS,
                  get_flow, get_node, nodes_in_shell)
from engine import (best_route, entanglement_report, seal_trace,
                    security_report, shell_health, superposition_route,
                    trace_flow, validate_path, verify_ledger)
from features import DISPATCH, MODES
from gemini_door import door_status


def test_four_shells_in_order():
    assert [s["id"] for s in SHELLS] == ["device", "router", "cloud", "server"]
    assert SHELL_ORDER == ["device", "router", "cloud", "server"]

def test_shell_roles_match_video():
    roles = {s["id"]: s["role"] for s in SHELLS}
    assert "Computers" in roles["device"] and "sensors" in roles["device"]
    assert "traffic control" in roles["router"]
    assert "global connectivity" in roles["cloud"]
    assert "AI models" in roles["server"]

def test_24_nodes_six_per_shell():
    assert len(NODES) == 24
    for sid in SHELL_ORDER:
        assert len(nodes_in_shell(sid)) == 6

def test_8_flows_all_valid_paths():
    assert len(FLOWS) == 8 and all(validate_path(f) for f in FLOWS)

def test_f001_proceed():
    t = trace_flow(get_flow("F-001")); assert t["verdict"] == "PROCEED" and t["blockers"] == []

def test_f007_offline_router_hold():
    t = trace_flow(get_flow("F-007")); assert t["verdict"] == "HOLD"
    assert any("offline" in b for b in t["blockers"])

def test_f006_over_budget_conditional():
    t = trace_flow(get_flow("F-006")); assert t["verdict"] == "CONDITIONAL"
    assert any("over budget" in s for s in t["soft"])

def test_f008_unencrypted_conditional():
    t = trace_flow(get_flow("F-008")); assert t["verdict"] == "CONDITIONAL"
    assert any("unencrypted" in s for s in t["soft"])

def test_round_trip_math():
    t = trace_flow(get_flow("F-001"))
    assert t["round_trip_ms"] == 2 * t["one_way_ms"] and t["hops"] == 8

def test_return_path_is_reverse():
    t = trace_flow(get_flow("F-002")); assert t["return"] == list(reversed(t["outbound"]))

def test_best_route_online_encrypted_only():
    r = best_route()
    for nid in r["route"]:
        n = get_node(nid); assert n["status"] == "online" and n["encrypted"]

def test_best_route_one_node_per_shell():
    r = best_route(); assert [get_node(n)["shell"] for n in r["route"]] == SHELL_ORDER

def test_superposition_collapses_to_faster():
    s = superposition_route(get_flow("F-006"))
    assert s["collapsed"] == s["candidates"][s["latencies_ms"].index(min(s["latencies_ms"]))]
    assert s["live_quantum_hardware"] is False

def test_router_health_five_of_six():
    h = shell_health(); assert h["router"]["online"] == 5 and h["router"]["nodes"] == 6

def test_device_health_full():
    assert shell_health()["device"]["health"] == 1.0

def test_security_one_unencrypted():
    r = security_report(); assert r["unencrypted_ids"] == ["D-006"] and r["encrypted"] == 23

def test_entanglement_links():
    r = entanglement_report(); assert len(ENTANGLEMENT_LINKS) == 4 and r["avg_fidelity"] > 0.9
    assert "HOLD" in r["qkd"]

def test_council_tighten_only_hold():
    assert decide(get_flow("F-007"))["verdict"] == "HOLD"

def test_council_proceed_clean():
    assert decide(get_flow("F-001"))["verdict"] == "PROCEED"

def test_muse_advice_exactly_four():
    assert len(MUSE_ADVICE) == 4 and len(decide(get_flow("F-001"))["advice"]) == 4

def test_thinking_tiers():
    assert thinking_tier(get_flow("F-001")) == 8192

def test_gemini_door_off_without_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert door_status()["door"] == "OFF" and door_status()["verified_live"] is False

def test_23_modes_registered():
    assert len(MODES) == 23 and all(m in DISPATCH for m in MODES)

def test_ledger_seal_and_verify(tmp_path, monkeypatch):
    import engine
    monkeypatch.setattr(engine, "LEDGER_PATH", str(tmp_path / "ledger.jsonl"))
    r = seal_trace("F-001"); assert r["sealed"] is True
    ok, n = verify_ledger(); assert ok is True and n == 1
    assert seal_trace("F-007")["sealed"] is False  # HOLD seals nothing

# --- merged layers: HoneypotX, Sandbox-API, sysadmin-footprint-mask ---

def test_sandbox_api_verbatim_hash():
    import hashlib
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sandbox_api.py")
    assert hashlib.sha256(open(p, "rb").read()).hexdigest() == "28b3365c0466027079a4985520840f6532d7d9a0c5b4239b840e561f06de54b0"

def test_chamber_never_executes():
    from sandbox_api import detonate_static
    from features import analyse_shell_payload
    r = detonate_static("s", b"plain sensor note", analyse_shell_payload)
    assert r["telemetry"]["executed_sample_code"] is False and r["telemetry"]["network_attempts"] == 0
    assert r["report"]["verdict"] == "ALLOW_STATIC_STUDY"

def test_chamber_holds_escape_payload():
    from sandbox_api import detonate_static
    from features import analyse_shell_payload
    r = detonate_static("s", b"container escape rm -rf token exfil", analyse_shell_payload)
    assert r["report"]["verdict"] == "HOLD_IN_CHAMBER" and len(r["report"]["fingerprints"]) >= 3

def test_honeypotx_12_attempts_log_only():
    from honeypotx import honeypotx_report
    r = honeypotx_report()
    assert r["attempts"] == 12 and r["listener_open"] is False and r["access_granted"] is False

def test_honeypotx_classes_and_top_threat():
    from honeypotx import honeypotx_report
    r = honeypotx_report()
    assert r["by_kind"] == {"scanner": 4, "credential_harvest": 3, "shell_escape_probe": 2, "sqli_probe": 2, "malware_upload": 1}
    assert r["top_threat_score"] == 100 and "Decoy-Shell" in r["bursts"]

def test_footprint_purge_vars():
    from footprint_mask import PURGE_VARS, sanitize
    assert len(PURGE_VARS) == 9
    s = sanitize({"SSH_CLIENT": "x", "HISTFILE": "/h", "KEEP": "1"})
    assert "SSH_CLIENT" in s["purged"] and "HISTFILE" in s["purged"] and s["clean_env"]["KEEP"] == "1"
    assert s["workspace"] == "/tmp/secure-workspace" and s["workspace_mode"] == "0700"

def test_footprint_leaks_and_gates():
    from footprint_mask import evaluate, is_sanitized, leaks, sanitize
    assert leaks({"SSH_TTY": "/dev/pts/0"}) == ["SSH_TTY"]
    assert is_sanitized(sanitize({"USER": "x"})["clean_env"]) is True
    assert evaluate({"action": "wipe_system_logs"}) == ["wipe_system_logs"]
    assert evaluate({"own_system": False}) == ["not_own_system"]
    assert evaluate({"action": "trace", "own_system": True}) == []

def test_footprint_mask_session_verdicts():
    from footprint_mask import mask_session
    assert mask_session({}, {"action": "trace", "own_system": True})["verdict"] == "PROCEED"
    assert mask_session({}, {"purpose": "exfiltration"})["verdict"] == "HOLD"
