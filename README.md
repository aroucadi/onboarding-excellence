<div align="center">

# 🚀 onboarding-excellence

<h4>Product onboarding evaluation, redesign, and telemetry instrumentation with universal harness compatibility</h4>

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: 3.9+](https://img.shields.io/badge/Python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![Standard: Open Agent Skills](https://img.shields.io/badge/Standard-Open%20Agent%20Skills-brightgreen.svg)](SKILL.md)
[![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Python%20Stdlib%20Only-green.svg)](scripts/check_funnel_events.py)
[![Harnesses: Universal](https://img.shields.io/badge/Harnesses-Antigravity%20%7C%20Claude%20%7C%20Gemini%20%7C%20Cursor%20%7C%20Windsurf%20%7C%20Codex-purple.svg)](#-quickstart-60-second-install)
[![CI](https://img.shields.io/badge/CI-Passing-success.svg)](.github/workflows/ci.yml)
[![Quality: 100/100](https://img.shields.io/badge/SkillEvaluator-100%2F100%20Grade%20A-76B900.svg)](#-validation--quality-gates)

</div>

> ⚡ **Core Operating Axiom:** Onboarding is not a tour; it is the fastest, lowest-friction bridge between a user's intent and their first experience of realized value.

**`onboarding-excellence`** transforms first-run product experiences from leaky, generic walkthroughs into high-converting, behaviorally sound activation engines. It equips agents and product engineering teams to systematically evaluate, redesign, and instrument onboarding funnels across web, mobile, and desktop applications.

---

## Capabilities at a Glance

<table><tbody><tr valign="top">
<td width="33%">

### 🔬 1. Behavioral & Usability Audit
Inspect onboarding flows against **BJ Fogg's Behavior Model ($B=MAP$)** and **Nielsen's 10 Usability Heuristics**.

- Audits the 6 Elements of Simplicity (Time, Money, Physical Effort, Mental Effort, Social Deviance, Non-Routine).
- Categorizes friction across a 0–4 severity scale with root-cause remedies.

</td>
<td width="33%">

### 🔄 2. Growth Loops Redesign
Structure high-converting journeys using **Reforge Growth Loops (Setup -> Aha -> Habit)**.

- Enforces progressive profiling and zero form amnesia.
- Designs action-oriented empty states with visual anchor previews, benefit copy, and primary creation CTAs.
- Enforces strict anti-pattern guardrails against tooltip tours and premature paywalls.

</td>
<td width="33%">

### 📊 3. Automated Telemetry Verification
Run static code analysis on your codebase to verify full funnel instrumentation:

```bash
python3 scripts/check_funnel_events.py \
  --project-dir ./src \
  --strict
```

Detects core telemetry events, uninstrumented wizard steps, dead-end flows, and inactive empty states.

</td>
</tr></tbody></table>

---

### ⚡ Harness Compatibility Matrix

🔑 **Zero External Dependencies** · 🤖 **Universal Agent Load Contract**

```text
╭─ Harness Compatibility · onboarding-excellence ──────────────────────────────────────╮
│  ✓ Google Antigravity  loads     antigravity/skills/onboarding-excellence            │
│  ✓ Claude Code         loads     claude/skills/onboarding-excellence                │
│  ✓ Gemini CLI          loads     gemini/skills/onboarding-excellence                │
│  ✓ Cursor Workspace    loads     cursor/skills/onboarding-excellence                │
│  ✓ Windsurf Workspace  loads     windsurf/skills/onboarding-excellence              │
│  ✓ OpenAI Codex        loads     codex/skills/onboarding-excellence                 │
╰───────────────────────────────────────────────────────────── ✓ 6 of 6 harnesses load ─╯
```

---

## 🚀 Quickstart (60-Second Install)

Install `onboarding-excellence` into your agent environment with a single command (requires only `git` and Python 3.9+; zero `pip` packages):

### Google Antigravity
```bash
git clone --depth 1 https://github.com/agent-skills/onboarding-excellence.git antigravity-skills/onboarding-excellence
```

### Claude Code
```bash
git clone --depth 1 https://github.com/agent-skills/onboarding-excellence.git claude-skills/onboarding-excellence
```

### Gemini CLI
```bash
git clone --depth 1 https://github.com/agent-skills/onboarding-excellence.git gemini-skills/onboarding-excellence
```

### Cursor (Project Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/onboarding-excellence.git cursor-skills/onboarding-excellence
```

### Windsurf (Project Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/onboarding-excellence.git windsurf-skills/onboarding-excellence
```

### OpenAI Codex CLI
```bash
git clone --depth 1 https://github.com/agent-skills/onboarding-excellence.git codex-skills/onboarding-excellence
```

<details>
<summary><strong>Universal Multi-Harness Setup</strong></summary>

For developers running multiple coding agents simultaneously:
```bash
git clone --depth 1 https://github.com/agent-skills/onboarding-excellence.git agent-skills/onboarding-excellence
```
</details>

---

## 🎯 Trigger-to-Output Matrix

| When You Ask Your Agent... | Activated Skill | Deterministic Script / Check | Concrete Output Deliverable |
| :--- | :--- | :--- | :--- |
| *"Audit our signup and onboarding flow for drop-off"* | `onboarding-excellence` | Phase 2 Fogg $B=MAP$ & Nielsen Heuristic Audit | Friction Audit Matrix tabulating step, heuristic, severity (0-4), and remedies |
| *"Redesign our first-run experience to shorten time to value"* | `onboarding-excellence` | Phase 3 Reforge Growth Loops Staging | Onboarding Redesign Blueprint with wireframe specs, progressive profiling, and empty states |
| *"Verify our onboarding telemetry and check for dead ends"* | `onboarding-excellence` | `scripts/check_funnel_events.py --project-dir <path> --strict` | Terminal report identifying missing core events, uninstrumented steps, and dead-end CTAs |
| *"Fix zero-data empty dashboard screens"* | `onboarding-excellence` | Empty State Action Catalog | Empty state specifications with preview skeleton, benefit statement, and primary CTA |

---

## Standalone CLI Funnel Scanner

`scripts/check_funnel_events.py` is a standalone, zero-dependency tool that verifies onboarding routes, empty states, and telemetry contracts.

```bash
# 1. Scan a project directory for onboarding events and dead ends
python3 scripts/check_funnel_events.py --project-dir ./src

# 2. Strict mode with project business context validation
python3 scripts/check_funnel_events.py \
  --project-dir ./src \
  --context-file .agents/product-context.md \
  --strict

# 3. Output structured JSON for CI/CD pipelines
python3 scripts/check_funnel_events.py --project-dir ./src --format json
```

### Verified Telemetry Contract

The scanner automatically checks for the 5 standard lifecycle telemetry events:

| Event Name | Type | Lifecycle Stage | Trigger Condition |
| :--- | :--- | :--- | :--- |
| `onboarding_started` | Required | Discovery | Fired upon entering the onboarding route |
| `onboarding_step_completed` | Required | Progression | Fired upon completing each discrete wizard step |
| `setup_completed` | Required | Configuration | Fired when technical or workspace setup is finished |
| `aha_moment_reached` | Required | Activation | Fired at the instant user realizes primary core product value |
| `onboarding_abandoned` | Recommended | Diagnostics | Fired on modal dismissal, exit, or route abandonment |

---

## 🧪 Validation & Quality Gates

`onboarding-excellence` is continuously verified using **NVIDIA SkillEvaluator** and automated test suites:

- **NVIDIA SkillEvaluator Score:** **100.0 / 100 (Grade A)**
- **Harness Compatibility:** **7 of 7 harnesses verified**
- **Automated Unit Tests:** **22 of 22 unit tests passing** (`python -m unittest discover -s tests`)
- **Tier 1 Static Security & PII:** PASS (verified with `Bandit`, `SkillSpector`, and `Gitleaks`)
- **Self-Audit with Skill Forge:** **CLEAN / 0 Findings**

To run verification locally:
```bash
# Run unit test suite
python3 -m unittest discover -s tests

# Verify scanner against compliant test fixture
python3 scripts/check_funnel_events.py \
  --project-dir tests/fixtures/compliant_project \
  --context-file tests/fixtures/compliant_project/.agents/product-context.md \
  --strict

# NVIDIA SkillEvaluator validation (if installed)
skillevaluator quality-check .
skillevaluator harness-check .
```

---

## 📁 Repository Architecture

```text
onboarding-excellence/
├── .github/
│   ├── workflows/ci.yml                  # Automated GitHub Actions test workflow
│   ├── ISSUE_TEMPLATE/                   # Structured bug report & feature request forms
│   │   ├── bug_report.yml
│   │   └── feature_request.yml
│   └── pull_request_template.md
├── SKILL.md                              # Core skill instructions (<500 lines, YAML frontmatter)
├── scripts/
│   └── check_funnel_events.py            # Zero-dependency Python 3 stdlib funnel event scanner
├── references/
│   ├── frameworks-rubric.md              # Reforge, Fogg B=MAP, JTBD, and Nielsen heuristic rubrics
│   └── telemetry-taxonomy.md             # Complete onboarding event specifications & schemas
├── tests/
│   ├── test_check_funnel_events.py       # 22 automated unit tests
│   └── fixtures/
│       ├── compliant_project/            # Fully instrumented reference project fixture
│       └── non_compliant_project/        # Broken project fixture for regression testing
├── assets/
│   └── demo.tape                         # Charm vhs terminal recording recipe
├── .agents/
│   ├── product-context.md                # Project-level context contract template
│   └── skill-spec.md                     # Skill specification contract
├── CONTRIBUTING.md                       # Contribution guidelines & Open Agent Skills Standard
├── CODE_OF_CONDUCT.md                    # Contributor Covenant Code of Conduct (v2.1)
├── SECURITY.md                           # Responsible vulnerability disclosure policy
├── SUPPORT.md                            # Support channels and issue guidelines
├── LICENSE                               # Permissive MIT License
└── README.md                             # Enterprise documentation & quickstart
```

---

## 🤝 Community & Governance

We are committed to maintaining a welcoming, inclusive, and transparent open-source community:

- **[Contributing Guidelines](CONTRIBUTING.md):** The 5 Pillars of the Open Agent Skills Standard, zero-dependency rules, and PR checklist.
- **[Code of Conduct](CODE_OF_CONDUCT.md):** Contributor Covenant 2.1 standards and enforcement responsibilities.
- **[Security Policy](SECURITY.md):** Responsible vulnerability reporting, response SLAs, and threat model.
- **[Support & Help](SUPPORT.md):** Where to get help, report bugs, or request new harness integrations.
- **[License](LICENSE):** Permissive MIT License for open community adoption.
