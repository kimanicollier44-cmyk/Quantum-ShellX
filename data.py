#!/usr/bin/env python3
"""Quantum-ShellX data — the 4 shells, 24 nodes, 8 flows. Pure stdlib.

The Quantum Shell is the outer framework. Inside it, in order:
  1 Device Shell  📱 computers, phones, IoT, sensors
  2 Router Shell  🛜 routers, switches, access, traffic control
  3 Internet / Cloud Shell ☁️ transit, DNS, CDN, cloud services
  4 Server Shell  🖥️ data, apps, AI, storage, processing
All seed data is synthetic. No real network is touched.
"""
from __future__ import annotations

PROJECT = "Quantum-ShellX"
LIVE_CALLS = 0

SHELLS = [
    {"id": "device", "order": 1, "emoji": "📱", "name": "Device Shell",
     "role": "Computers, phones, IoT, sensors, wearables — where requests start and answers land",
     "controls": ["endpoint identity", "local encryption", "sensor input", "user interface"]},
    {"id": "router", "order": 2, "emoji": "🛜", "name": "Router Shell",
     "role": "Routing, switching, access points, gateways — networking and traffic control",
     "controls": ["routing tables", "switching", "access control", "QoS / traffic shaping"]},
    {"id": "cloud", "order": 3, "emoji": "☁️", "name": "Internet / Cloud Shell",
     "role": "Internet transit, DNS, CDN, VPN tunnels, cloud services — global connectivity",
     "controls": ["transit", "DNS resolution", "CDN caching", "cloud services"]},
    {"id": "server", "order": 4, "emoji": "🖥️", "name": "Server Shell",
     "role": "Data, apps, AI models, storage, databases — where processing happens",
     "controls": ["compute / processing", "applications", "AI inference", "storage + databases"]},
]
SHELL_ORDER = [s["id"] for s in SHELLS]

# node: id, shell, kind, name, latency_ms, encrypted, status
NODES = [
    {"id": "D-001", "shell": "device", "kind": "computer", "name": "Workstation-1", "latency_ms": 1, "encrypted": True, "status": "online"},
    {"id": "D-002", "shell": "device", "kind": "phone", "name": "Phone-1", "latency_ms": 2, "encrypted": True, "status": "online"},
    {"id": "D-003", "shell": "device", "kind": "iot", "name": "IoT-Camera-1", "latency_ms": 3, "encrypted": True, "status": "online"},
    {"id": "D-004", "shell": "device", "kind": "sensor", "name": "Sensor-Temp-1", "latency_ms": 2, "encrypted": True, "status": "online"},
    {"id": "D-005", "shell": "device", "kind": "wearable", "name": "Watch-1", "latency_ms": 4, "encrypted": True, "status": "online"},
    {"id": "D-006", "shell": "device", "kind": "edge", "name": "Edge-Node-1", "latency_ms": 5, "encrypted": False, "status": "online"},
    {"id": "R-001", "shell": "router", "kind": "gateway", "name": "Home-Gateway", "latency_ms": 1, "encrypted": True, "status": "online"},
    {"id": "R-002", "shell": "router", "kind": "router", "name": "Core-Router-1", "latency_ms": 2, "encrypted": True, "status": "online"},
    {"id": "R-003", "shell": "router", "kind": "switch", "name": "Switch-1", "latency_ms": 1, "encrypted": True, "status": "online"},
    {"id": "R-004", "shell": "router", "kind": "access-point", "name": "AP-1", "latency_ms": 3, "encrypted": True, "status": "online"},
    {"id": "R-005", "shell": "router", "kind": "firewall", "name": "Firewall-1", "latency_ms": 2, "encrypted": True, "status": "online"},
    {"id": "R-006", "shell": "router", "kind": "router", "name": "Backup-Router", "latency_ms": 6, "encrypted": True, "status": "offline"},
    {"id": "C-001", "shell": "cloud", "kind": "dns", "name": "DNS-Resolver", "latency_ms": 8, "encrypted": True, "status": "online"},
    {"id": "C-002", "shell": "cloud", "kind": "transit", "name": "ISP-Transit", "latency_ms": 12, "encrypted": True, "status": "online"},
    {"id": "C-003", "shell": "cloud", "kind": "cdn", "name": "CDN-Edge", "latency_ms": 6, "encrypted": True, "status": "online"},
    {"id": "C-004", "shell": "cloud", "kind": "vpn", "name": "VPN-Tunnel", "latency_ms": 15, "encrypted": True, "status": "online"},
    {"id": "C-005", "shell": "cloud", "kind": "cloud-region", "name": "Cloud-US-West", "latency_ms": 20, "encrypted": True, "status": "online"},
    {"id": "C-006", "shell": "cloud", "kind": "cloud-region", "name": "Cloud-EU-Central", "latency_ms": 85, "encrypted": True, "status": "online"},
    {"id": "S-001", "shell": "server", "kind": "app-server", "name": "App-Server-1", "latency_ms": 3, "encrypted": True, "status": "online"},
    {"id": "S-002", "shell": "server", "kind": "database", "name": "DB-Primary", "latency_ms": 4, "encrypted": True, "status": "online"},
    {"id": "S-003", "shell": "server", "kind": "ai", "name": "AI-Inference-1", "latency_ms": 9, "encrypted": True, "status": "online"},
    {"id": "S-004", "shell": "server", "kind": "storage", "name": "Storage-1", "latency_ms": 5, "encrypted": True, "status": "online"},
    {"id": "S-005", "shell": "server", "kind": "database", "name": "DB-Replica", "latency_ms": 7, "encrypted": True, "status": "online"},
    {"id": "S-006", "shell": "server", "kind": "app-server", "name": "App-Server-2", "latency_ms": 4, "encrypted": True, "status": "online"},
]

