# Q187-DocSmith 📚

![cover](assets/cover.png)

![Python](https://img.shields.io/badge/python-3.12-blue) ![Offline](https://img.shields.io/badge/offline-deterministic-purple) ![Fleet](https://img.shields.io/badge/Q187-fleet%20ops-blue) ![License](https://img.shields.io/badge/license-MIT-green)
![Role](https://img.shields.io/badge/role-docs-orange)

## What is this about? 📖

Q187-DocSmith audits READMEs against Darion's full spec: cover reference, updated tech-stack badges, the eight question sections (About / What it does / How it works / Requirements / Who for / Who against / Where to install / How to install), a mermaid flowchart per script, the full structure tree, and emojis throughout — and scores each README against all of it.

## What this does? ⚙️

- `audit <dir>` scores one repo's README item by item with a total
- `report` scores the whole local fleet (Quantum187, x2–x51, Repo-DivisionX)

## How does this works? 🪜

1. **Read the target README**
2. **Check the cover reference and badge wall**
3. **Check all eight question sections by their exact headings**
4. **Count mermaid blocks and compare to the repo's script count**
5. **Check the structure tree and emoji presence, then total the score**

## Requirements? 🧰

- Python 3.12 (pure standard library)
- No network access needed — fully offline and deterministic 🔒
- The Q187 family workspace on disk (engine dirs under `~/workspace/`)

## Who is this for? 🎯

- Darion Kellar — owner and operator of the Q187 fleet 👑
- Anyone maintaining, scaling, testing, or deploying the 51 Q187 engines + Repo-DivisionX
- Reviewers who want receipt-backed, reproducible fleet state

## Who is this against? 🚫

- Ad-hoc spreadsheets and hand-kept fleet lists that drift from the engines
- Tools that invent values — every number here traces to a report, a receipt, or a live local run
- Anything that needs a cloud account, a token, or a network call to answer a fleet question

## Where to install this? 📍

- In the Q187 workspace, next to the engines it serves: `~/workspace/q187-docsmith/`
- Any machine with Python 3.12 — laptop, VM, or container 🐳

## How to install this? 🛠️

```bash
cd ~/workspace/q187-docsmith
python main.py checks        # self-verification, prints CHECKS n/n
python main.py audit ~/workspace/q187x51   # first working mode
docker build -t credkellar/q187-docsmith .   # optional container
docker run --rm credkellar/q187-docsmith
```

## Modes 🕹️

| Command | What it does |
|---|---|
| `python main.py checks` | own-README full-spec self-audit |
| `python main.py audit ~/workspace/q187x51` | score one repo |
| `python main.py report` | score the whole fleet |

## Flowcharts per script 🗺️

### `main.py`

```mermaid
flowchart TD
    A["▶️ Start: python main.py"] --> B["Parse mode + args"]
    B --> C["Load seeded fleet data"]
    C --> D["Run the requested mode"]
    D --> E["Print deterministic output"]
    E --> F["✅ Exit 0"]
```

### `make_cover.py`

```mermaid
flowchart TD
    A["▶️ Start"] --> B["Open 2736×912 canvas"]
    B --> C["Draw panels + grid"]
    C --> D["Render title: Q187-DocSmith"]
    D --> E["💾 Save assets/cover.png"]
```

### `conftest.py`

```mermaid
flowchart TD
    A["🧪 pytest starts"] --> B["conftest puts repo root on sys.path"]
    B --> C["tests import main"]
    C --> D["✅ Fixtures ready"]
```

### `tests/test_main.py`

```mermaid
flowchart TD
    A["🧪 Collect tests"] --> B["Run checks-mode test"]
    B --> C["Run per-mode tests"]
    C --> D["Assert counts + receipts"]
    D --> E["✅ All passed"]
```

### `Dockerfile`

```mermaid
flowchart TD
    A["🐳 docker build"] --> B["FROM python:3.12-slim"]
    B --> C["COPY the proven file set"]
    C --> D["CMD python main.py checks"]
    D --> E["✅ Container self-verifies"]
```

## Full project structure 🌳

```text
q187-docsmith/
├── ABOUT.txt            # 📄 exactly-350-char description
├── Dockerfile           # 🐳 container, COPY set proven by checks
├── README.md            # 📖 this file
├── assets/
│   └── cover.png        # 🖼️ 2736×912 cover
├── conftest.py          # 🧪 pytest path setup
├── main.py              # 🐍 the tool (stdlib only)
├── make_cover.py        # 🎨 cover factory (Pillow)
├── requirements.txt     # 📦 dependency note
└── tests/
    └── test_main.py     # 🧪 pytest suite
```

## Verified ✅

- `python main.py checks` — see the live CHECKS line when run; the build report records it
- pytest suite in `tests/` — run with the family venv
- Dockerfile COPY set proven: checks pass in a temp dir holding exactly those files

*Part of Darion Kellar's Q187 fleet-ops deck — 10 tools for 52 engines. 🛰️*
