![cover](assets/cover.png)

# 🌌 Quantum-ShellX — The Nested Quantum Shell Network Framework 🛜

> 🌌 **One Quantum Shell on the outside — 4 shells inside it:** 📱 Device → 🛜 Router → ☁️ Internet/Cloud → 🖥️ Server — and back again 🔁

## 🧰 Updated Tech Stack Badges

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-24-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?logo=githubactions&logoColor=white)
![SHA256](https://img.shields.io/badge/SHA256-Ledger-111111)
![Stdlib](https://img.shields.io/badge/Stdlib_Only-Zero_Dependencies-2E7D32)
![Tests](https://img.shields.io/badge/Tests-32_Passing-44CC11?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Quantum](https://img.shields.io/badge/Quantum-4_Shells-8E75B2)
![Network](https://img.shields.io/badge/Network-Device_Router_Cloud_Server-0066CC)
![Gemini Pro](https://img.shields.io/badge/Gemini_Pro-Extended_Thinking-8E75B2)
![Muse](https://img.shields.io/badge/Muse-Advisor-FF6B35)
![HoneypotX](https://img.shields.io/badge/HoneypotX-Log_Only-purple)
![Sandbox-API](https://img.shields.io/badge/Sandbox--API-Chamber-orange)
![Footprint Mask](https://img.shields.io/badge/Footprint-Mask-111111)

☑️ *All 14 badge URLs verified live (HTTP 200) on 2026-12-05.*

---

## 📖 What is this about?

🌌 **Quantum-ShellX** is about one simple, powerful picture of how every digital request actually travels — a **shell inside a shell inside a shell** 🪆:

> 💡 *"Inside the quantum shell there are more shells. Each shell handles a different layer of the network."*

🌌 The **Quantum Shell** is the **outer framework** — the complete system for communication 💬 and computation 🧮. Inside it sit **4 shells**, and every request must pass through them **in strict order** 🚦:

| # | Shell | Emoji | What lives inside it |
|---|---|---|---|
| 1 | **Device Shell** | 📱 | 💻 Computers · 📱 Phones · 📷 IoT devices · 🌡️ Sensors · ⌚ Wearables · 🛰️ Edge nodes |
| 2 | **Router Shell** | 🛜 | 🧭 Routers · 🔀 Switches · 📶 Access points · 🚪 Gateways · 🧱 Firewalls — **networking & traffic control** 🚦 |
| 3 | **Internet / Cloud Shell** | ☁️ | 🌍 Internet transit · 🔎 DNS · ⚡ CDN · 🔐 VPN tunnels · ☁️ Cloud services — **global connectivity** 🌐 |
| 4 | **Server Shell** | 🖥️ | 🗄️ Data · 🧩 Apps · 🤖 AI models · 💾 Storage · ⚙️ Processing · 🛢️ Databases |

✨ Quantum-ShellX turns that picture into **working code**: 24 synthetic nodes 🧩 (6 per shell), 8 traced flows 🌊, latency budgets ⏱️, encryption checks 🔐, shell health ❤️‍🩹, a superposition routing model ⚛️, a tighten-only council 🧠, and a sha256-sealed ledger 🔗 — so you can **see** a request leave a phone 📱, cross a router 🛜, ride the cloud ☁️, get processed by a server 🖥️, and come home 🏠.

⚠️ **Honest scope:** everything is **synthetic, simulated or plan-only** 🧪. No real network is touched, no router is configured, no quantum hardware is claimed — live network / router / QKD / quantum actions sit behind **10 HOLD gates** 🛑. `live_calls = 0` 📵.

---

## ⚙️ What this does

| # | Capability | CLI mode | What it really does |
|---|---|---|---|
| 1 | 🌌 List the 4 shells | `shells` | Every shell with its role + controls |
| 2 | 📱 Device Shell inventory | `devices` | 6 device nodes: computer, phone, IoT, sensor, wearable, edge |
| 3 | 🛜 Router Shell inventory | `routers` | 6 router nodes: gateway, router, switch, AP, firewall, backup |
| 4 | ☁️ Cloud Shell inventory | `cloud` | 6 cloud nodes: DNS, transit, CDN, VPN, 2 regions |
| 5 | 🖥️ Server Shell inventory | `servers` | 6 server nodes: apps ×2, databases ×2, AI, storage |
| 6 | 🧩 All nodes | `nodes` | Full 24-node catalog |
| 7 | 🌊 All flows | `flows` | 8 seeded end-to-end flows |
| 8 | 🔍 Trace a flow | `trace --flow F-001` | Outbound + return hops, latency, blockers, verdict ✅ |
| 9 | 🧭 Best route | `route` | Lowest-latency online + encrypted node per shell |
| 10 | ⚛️ Superposition routing | `superposition --flow F-006` | Two candidate routes modelled in superposition, collapses to the faster — classical model, no quantum advantage claimed |
| 11 | ⏱️ Latency budgets | `latency` | Round-trip ms for every flow vs its budget |
| 12 | ❤️‍🩹 Shell health | `health` | Online / total nodes + health ratio per shell |
| 13 | 🔐 Security report | `security` | Encryption coverage across all 24 nodes |
| 14 | ⚛️ Quantum links | `quantum` | 4 entanglement-link models + fidelity, QKD = HOLD 🛑 |
| 15 | 🗺️ Topology | `topology` | The whole nested-shell map in one view |
| 16 | 🔁 Failover model | `failover --flow F-007` | Primary verdict + modelled failover route |
| 17 | 🕵️ Audit | `audit` | Path validity + verdict for all 8 flows |
| 18 | 🔗 Ledger | `ledger` | Verify the sha256 hash-chained seal ledger |
| 19 | 🧠 Council decide | `decide --flow F-001` | Gemini Pro DECIDER + Muse advisor verdict |
| 20 | 🔑 Gemini door | `gemini` | Live door status — key-gated, NOT verified-live |

| 21 | 🍯 HoneypotX | `honeypot` | 12 synthetic TEST-NET attempts against decoy shell endpoints (fake device, decoy router login, decoy bucket, decoy server shell) — classified {scanner 4, credential_harvest 3, shell_escape_probe 2, sqli_probe 2, malware_upload 1}, top threat 100, log-only, `listener_open=False`, `access_granted=False` |
| 22 | 📦 Sandbox-API chamber | `sandbox` | The verbatim chamber (sha256 `28b3365c…`) detonates shell payloads as DATA only — escape payload → **HOLD_IN_CHAMBER**, clean notes → ALLOW_STATIC_STUDY, `executed=False`, network attempts 0 |
| 23 | 🥷 SysAdmin footprint mask | `footprint` | From sysadmin-footprint-mask: purges 9 identifying env vars (HISTFILE, SSH_CLIENT, SSH_CONNECTION, SSH_TTY, SUDO_* ×3, USER, LOGNAME), sanitized baseline, volatile `/tmp/secure-workspace` 0700, leak checks + the 8 footprint HOLD gates |

➕ Plus: `submit --flow F-001` (seals **only** on PROCEED ✅) and `check` (19 self-checks 🧪).

**🎯 Seeded examples to try:** F-001 web request → **PROCEED ✅** (34ms round-trip) · F-007 wearable via the offline backup router 🛜💤 → **HOLD 🛑** · F-006 cross-region AI 🌍 (194ms vs 60ms budget) → **CONDITIONAL ⚠️** · F-008 unencrypted edge node 🔓 → **CONDITIONAL ⚠️**

---

## 🔄 How does this work? — Step by step

1. 📱 **A device asks** — a computer, phone, IoT device or sensor in the **Device Shell** creates a request.
2. 🛜 **The Router Shell routes it** — gateway, switch and firewall handle networking + traffic control 🚦 and pass it outward.
3. ☁️ **The Internet / Cloud Shell carries it** — DNS resolves 🔎, transit moves it 🌍, CDN caches ⚡, cloud services connect it globally 🌐.
4. 🖥️ **The Server Shell processes it** — apps run 🧩, AI infers 🤖, databases answer 🛢️, storage serves 💾.
5. 🔁 **The answer returns in reverse** — Server → Cloud → Router → Device, hop by hop, exactly mirrored 🪞.
6. ⏱️ **Every hop is measured** — latency is summed one-way and round-trip, then checked against the flow's budget.
7. 🔐 **Every hop is checked** — an offline node = **HOLD 🛑** blocker; an unencrypted node or an over-budget trip = **CONDITIONAL ⚠️**; clean = **PROCEED ✅**.
8. 🧠 **The council decides** — the Gemini Pro DECIDER (MAP → MODEL → STRESS → DECIDE) with the Muse advisor (exactly 4 advice items, authority: none) can only **tighten**, never loosen.
9. 🔗 **Only PROCEED seals** — `submit` writes the trace into the sha256 hash-chained `ledger.jsonl`; HOLD / CONDITIONAL seal **nothing** 🚫.
10. 🔍 **Verify any time** — `ledger` re-walks the whole chain; `check` runs all 16 self-checks.

### 🌌 Master flow diagram

```mermaid
flowchart LR
    QS["🌌 QUANTUM SHELL<br/>outer framework"]
    subgraph QS_IN[" "]
        D["📱 1 · DEVICE SHELL<br/>computers · phones · IoT · sensors"]
        R["🛜 2 · ROUTER SHELL<br/>routing · switching · access · traffic control"]
        C["☁️ 3 · INTERNET / CLOUD SHELL<br/>transit · DNS · CDN · cloud services"]
        S["🖥️ 4 · SERVER SHELL<br/>data · apps · AI · storage · processing"]
    end
    D -->|"request ➡️"| R -->|"request ➡️"| C -->|"request ➡️"| S
    S -->|"answer ⬅️"| C -->|"answer ⬅️"| R -->|"answer ⬅️"| D
    QS --- QS_IN
```

---

## 🧪 Requirements

- 🐍 Python **3.12+** — pure stdlib, **zero dependencies** 📦🚫
- 🧪 `pytest` for the test suite (`pip install pytest`)
- 🐳 Docker (optional, for the container image)
- 🔑 **No API keys required.** The optional Gemini door reads `GEMINI_API_KEY` from the environment at call time only — no key = door OFF 📵
- 🌐 No network calls in the core. `live_calls = 0`

## 👥 Who is this for?

- 🎓 **Learners** who want the whole internet explained as one clear nested picture 🪆
- 🛜 **Network engineers + builders** who want a tracer / drill ground for shell-by-shell thinking
- 🤖 **AI + infra builders** modelling device → cloud → server flows before deploying anything real
- 🧑‍🏫 **Teachers** who need a runnable demo of how requests travel and return 🔁

## 🚫 Who is this against?

- 🎭 Anyone claiming this **is** a live quantum network — it is a classical model, honestly labelled ⚛️🚫
- 🕵️ Anyone wanting to intercept real traffic, reconfigure real routers or firewalls — those are **HOLD gates** 🛑
- 📢 Anyone claiming quantum advantage — fidelity and superposition here are **models**, never measurements

## 🌍 Where to install this?

- 💻 Anywhere Python 3.12 runs: laptop, phone (Termux), server, or a Docker container 🐳
- 📦 GitHub: `kimanicollier44-cmyk/Quantum-ShellX`
- 🐳 Docker Hub image (after workflow paste + secrets): `credkellar/quantum-shellx:latest`

## 💾 How to install this

```bash
# 1️⃣ Clone 📥
git clone https://github.com/kimanicollier44-cmyk/Quantum-ShellX.git
cd Quantum-ShellX

# 2️⃣ Self-checks ✅ (expect CHECKS 19/19)
python3 main.py check

# 3️⃣ Tests 🧪 (expect 32 passed)
pip install pytest
python3 -m pytest tests/ -q

# 4️⃣ Trace a flow 🔍
python3 main.py trace --flow F-001
python3 main.py topology
python3 main.py shells

# 5️⃣ Or run it in Docker 🐳
docker build -t quantum-shellx .
docker run --rm quantum-shellx
```

⚙️ **CI / Docker Publish:** paste `ci.yml` + `docker-publish.yml` into `.github/workflows/` and add the repo secrets `DOCKERHUB_USERNAME` + `DOCKERHUB_TOKEN` — the publish workflow tags **`credkellar/quantum-shellx:latest`** 🏷️ (check that tags line before committing ✔️).

---

## 📜 Mermaid flow chart diagrams — per script (all scripts)

### 1️⃣ `main.py` — 🎛️ CLI entry + self-checks

```mermaid
flowchart TD
    A["▶️ python3 main.py MODE"] --> B{"mode = check?"}
    B -->|"yes"| C["🧪 run_checks()<br/>16 checks"]
    C --> D["CHECKS 16/16 ✅"]
    B -->|"no"| E["⚙️ features.DISPATCH mode"]
    E --> F["📤 print result"]
```

### 2️⃣ `data.py` — 🗄️ The catalog: 4 shells · 24 nodes · 8 flows

```mermaid
flowchart LR
    D["📱 Device Shell<br/>6 nodes D-001…D-006"]
    R["🛜 Router Shell<br/>6 nodes R-001…R-006"]
    C["☁️ Cloud Shell<br/>6 nodes C-001…C-006"]
    S["🖥️ Server Shell<br/>6 nodes S-001…S-006"]
    D --- R --- C --- S
    F["🌊 8 FLOWS<br/>one node per shell, in order"] --> D
```

### 3️⃣ `engine.py` — 🔍 Trace · route · health · security · ledger

```mermaid
flowchart TD
    A["🌊 flow"] --> B["🔍 trace_flow"]
    B --> C{"node offline?"}
    C -->|"yes"| H["🛑 HOLD"]
    C -->|"no"| D{"unencrypted or<br/>over budget?"}
    D -->|"yes"| W["⚠️ CONDITIONAL"]
    D -->|"no"| P["✅ PROCEED"]
    P --> L["🔗 seal into sha256 ledger"]
```

### 4️⃣ `features.py` — ⚙️ 20 CLI modes

```mermaid
flowchart LR
    M["🎛️ mode"] --> S["🌌 shells / devices / routers<br/>cloud / servers / nodes / flows"]
    M --> T["🔍 trace / route / superposition<br/>latency / failover / audit"]
    M --> H["❤️‍🩹 health / security / quantum<br/>topology / ledger"]
    M --> C["🧠 decide / gemini"]
```

### 5️⃣ `council.py` — 🧠 Gemini Pro DECIDER + Muse advisor

```mermaid
flowchart LR
    A["🗺️ MAP"] --> B["🧮 MODEL"] --> C2["🧪 STRESS"] --> D["⚖️ DECIDE"]
    MU["🎭 Muse advisor<br/>exactly 4 advice items<br/>authority: none"] -.->|"tighten only"| D
    D --> V{"verdict"}
    V --> P["✅ PROCEED"]
    V --> W["⚠️ CONDITIONAL"]
    V --> H["🛑 HOLD"]
```

### 6️⃣ `gemini_door.py` — 🔑 Live Gemini door (key-gated)

```mermaid
flowchart TD
    A["🔑 ask()"] --> B{"GEMINI_API_KEY<br/>in env at call time?"}
    B -->|"no"| O["📵 door OFF<br/>live_calls = 0"]
    B -->|"yes"| L["🌐 generateContent<br/>gemini-2.5-flash"]
    L --> T["⚖️ tighten-only<br/>NOT verified-live"]
```

### 7️⃣ `make_cover.py` — 🎨 Deterministic cover generator

```mermaid
flowchart LR
    A["🎲 sha256-seeded dots"] --> B["🖌️ PIL draw<br/>2736 × 912"]
    B --> C["🪆 concentric shell rings<br/>Device → Router → Cloud → Server"]
    C --> D["🖼️ assets/cover.png"]
```

### 8️⃣ `honeypotx.py` — 🍯 HoneypotX decoy layer (log-only)

```mermaid
flowchart LR
    A["📜 12 synthetic TEST-NET attempts"] --> B["🍯 decoy shell endpoints<br/>device · router · cloud · server"]
    B --> C["🏷️ classify: scanner · credential harvest<br/>shell escape · sqli · malware upload"]
    C --> D["📊 threat scores + bursts<br/>listener_open = false · access_granted = false"]
```

### 9️⃣ `sandbox_api.py` — 📦 Sandbox-API chamber (verbatim)

```mermaid
flowchart TD
    A["📥 shell payload (bytes)"] --> B["📦 Chamber<br/>verbatim, sha256 28b3365c…"]
    B --> C["🔍 static analysis only<br/>executed = false · network = 0"]
    C --> D{"markers found?"}
    D -->|"yes"| H["🛑 HOLD_IN_CHAMBER"]
    D -->|"no"| P["✅ ALLOW_STATIC_STUDY"]
```

### 🔟 `footprint_mask.py` — 🥷 SysAdmin footprint mask

```mermaid
flowchart LR
    A["🌐 session env"] --> B["🧹 purge 9 vars<br/>HISTFILE · SSH_* · SUDO_* · USER · LOGNAME"]
    B --> C["✨ sanitized baseline<br/>/tmp/secure-workspace 0700"]
    C --> D["🔍 leak check"]
    D --> E{"8 footprint gates?"}
    E -->|"hit"| H["🛑 HOLD"]
    E -->|"clear"| P["✅ PROCEED"]
```

### 1️⃣1️⃣ `tests/test_quantum_shellx.py` — 🧪 32 tests

```mermaid
flowchart LR
    T["🧪 32 tests"] --> A["🌌 shells + nodes + flows"]
    T --> B["🔍 traces + routing + health"]
    T --> C["🔐 security + quantum links"]
    T --> D["🧠 council + door + ledger"]
    T --> E["🍯 honeypot + 📦 chamber + 🥷 footprint mask"]
    A --> P["✅ 32 passed"]
    B --> P
    C --> P
    D --> P
    E --> P
```

---

## 🌳 Full project structure tree diagram

```text
Quantum-ShellX/ 🌌
├── 📖 README.md                  # this file — full spec, badges, diagrams
├── 📝 ABOUT.txt                  # exactly 350 characters — GitHub About text
├── 🐳 Dockerfile                 # python:3.12-slim, copies all 9 modules, runs main.py check
├── 🎛️ main.py                    # CLI entry + 19 self-checks
├── 🗄️ data.py                    # 4 shells · 24 nodes · 8 flows · 4 entanglement links · 10 HOLD gates
├── 🔍 engine.py                  # trace · best route · superposition · health · security · sha256 ledger
├── ⚙️ features.py                # 23 CLI modes + submit
├── 🍯 honeypotx.py               # HoneypotX — 12 decoy attempts, log-only, no listener
├── 📦 sandbox_api.py             # Sandbox-API chamber — VERBATIM (sha256 28b3365c…)
├── 🥷 footprint_mask.py          # sysadmin-footprint-mask — purge 9 vars + 8 HOLD gates
├── 🧠 council.py                 # Gemini Pro DECIDER + Muse advisor (exactly 4, tighten-only)
├── 🔑 gemini_door.py             # live Gemini door — key-gated, NOT verified-live
├── 🎨 make_cover.py              # deterministic 2736×912 cover generator
├── 🖼️ assets/
│   └── 🖼️ cover.png              # cover image (binary — uploaded by the owner)
└── 🧪 tests/
    └── 🧪 test_quantum_shellx.py # 32 tests, all passing ✅
```

---

## 🔒 HOLD gates 🛑

🥷 **Footprint-mask gates (8):** `wipe_system_logs` · `disable_system_audit` · `not_own_system` · `remote_tamper` · `hide_malware` · `exfiltration` · `host_root_mount` · `history_to_disk`

🌌 **Shell gates (10):**

`live_network_change` · `live_router_config` · `live_firewall_change` · `real_traffic_interception` · `live_qkd` · `live_quantum_hardware` · `quantum_advantage_claim` · `production_deploy` · `credential_use` · `unencrypted_promotion`

## 📜 License

MIT © Darion Kellar 👨‍💻
