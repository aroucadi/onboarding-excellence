#!/usr/bin/env python3
"""
check_funnel_events.py - Static telemetry and onboarding funnel scanner.

Scans project codebases for onboarding routes, empty states, and telemetry event
instrumentation calls using ONLY Python standard library modules.
"""

import argparse
from dataclasses import asdict, dataclass, field
from enum import Enum
import json
import os
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Optional, Set, Tuple


class Severity(str, Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"


class Category(str, Enum):
    MISSING_TELEMETRY = "MISSING_TELEMETRY"
    UNINSTRUMENTED_STEP = "UNINSTRUMENTED_STEP"
    DEAD_END_EMPTY_STATE = "DEAD_END_EMPTY_STATE"
    DEAD_END_FLOW = "DEAD_END_FLOW"
    CONTEXT_ERROR = "CONTEXT_ERROR"
    RECOMMENDED_TELEMETRY = "RECOMMENDED_TELEMETRY"


@dataclass
class TelemetryCall:
    event_name: str
    file_path: str
    line_number: int
    raw_snippet: str
    properties: Dict[str, Any] = field(default_factory=dict)


@dataclass
class OnboardingStep:
    file_path: str
    step_identifier: str
    line_number: int
    has_telemetry: bool
    telemetry_events: List[str] = field(default_factory=list)
    has_outbound_nav: bool = True
    is_dead_end: bool = False


@dataclass
class EmptyStateElement:
    file_path: str
    line_number: int
    component_name: str
    has_primary_cta: bool
    cta_text: Optional[str] = None
    cta_target: Optional[str] = None
    is_dead_end: bool = False


@dataclass
class ProductContextValidation:
    file_path: str
    is_valid: bool
    product_name: str
    icp_defined: bool
    jtbd_statements: List[str] = field(default_factory=list)
    aha_moment_event: str = "aha_moment_reached"
    target_ttv: str = ""
    conversion_baseline: str = ""
    issues: List[str] = field(default_factory=list)


@dataclass
class Issue:
    severity: str
    category: str
    file_path: str
    line_number: int
    message: str
    remediation: str


@dataclass
class FunnelScanReport:
    project_dir: str
    total_files_scanned: int
    detected_events: Dict[str, List[TelemetryCall]]
    detected_steps: List[OnboardingStep]
    detected_empty_states: List[EmptyStateElement]
    context_validation: Optional[ProductContextValidation]
    issues: List[Issue]
    passed: bool


# Core 5 telemetry events specification
CORE_EVENTS = {
    "onboarding_started": {
        "required": True,
        "description": "Triggered when user enters onboarding flow",
        "recommended_props": ["flow_id", "entry_point", "is_new_user"],
    },
    "onboarding_step_completed": {
        "required": True,
        "description": "Triggered upon completing each discrete onboarding step",
        "recommended_props": ["step_index", "step_name", "total_steps"],
    },
    "setup_completed": {
        "required": True,
        "description": "Triggered when technical / profile setup is complete",
        "recommended_props": ["total_duration_ms", "setup_type"],
    },
    "aha_moment_reached": {
        "required": True,
        "description": "Triggered when user experiences primary core product value",
        "recommended_props": ["aha_action_name", "time_to_aha_ms"],
    },
    "onboarding_abandoned": {
        "required": False,  # Recommended event
        "description": "Triggered when user exits, skips, or drops out of onboarding",
        "recommended_props": ["abandon_reason", "time_spent_total_ms"],
    },
}

SUPPORTED_EXTENSIONS = {
    ".py",
    ".js",
    ".mjs",
    ".cjs",
    ".ts",
    ".jsx",
    ".tsx",
    ".html",
    ".vue",
    ".svelte",
}

# Regex patterns for telemetry detection across languages
TELEMETRY_PATTERNS = [
    # analytics.track('event', {...}), posthog.capture('event', {...}), supports optional chaining (?.)
    re.compile(
        r"""(?:(?:window\s*(?:\.|\?\.)\s*)?analytics|posthog|mixpanel|amplitude|telemetry|tracker|eventTracker)\s*(?:\.|\?\.)\s*(?:track|capture|logEvent|record|send)\s*\(\s*['"]([a-zA-Z0-9_-]+)['"]\s*(?:,\s*(\{.*?\}))?""",
        re.DOTALL,
    ),
    # Standalone trackEvent('event', {...}), logEvent('event', {...})
    re.compile(
        r"""(?:trackEvent|logEvent|sendEvent)\s*\(\s*['"]([a-zA-Z0-9_-]+)['"]\s*(?:,\s*(\{.*?\}))?""",
        re.DOTALL,
    ),
    # gtag('event', 'event_name', {...})
    re.compile(
        r"""gtag\s*\(\s*['"]event['"]\s*,\s*['"]([a-zA-Z0-9_-]+)['"]\s*(?:,\s*(\{.*?\}))?""",
        re.DOTALL,
    ),
    # Python / JS tracker.track('event', ...), tracker?.track(...)
    re.compile(
        r"""(?:telemetry|tracker)\s*(?:\.|\?\.)\s*track\s*\(\s*['"]([a-zA-Z0-9_-]+)['"]""",
        re.DOTALL,
    ),
    # Object payload: event: 'event_name' or eventName: 'event_name'
    re.compile(
        r"""['"]?(?:event|eventName|action)['"]?\s*:\s*['"]([a-zA-Z0-9_-]+)['"]""",
        re.DOTALL,
    ),
]

# Patterns for onboarding routes and steps
ONBOARDING_PATH_PATTERN = re.compile(
    r"""[\\/](?:onboarding|welcome|setup|getting[-_]started|wizard|first[-_]run)[\\/]""",
    re.IGNORECASE,
)

STEP_CODE_INDICATORS = re.compile(
    r"""(?:\bstep\s*=\s*|\bcurrentStep\b|\bactiveStep\b|\bstepIndex\b|\bgoToStep\b|onboarding-step|<(?:\w*Step|\w*Stepper|\w*Wizard)\b)""",
    re.IGNORECASE,
)

# Outbound navigation indicators
OUTBOUND_NAV_PATTERN = re.compile(
    r"""(?:router\.push|navigate\(|nextStep|handleNext|handleStart|handleFinish|onSubmit|<form\b|<button\b[^>]*type=[\'"]submit[\'"]|<Link\b|<a\b[^>]*href=[\'"][^#\'"]+[\'"]|window\.location\.href\s*=)""",
    re.IGNORECASE,
)

# Empty state component indicators
EMPTY_STATE_NAME_PATTERN = re.compile(
    r"""(?:EmptyState|ZeroState|NoData|BlankSlate|empty[-_]state|zero[-_]state)""",
    re.IGNORECASE,
)

EMPTY_STATE_TEXT_PATTERN = re.compile(
    r"""(?:No\s+[\w\s]+\s+(?:yet|found|created|active|available)|Nothing\s+here\s+yet|Get\s+started\s+by|Create\s+your\s+first)""",
    re.IGNORECASE,
)

# Actionable button/link patterns (handles attributes with JSX arrow functions or quotes)
ACTIONABLE_CTA_PATTERN = re.compile(
    r"""<(?:button|Button|a|Link)\b((?:\{[^}]*\}|"[^"]*"|'[^']*'|[^>])*)>(.*?)<\/(?:button|Button|a|Link)>""",
    re.IGNORECASE | re.DOTALL,
)

DISABLED_CTA_PATTERN = re.compile(
    r"""(?:(?<!aria-)\bdisabled\b(?!\s*=\s*(?:\{false\}|["']false["']))|aria-disabled\s*=\s*(?:\{true\}|["']true["']|\{["']true["']\})|href\s*=\s*(?:["']#?["']|\{["']#?["']\})|cursor-not-allowed)""",
    re.IGNORECASE,
)


class ProductContextParser:
    """Parses and validates .agents/product-context.md without third-party dependencies."""

    @staticmethod
    def parse_file(path: Path) -> ProductContextValidation:
        if not path.exists():
            return ProductContextValidation(
                file_path=str(path),
                is_valid=False,
                product_name="",
                icp_defined=False,
                issues=[f"Product context file does not exist: {path}"],
            )

        try:
            content = path.read_text(encoding="utf-8")
        except Exception as e:
            return ProductContextValidation(
                file_path=str(path),
                is_valid=False,
                product_name="",
                icp_defined=False,
                issues=[f"Failed to read context file: {e}"],
            )

        issues: List[str] = []
        frontmatter = ProductContextParser._extract_frontmatter(content)

        product_name = frontmatter.get("product_name", "")
        if not product_name:
            issues.append("Missing required frontmatter property: 'product_name'")

        aha_moment_event = frontmatter.get("aha_moment_event", "aha_moment_reached")
        target_ttv = str(frontmatter.get("target_ttv_minutes", ""))
        conversion_baseline = str(frontmatter.get("conversion_baseline_pct", ""))

        # Check required Markdown sections
        icp_defined = bool(
            re.search(
                r"""(?im)^##\s*(?:\d+\.\s*)?.*(?:Ideal Customer Profile|ICP)""",
                content,
            )
        )
        if not icp_defined:
            issues.append("Missing required section: '## Ideal Customer Profile (ICP)'")

        jtbd_section_found = bool(
            re.search(
                r"""(?im)^##\s*(?:\d+\.\s*)?.*(?:Jobs[- ]to[- ]be[- ]Done|JTBD)""",
                content,
            )
        )
        if not jtbd_section_found:
            issues.append("Missing required section: '## Jobs-to-be-Done (JTBD)'")

        aha_section_found = bool(
            re.search(
                r"""(?im)^##\s*(?:\d+\.\s*)?.*(?:Aha Moment|Time[- ]to[- ]Value|TTV)""",
                content,
            )
        )
        if not aha_section_found:
            issues.append(
                "Missing required section: '## The Aha Moment & Value Delivery Threshold'"
            )

        # Extract JTBD statements (When ... I want to ... So I can ...)
        jtbd_statements: List[str] = []
        jtbd_pattern = re.compile(
            r"""(?is)(?:\*\*|\*)?When(?:\*\*|\*)?\s+(.*?)\s+(?:\*\*|\*)?I want to(?:\*\*|\*)?\s+(.*?)\s+(?:\*\*|\*)?So I can(?:\*\*|\*)?\s+([^\n\r]+)"""
        )
        for match in jtbd_pattern.finditer(content):
            jtbd_statements.append(match.group(0).strip())

        if jtbd_section_found and len(jtbd_statements) == 0:
            issues.append(
                "No standard JTBD Job Stories found matching syntax 'When [situation] I want to [action] So I can [outcome]'"
            )

        is_valid = len(issues) == 0
        return ProductContextValidation(
            file_path=str(path),
            is_valid=is_valid,
            product_name=product_name,
            icp_defined=icp_defined,
            jtbd_statements=jtbd_statements,
            aha_moment_event=aha_moment_event,
            target_ttv=target_ttv,
            conversion_baseline=conversion_baseline,
            issues=issues,
        )

    @staticmethod
    def _extract_frontmatter(content: str) -> Dict[str, Any]:
        result: Dict[str, Any] = {}
        if not content.startswith("---"):
            return result

        parts = content.split("---", 2)
        if len(parts) < 3:
            return result

        raw_yaml = parts[1].strip()
        for line in raw_yaml.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                key, val = line.split(":", 1)
                key = key.strip()
                val = val.strip().strip("'\"")
                result[key] = val

        return result


class FunnelScanner:
    """Scans code files for telemetry calls, onboarding steps, and empty states."""

    def __init__(
        self,
        project_dir: Path,
        ignore_dirs: Set[str],
        context_file: Optional[Path] = None,
        verbose: bool = False,
    ):
        self.project_dir = project_dir.resolve()
        self.ignore_dirs = ignore_dirs
        self.context_file = context_file
        self.verbose = verbose

        self.total_files_scanned = 0
        self.detected_events: Dict[str, List[TelemetryCall]] = {
            event_name: [] for event_name in CORE_EVENTS.keys()
        }
        self.detected_steps: List[OnboardingStep] = []
        self.detected_empty_states: List[EmptyStateElement] = []
        self.issues: List[Issue] = []
        self.context_validation: Optional[ProductContextValidation] = None

    def scan(self) -> FunnelScanReport:
        if not self.project_dir.exists() or not self.project_dir.is_dir():
            raise FileNotFoundError(
                f"Project directory does not exist or is not a directory: {self.project_dir}"
            )

        # 1. Validate Product Context
        self._validate_context()

        # 2. Walk and scan files
        for root, dirs, files in os.walk(self.project_dir):
            dirs[:] = [
                d
                for d in dirs
                if d not in self.ignore_dirs
                and not d.startswith(".")
                and d != "fixtures"
            ]

            for file in files:
                ext = Path(file).suffix.lower()
                if ext in SUPPORTED_EXTENSIONS:
                    file_path = Path(root) / file
                    self._scan_file(file_path)

        # 3. Analyze step and event coverage
        self._evaluate_telemetry_coverage()
        self._evaluate_onboarding_steps()
        self._evaluate_empty_states()

        # Determine pass/fail status
        has_errors = any(issue.severity == Severity.ERROR.value for issue in self.issues)
        passed = not has_errors

        return FunnelScanReport(
            project_dir=str(self.project_dir),
            total_files_scanned=self.total_files_scanned,
            detected_events=self.detected_events,
            detected_steps=self.detected_steps,
            detected_empty_states=self.detected_empty_states,
            context_validation=self.context_validation,
            issues=self.issues,
            passed=passed,
        )

    def _validate_context(self) -> None:
        target_context_path: Optional[Path] = None
        if self.context_file:
            target_context_path = self.context_file.resolve()
        else:
            default_path = self.project_dir / ".agents" / "product-context.md"
            if default_path.exists():
                target_context_path = default_path

        if target_context_path:
            self.context_validation = ProductContextParser.parse_file(target_context_path)
            if not self.context_validation.is_valid:
                for issue_msg in self.context_validation.issues:
                    self.issues.append(
                        Issue(
                            severity=Severity.ERROR.value,
                            category=Category.CONTEXT_ERROR.value,
                            file_path=str(target_context_path),
                            line_number=1,
                            message=issue_msg,
                            remediation="Update .agents/product-context.md with required frontmatter and sections (ICP, JTBD, Aha Moment).",
                        )
                    )
            # Register custom aha moment event if specified
            if (
                self.context_validation.aha_moment_event
                and self.context_validation.aha_moment_event not in self.detected_events
            ):
                self.detected_events[self.context_validation.aha_moment_event] = []

    def _scan_file(self, file_path: Path) -> None:
        self.total_files_scanned += 1
        rel_path = file_path.relative_to(self.project_dir)

        try:
            content = file_path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return

        lines = content.splitlines()

        # 1. Telemetry scan
        file_events: List[Tuple[str, int, str]] = []
        seen_events: Set[Tuple[str, int]] = set()

        def add_event(name: str, line_no: int, snippet: str) -> None:
            if (name, line_no) in seen_events:
                return
            seen_events.add((name, line_no))
            file_events.append((name, line_no, snippet))
            telemetry_call = TelemetryCall(
                event_name=name,
                file_path=str(rel_path),
                line_number=line_no,
                raw_snippet=snippet,
            )
            if name not in self.detected_events:
                self.detected_events[name] = []
            self.detected_events[name].append(telemetry_call)

        # First pass: line-by-line scan for single-line calls
        for line_idx, line in enumerate(lines, start=1):
            for pattern in TELEMETRY_PATTERNS:
                for match in pattern.finditer(line):
                    event_name = match.group(1)
                    add_event(event_name, line_idx, line.strip())

        # Second pass: multi-line scan over full content for formatted calls spanning newlines
        for pattern in TELEMETRY_PATTERNS:
            for match in pattern.finditer(content):
                event_name = match.group(1)
                match_line = content[: match.start()].count("\n") + 1
                matched_snippet = content[match.start() : match.end()].strip()
                add_event(event_name, match_line, matched_snippet)

        # 2. Onboarding step / route detection
        is_onboarding_path = bool(ONBOARDING_PATH_PATTERN.search(str(file_path)))
        has_step_indicator = bool(STEP_CODE_INDICATORS.search(content))

        if is_onboarding_path or has_step_indicator:
            # Check outbound navigation
            has_nav = bool(OUTBOUND_NAV_PATTERN.search(content))
            # Has button or link with action
            action_buttons = list(ACTIONABLE_CTA_PATTERN.finditer(content))
            valid_action = False
            for btn in action_buttons:
                attrs = btn.group(1)
                if not DISABLED_CTA_PATTERN.search(attrs):
                    valid_action = True
                    break

            has_outbound = has_nav or valid_action
            is_dead_end = not has_outbound

            step_events = [e[0] for e in file_events]
            has_telemetry = len(step_events) > 0

            step_elem = OnboardingStep(
                file_path=str(rel_path),
                step_identifier=file_path.stem,
                line_number=1,
                has_telemetry=has_telemetry,
                telemetry_events=step_events,
                has_outbound_nav=has_outbound,
                is_dead_end=is_dead_end,
            )
            self.detected_steps.append(step_elem)

        # 3. Empty state detection
        is_empty_state_name = bool(EMPTY_STATE_NAME_PATTERN.search(str(file_path.name)))
        is_empty_state_content = bool(EMPTY_STATE_NAME_PATTERN.search(content)) or bool(
            EMPTY_STATE_TEXT_PATTERN.search(content)
        )

        if is_empty_state_name or is_empty_state_content:
            # Analyze CTA
            buttons = list(ACTIONABLE_CTA_PATTERN.finditer(content))
            has_active_cta = False
            cta_text = None

            for btn_match in buttons:
                attrs = btn_match.group(1)
                text = btn_match.group(2).strip()
                if not DISABLED_CTA_PATTERN.search(attrs):
                    has_active_cta = True
                    cta_text = re.sub(r"""<[^>]+>""", "", text).strip()
                    break

            is_empty_dead_end = not has_active_cta

            empty_elem = EmptyStateElement(
                file_path=str(rel_path),
                line_number=1,
                component_name=file_path.stem,
                has_primary_cta=has_active_cta,
                cta_text=cta_text,
                is_dead_end=is_empty_dead_end,
            )
            self.detected_empty_states.append(empty_elem)

    def _evaluate_telemetry_coverage(self) -> None:
        # Check standard core events
        for event_name, config in CORE_EVENTS.items():
            calls = self.detected_events.get(event_name, [])
            if not calls:
                if config["required"]:
                    self.issues.append(
                        Issue(
                            severity=Severity.ERROR.value,
                            category=Category.MISSING_TELEMETRY.value,
                            file_path=str(self.project_dir),
                            line_number=1,
                            message=f"Missing required core telemetry event: '{event_name}' ({config['description']})",
                            remediation=f"Instrument '{event_name}' in the relevant onboarding component or route.",
                        )
                    )
                else:
                    self.issues.append(
                        Issue(
                            severity=Severity.WARNING.value,
                            category=Category.RECOMMENDED_TELEMETRY.value,
                            file_path=str(self.project_dir),
                            line_number=1,
                            message=f"Missing recommended telemetry event: '{event_name}' ({config['description']})",
                            remediation=f"Instrument '{event_name}' on abandonment/dismiss hooks to measure drop-off.",
                        )
                    )

        # Cross-reference with custom Aha moment from product context
        if self.context_validation and self.context_validation.aha_moment_event:
            custom_aha = self.context_validation.aha_moment_event
            if not self.detected_events.get(custom_aha):
                self.issues.append(
                    Issue(
                        severity=Severity.ERROR.value,
                        category=Category.MISSING_TELEMETRY.value,
                        file_path=self.context_validation.file_path,
                        line_number=1,
                        message=f"Aha Moment event declared in product context ('{custom_aha}') was not detected in any scanned code files.",
                        remediation=f"Instrument '{custom_aha}' in the product codebase where core value is achieved.",
                    )
                )

    def _evaluate_onboarding_steps(self) -> None:
        for step in self.detected_steps:
            if not step.has_telemetry:
                self.issues.append(
                    Issue(
                        severity=Severity.ERROR.value,
                        category=Category.UNINSTRUMENTED_STEP.value,
                        file_path=step.file_path,
                        line_number=step.line_number,
                        message=f"Onboarding step or route '{step.step_identifier}' has no telemetry event instrumentation.",
                        remediation="Add an event call such as 'onboarding_step_completed' to track user progress through this step.",
                    )
                )

            if step.is_dead_end:
                self.issues.append(
                    Issue(
                        severity=Severity.ERROR.value,
                        category=Category.DEAD_END_FLOW.value,
                        file_path=step.file_path,
                        line_number=step.line_number,
                        message=f"Onboarding flow in '{step.file_path}' is a dead-end with no forward navigation, active CTA, or form submission.",
                        remediation="Add an active Next/Continue button or link to allow forward user progress.",
                    )
                )

    def _evaluate_empty_states(self) -> None:
        for empty_state in self.detected_empty_states:
            if empty_state.is_dead_end:
                self.issues.append(
                    Issue(
                        severity=Severity.ERROR.value,
                        category=Category.DEAD_END_EMPTY_STATE.value,
                        file_path=empty_state.file_path,
                        line_number=empty_state.line_number,
                        message=f"Empty state in '{empty_state.file_path}' is a dead end: missing active Call-to-Action (CTA) or button is disabled.",
                        remediation="Add an enabled, prominent Primary CTA button allowing the user to create their first item or load sample templates.",
                    )
                )


class ReportFormatter:
    """Formats scan results into human-readable text or structured JSON."""

    @staticmethod
    def format_text(report: FunnelScanReport, strict: bool = False) -> str:
        lines: List[str] = []
        lines.append("=" * 80)
        lines.append("ONBOARDING EXCELLENCE: FUNNEL & TELEMETRY SCAN REPORT")
        lines.append("=" * 80)
        lines.append(f"Target Directory: {report.project_dir}")
        lines.append(f"Files Scanned:    {report.total_files_scanned}")

        # Summary of telemetry
        lines.append("\n--- Core Telemetry Events Status ---")
        for event_name, config in CORE_EVENTS.items():
            calls = report.detected_events.get(event_name, [])
            status_tag = f"[FOUND ({len(calls)})]" if calls else "[MISSING]"
            req_str = "Required" if config["required"] else "Recommended"
            lines.append(f"  {status_tag:<14} {event_name:<28} ({req_str})")

        # Summary of steps
        lines.append(f"\n--- Onboarding Steps Detected ({len(report.detected_steps)}) ---")
        if report.detected_steps:
            for step in report.detected_steps:
                telemetry_tag = "Instrumented" if step.has_telemetry else "UNINSTRUMENTED"
                nav_tag = "Outbound Active" if not step.is_dead_end else "DEAD END"
                lines.append(
                    f"  {step.file_path} -> [{telemetry_tag}] [{nav_tag}]"
                )
        else:
            lines.append("  No specific onboarding step routes detected.")

        # Summary of empty states
        lines.append(
            f"\n--- Empty States Detected ({len(report.detected_empty_states)}) ---"
        )
        if report.detected_empty_states:
            for es in report.detected_empty_states:
                cta_tag = (
                    f"Active CTA: '{es.cta_text}'"
                    if not es.is_dead_end
                    else "DEAD END (No active CTA)"
                )
                lines.append(f"  {es.file_path} -> [{cta_tag}]")
        else:
            lines.append("  No empty state components detected.")

        # Product context status
        lines.append("\n--- Product Context Integration ---")
        if report.context_validation:
            ctx = report.context_validation
            ctx_status = "VALID" if ctx.is_valid else "INVALID / DEFECTIVE"
            lines.append(f"  Context File: {ctx.file_path}")
            lines.append(f"  Status:       [{ctx_status}]")
            lines.append(f"  Product Name: {ctx.product_name or 'N/A'}")
            lines.append(f"  Aha Event:    {ctx.aha_moment_event}")
            lines.append(f"  Target TTV:   {ctx.target_ttv or 'N/A'}")
            lines.append(f"  JTBD Count:   {len(ctx.jtbd_statements)}")
        else:
            lines.append(
                "  No .agents/product-context.md file detected or specified."
            )

        # Issues
        lines.append(f"\n--- Issues Identified ({len(report.issues)}) ---")
        if report.issues:
            for idx, issue in enumerate(report.issues, start=1):
                lines.append(f"  {idx}. [{issue.severity}] {issue.category}")
                lines.append(f"     Location:    {issue.file_path}:{issue.line_number}")
                lines.append(f"     Description: {issue.message}")
                lines.append(f"     Remedy:      {issue.remediation}")
                lines.append("")
        else:
            lines.append("  Zero issues detected. Full onboarding compliance!\n")

        # Final verdict
        verdict = "PASSED" if report.passed else "FAILED"
        if strict and any(i.severity == Severity.WARNING.value for i in report.issues):
            verdict = "FAILED (Strict mode enabled, warnings treated as failure)"

        lines.append("=" * 80)
        lines.append(f"FINAL RESULT: {verdict}")
        lines.append("=" * 80)
        return "\n".join(lines)

    @staticmethod
    def format_json(report: FunnelScanReport, strict: bool = False) -> str:
        data: Dict[str, Any] = {
            "status": "PASS" if report.passed else "FAIL",
            "project_dir": report.project_dir,
            "summary": {
                "files_scanned": report.total_files_scanned,
                "events_detected_count": sum(
                    len(calls) for calls in report.detected_events.values()
                ),
                "routes_detected_count": len(report.detected_steps),
                "empty_states_count": len(report.detected_empty_states),
                "issues_count": len(report.issues),
                "errors_count": sum(
                    1 for i in report.issues if i.severity == Severity.ERROR.value
                ),
                "warnings_count": sum(
                    1 for i in report.issues if i.severity == Severity.WARNING.value
                ),
            },
            "core_telemetry_status": {
                name: {
                    "present": len(report.detected_events.get(name, [])) > 0,
                    "occurrences": len(report.detected_events.get(name, [])),
                    "required": CORE_EVENTS[name]["required"],
                }
                for name in CORE_EVENTS.keys()
            },
            "events": [
                {
                    "name": call.event_name,
                    "file": call.file_path,
                    "line": call.line_number,
                    "snippet": call.raw_snippet,
                }
                for event_list in report.detected_events.values()
                for call in event_list
            ],
            "routes": [asdict(step) for step in report.detected_steps],
            "empty_states": [asdict(es) for es in report.detected_empty_states],
            "product_context": (
                asdict(report.context_validation)
                if report.context_validation
                else None
            ),
            "issues": [asdict(issue) for issue in report.issues],
        }

        if strict and data["summary"]["warnings_count"] > 0:
            data["status"] = "FAIL"

        return json.dumps(data, indent=2)


def parse_arguments(args: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Static telemetry and onboarding funnel scanner for web and app codebases."
    )
    parser.add_argument(
        "--project-dir",
        type=str,
        default=".",
        help="Root directory of the project codebase to scan (default: current directory).",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output report format (default: text).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Strict mode: exit with failure code 1 on any warning, missing recommended telemetry, or empty state issue.",
    )
    parser.add_argument(
        "--context-file",
        type=str,
        default=None,
        help="Path to .agents/product-context.md file to validate product context and cross-reference Aha Moment telemetry.",
    )
    parser.add_argument(
        "--ignore-dirs",
        type=str,
        default="node_modules,.git,__pycache__,.venv,venv,dist,build,.next,.nuxt,.turbo,.agents,coverage",
        help="Comma-separated list of directories to exclude from scanning.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print verbose file-by-file scan progress and line matches.",
    )
    return parser.parse_args(args)


def main(cli_args: Optional[List[str]] = None) -> int:
    try:
        args = parse_arguments(cli_args)
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else (0 if e.code is None else 2)

    project_dir = Path(args.project_dir)
    if not project_dir.exists() or not project_dir.is_dir():
        sys.stderr.write(
            f"Error: Target project directory does not exist or is not a directory: {args.project_dir}\n"
        )
        return 2

    context_file = Path(args.context_file) if args.context_file else None
    if context_file and not context_file.exists():
        sys.stderr.write(f"Error: Specified context file does not exist: {args.context_file}\n")
        return 2

    ignore_dirs = {d.strip() for d in args.ignore_dirs.split(",") if d.strip()}

    scanner = FunnelScanner(
        project_dir=project_dir,
        ignore_dirs=ignore_dirs,
        context_file=context_file,
        verbose=args.verbose,
    )

    try:
        report = scanner.scan()
    except Exception as exc:
        sys.stderr.write(f"Scan execution error: {exc}\n")
        return 2

    # Formatting
    if args.format == "json":
        output = ReportFormatter.format_json(report, strict=args.strict)
    else:
        output = ReportFormatter.format_text(report, strict=args.strict)

    print(output)

    # Determine exit code:
    # 0 = Pass
    # 1 = Fail (errors, or warnings in strict mode)
    if not report.passed:
        return 1

    if args.strict and any(
        issue.severity == Severity.WARNING.value for issue in report.issues
    ):
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
