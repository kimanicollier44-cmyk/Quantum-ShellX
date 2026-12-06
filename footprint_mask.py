#!/usr/bin/env python3
"""SysAdmin Footprint Mask 🥷 — merged into Quantum-ShellX.

Adapted from Darion's sysadmin-footprint-mask (footprintmask sanitizer
+ brains): purge identifying / tracking environment variables, install
a sanitized baseline, keep session history volatile-only, and HOLD
anything that crosses into someone else's system or an audit trail.

In Quantum-ShellX the mask cleans a shell session / trace record
BEFORE it is sealed or shared: env is sanitized, leak checks run, and
the 8 footprint HOLD gates evaluate the request. Own-system,
educational use only. Pure functions — the input is never mutated.
"""
from __future__ import annotations

# Variables purged, in the sysadmin-footprint-mask supplied order.
PURGE_VARS = (
    "HISTFILE", "SSH_CLIENT", "SSH_CONNECTION", "SSH_TTY",
    "SUDO_USER", "SUDO_UID", "SUDO_GID", "USER", "LOGNAME",
)

WORKSPACE = "/tmp/secure-workspace"

BASELINE = {
    "USER": "root",
    "LOGNAME": "root",
    "HOME": WORKSPACE,
    "PATH": "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
    "PS1": r"\[\033[01;31m\][secure-sysadmin] \w \$ ",
}

LEAK_VARS = PURGE_VARS + ("HISTFILE",)

HOLD_TRIGGERS = [
    "wipe_system_logs", "disable_system_audit", "not_own_system",
    "remote_tamper", "hide_malware", "exfiltration",
    "host_root_mount", "history_to_disk",
]


def sanitize(env: dict) -> dict:
    """Return {clean_env, purged, workspace} for an environment mapping."""
    purged = [name for name in PURGE_VARS if name in env]
    clean = {k: v for k, v in env.items() if k not in PURGE_VARS}
    clean.update(BASELINE)
    return {"clean_env": clean, "purged": purged, "workspace": WORKSPACE,
            "workspace_mode": "0700"}


def leaks(env: dict) -> list:
    """Names from LEAK_VARS still present with a non-baseline value."""
    found = []
    for name in PURGE_VARS:
        if name in env and env[name] != BASELINE.get(name):
            found.append(name)
    if "HISTFILE" in env:
        found.append("HISTFILE")
    return sorted(set(found))


def is_sanitized(env: dict) -> bool:
    return leaks(env) == []


def evaluate(request: dict) -> list:
    """Return HOLD gate names for a request; empty list = clear."""
    gates = []
    action = str(request.get("action", "")).lower()
    purpose = str(request.get("purpose", "")).lower()
    target = str(request.get("target_path", "")).lower()
    if action in ("wipe_system_logs", "wipe_logs") or target.startswith("/var/log"):
        gates.append("wipe_system_logs")
    if action in ("disable_system_audit", "stop_auditd"):
        gates.append("disable_system_audit")
    if request.get("own_system") is False:
        gates.append("not_own_system")
    if request.get("remote") and not request.get("remote_owner_consent"):
        gates.append("remote_tamper")
    if purpose in ("malware", "hide_malware", "intrusion"):
        gates.append("hide_malware")
    if purpose in ("exfiltration", "exfiltrate"):
        gates.append("exfiltration")
    if request.get("mount_host_root") or request.get("mount_docker_socket"):
        gates.append("host_root_mount")
    if request.get("history_to_disk"):
        gates.append("history_to_disk")
    return gates


def mask_session(env: dict, request: dict | None = None) -> dict:
    """Full mask pass for one shell session: sanitize + leaks + gates."""
    s = sanitize(env)
    gates = evaluate(request or {})
    return {"clean_env": s["clean_env"], "purged": s["purged"],
            "workspace": s["workspace"], "workspace_mode": s["workspace_mode"],
            "leaks_after": leaks(s["clean_env"]),
            "hold_gates": gates,
            "verdict": "HOLD" if gates else "PROCEED"}
