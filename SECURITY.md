# Security Policy

`onboarding-excellence` takes the security, reliability, and safety of autonomous AI agent workflows seriously. As a tool designed to inspect web and mobile product codebases for telemetry instrumentation, empty state CTAs, and onboarding routes, ensuring zero code execution of untrusted files, zero path traversal, and zero secret exposure is paramount.

---

## Supported Versions

Security updates are actively maintained for the following versions:

| Version | Supported | Notes |
| :--- | :--- | :--- |
| `1.0.x` (main) | :white_check_mark: | Active release branch |
| `< 1.0` | :x: | Unsupported prototype snapshots |

---

## Reporting a Vulnerability

If you discover a security vulnerability, prompt injection vector, or path traversal flaw within `onboarding-excellence`:

**Please DO NOT open a public GitHub issue.** Public issues disclose vulnerabilities before a patch can be deployed.

Instead, please report security concerns via:
1. **GitHub Private Vulnerability Reporting:** Navigate to the **Security** tab of the repository and select **Report a vulnerability** or view [Advisories](https://github.com/agent-skills/onboarding-excellence/security/advisories).
2. **Security Contact:** Email security concerns to `security@example.com` or contact project maintainers.

### What to Include in Your Report

To help us triage and resolve the issue quickly, please provide:
- Description of the vulnerability or security flaw.
- Step-by-step instructions or minimal reproducible test case (e.g. malformed route structure or malicious path argument).
- Potential impact (e.g., arbitrary file read, filesystem boundary escape, credential leakage).
- Affected environment, Python version, OS, and agent harness (e.g., Antigravity, Claude Code, Codex).
- Proposed fix or mitigation, if available.

### Response Timelines & SLA

- **Initial Acknowledgment:** Within 48 hours of report submission.
- **Triage & Severity Assessment:** Within 5 business days.
- **Patch & Advisory Release:** Coordinated with the reporter before public disclosure.

---

## Security Architecture & Threat Model

`onboarding-excellence` operates under strict security boundaries:
1. **Zero External Dependencies:** `check_funnel_events.py` relies exclusively on the Python standard library, eliminating third-party supply chain risks and malicious pip dependencies.
2. **Deterministic Read-Only Scans:** Codebase audits analyze static file tokens and component patterns without executing scanned code or untrusted scripts.
3. **No Network Telemetry:** `onboarding-excellence` transmits zero telemetry, code excerpts, or tokens to external servers.
4. **Zero Secrets Logging:** Scanners do not log or store environment variables, API keys, or private credentials.
