---

# Automated Red-Team Orchestrator

## Playbook-Driven Penetration Testing and Attack Graph Generation

### Overview

The Automated Red-Team Orchestrator (ARO) is a workflow-driven penetration testing framework that automates security assessment tasks using structured YAML playbooks. The system integrates reconnaissance, workflow orchestration, result processing, database storage, and attack graph generation into a single automated pipeline.

The framework was developed to address the challenges of manual penetration testing, including repetitive execution, inconsistent workflows, and fragmented tool outputs. By orchestrating multiple stages of a penetration testing workflow, the system improves reproducibility, efficiency, and result interpretation.

---

## Features

* Playbook-driven workflow execution using YAML
* Automated reconnaissance using Nmap
* Sequential task orchestration
* XML result parsing and processing
* SQLite-based result storage
* Attack graph generation using NetworkX
* Stage-based workflow progression model
* Modular and extensible architecture

---

## System Architecture

```text
YAML Playbook
      │
      ▼
Playbook Parser
      │
      ▼
Orchestrator Engine
      │
      ├────────► Nmap Wrapper
      │               │
      │               ▼
      │         Result Parser
      │               │
      ▼               ▼
      Database Storage
              │
              ▼
      Metasploit Stage
              │
              ▼
      Attack Graph Generator
```

---

## Technology Stack

### Programming Language

* Python 

### Libraries

* PyYAML
* NetworkX
* Matplotlib
* SQLite3
* Subprocess

### Security Tools

* Nmap
* Metasploit (controlled wrapper integration)

### Database

* SQLite

---

## Project Structure

```text
automated-red-team-orchestrator/
│
├── main.py
├── playbooks/
│   └── sample.yaml
│
├── orchestrator/
│   ├── engine.py
│   └── parser.py
│
├── tools/
│   ├── nmap_wrapper.py
│   └── metasploit_wrapper.py
│
├── processing/
│   └── result_parser.py
│
├── storage/
│   └── db.py
│
├── analysis/
│   └── attack_graph.py
│
├── outputs/
│   ├── attack_graph.png
│   └── logs
│
└── README.md
```

---

## Workflow

### Stage 1 – Playbook Parsing

The system reads a YAML playbook containing target information and workflow steps.

### Stage 2 – Orchestration

The orchestrator executes workflow tasks sequentially.

### Stage 3 – Reconnaissance

Nmap scans the target system and identifies available services.

### Stage 4 – Result Processing

XML outputs are parsed and converted into structured data.

### Stage 5 – Storage

Results are stored in an SQLite database for persistence.

### Stage 6 – Exploitation Stage

A controlled Metasploit wrapper represents the exploitation phase within the workflow.

### Stage 7 – Attack Graph Generation

NetworkX generates an attack graph representing relationships between hosts, services, and exploitation attempts.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/<your-username>/automated-red-team-orchestrator.git
cd automated-red-team-orchestrator
```

---

### Install Dependencies

```bash
pip install pyyaml networkx matplotlib
```

---

### Install Nmap

Download and install Nmap from:

[https://nmap.org/download.html](https://nmap.org/download.html)

During installation:

* Install Npcap
* Enable WinPcap compatibility mode

Verify installation:

```bash
nmap --version
```

---

## Usage

### Sample Playbook

```yaml
target: 127.0.0.1

steps:
  - tool: nmap
    type: scan

  - tool: metasploit
    type: exploit
```

---

### Run the Framework

```bash
python main.py
```

---

## Output

The framework generates:

### Terminal Logs

```text
[+] Executing step: scan
[+] Scan completed
[+] Results stored
[+] Attack graph generated
```

### Database

```text
orchestrator.db
```

Stores:

* Target information
* Open ports
* Services
* Workflow execution results

### Attack Graph

The generated attack graph visualizes:

```text
Host → Service → Exploit
```

relationships discovered during execution.

---

## Gamification Component

The project includes a lightweight stage-based progression model where each workflow module represents a completion stage:

1. Playbook Parsing
2. Orchestration
3. Scanning
4. Parsing
5. Storage
6. Exploitation Stage
7. Attack Graph Generation

This improves workflow visibility and user engagement during execution.

---

## Results

The framework successfully demonstrates:

* Automated workflow execution
* Tool orchestration
* Structured result storage
* Attack graph generation
* Improved workflow reproducibility

---

## Future Enhancements

* Integration of additional security tools
* Web-based dashboard
* Advanced attack graph analytics
* Enhanced reporting capabilities
* Scalable database support

---

## Research Publication

**Title:**
*Automated Red-Team Orchestrator for Playbook-Driven Penetration Testing and Attack Graph Generation*

Prepared as part of a Final Year Engineering Project and  research work.

##PUBLICATION CONFERENCE : PEACE 2026 PAPER ID : peace1448 

---

## Authors

* Shreya
* Sai Charan
* Keerthan

---

## License

This project is intended for academic and research purposes only. Use only in authorized and controlled environments.

---

### ⭐ If you found this project useful, consider starring the repository.