# flow: id, name, path (one node per shell, in shell order), budget_ms, purpose
FLOWS = [
    {"id": "F-001", "name": "Web request", "path": ["D-001", "R-001", "C-002", "S-001"], "budget_ms": 50, "purpose": "Computer loads an app from a server over the internet"},
    {"id": "F-002", "name": "Phone AI query", "path": ["D-002", "R-004", "C-005", "S-003"], "budget_ms": 60, "purpose": "Phone asks an AI model in the cloud"},
    {"id": "F-003", "name": "IoT telemetry", "path": ["D-003", "R-003", "C-001", "S-002"], "budget_ms": 40, "purpose": "Camera / IoT device writes telemetry to a database"},
    {"id": "F-004", "name": "Sensor upload", "path": ["D-004", "R-002", "C-003", "S-004"], "budget_ms": 40, "purpose": "Sensor readings cached at CDN, stored on a server"},
    {"id": "F-005", "name": "Secure VPN session", "path": ["D-001", "R-005", "C-004", "S-005"], "budget_ms": 60, "purpose": "Encrypted tunnel to a database replica"},
    {"id": "F-006", "name": "Cross-region AI", "path": ["D-002", "R-001", "C-006", "S-003"], "budget_ms": 60, "purpose": "Phone reaches EU cloud region — over budget by design"},
    {"id": "F-007", "name": "Backup-router path", "path": ["D-005", "R-006", "C-002", "S-001"], "budget_ms": 50, "purpose": "Wearable via the offline backup router — HOLD by design"},
    {"id": "F-008", "name": "Unencrypted edge path", "path": ["D-006", "R-001", "C-002", "S-001"], "budget_ms": 50, "purpose": "Edge node without encryption — CONDITIONAL by design"},
]

ENTANGLEMENT_LINKS = [
    {"pair": "device-router", "shells": ["device", "router"], "fidelity": 0.99},
    {"pair": "router-cloud", "shells": ["router", "cloud"], "fidelity": 0.97},
    {"pair": "cloud-server", "shells": ["cloud", "server"], "fidelity": 0.98},
    {"pair": "device-server", "shells": ["device", "server"], "fidelity": 0.91},
]

HOLD_GATES = [
    "live_network_change", "live_router_config", "live_firewall_change",
    "real_traffic_interception", "live_qkd", "live_quantum_hardware",
    "quantum_advantage_claim", "production_deploy", "credential_use",
    "unencrypted_promotion",
]

def get_node(nid):
    for n in NODES:
        if n["id"] == nid:
            return n
    raise KeyError(nid)

def get_flow(fid):
    for f in FLOWS:
        if f["id"] == fid:
            return f
    raise KeyError(fid)

def get_shell(sid):
    for s in SHELLS:
        if s["id"] == sid:
            return s
    raise KeyError(sid)

def nodes_in_shell(sid):
    return [n for n in NODES if n["shell"] == sid]
