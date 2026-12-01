#!/usr/bin/env python3
"""
test_check_funnel_events.py - Comprehensive test suite for check_funnel_events.py.

Uses standard library unittest.
Verifies zero pip dependencies, product context parsing, telemetry detection,
empty state and dead-end analysis, fixture execution, and CLI behavior.
"""

import ast
from contextlib import redirect_stderr, redirect_stdout
import io
import json
import os
from pathlib import Path
import sys
import unittest

# Ensure scripts directory is importable
TESTS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = TESTS_DIR.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import check_funnel_events
from check_funnel_events import (
    CORE_EVENTS,
    Category,
    FunnelScanner,
    ProductContextParser,
    Severity,
    main,
)


class TestZeroPipDependencies(unittest.TestCase):
    """Verifies that check_funnel_events.py uses ONLY the Python standard library."""

    def test_imports_only_standard_library(self):
        script_path = SCRIPTS_DIR / "check_funnel_events.py"
        self.assertTrue(script_path.exists(), f"Script not found at: {script_path}")

        source = script_path.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(script_path))

        imported_modules = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported_modules.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imported_modules.add(node.module.split(".")[0])

        # Allowed standard library modules
        stdlib_names = getattr(sys, "stdlib_module_names", None)
        if stdlib_names is None:
            # Fallback for Python < 3.10
            stdlib_names = {
                "argparse",
                "dataclasses",
                "enum",
                "json",
                "os",
                "pathlib",
                "re",
                "sys",
                "typing",
                "ast",
                "collections",
            }

        non_standard = [m for m in imported_modules if m not in stdlib_names]
        self.assertEqual(
            len(non_standard),
            0,
            f"check_funnel_events.py must not import third-party packages. Found: {non_standard}",
        )

        # Explicit check against common forbidden packages
        forbidden = {"yaml", "pyyaml", "click", "pydantic", "rich", "pytest", "requests"}
        violating = imported_modules.intersection(forbidden)
        self.assertEqual(
            len(violating),
            0,
            f"Forbidden third-party dependencies detected: {violating}",
        )


class TestProductContextParser(unittest.TestCase):
    """Tests parsing and validation of .agents/product-context.md files."""

    def setUp(self):
        self.compliant_context = (
            PROJECT_ROOT
            / "tests"
            / "fixtures"
            / "compliant_project"
            / ".agents"
            / "product-context.md"
        )
        self.non_compliant_context = (
            PROJECT_ROOT
            / "tests"
            / "fixtures"
            / "non_compliant_project"
            / ".agents"
            / "product-context.md"
        )
        self.bundle_template_context = (
            PROJECT_ROOT / ".agents" / "product-context.md"
        )

    def test_parse_compliant_fixture_context(self):
        validation = ProductContextParser.parse_file(self.compliant_context)
        self.assertTrue(validation.is_valid, f"Validation issues: {validation.issues}")
        self.assertEqual(validation.product_name, "VelocityApp")
        self.assertEqual(validation.aha_moment_event, "aha_moment_reached")
        self.assertTrue(validation.icp_defined)
        self.assertGreaterEqual(len(validation.jtbd_statements), 1)
        self.assertEqual(len(validation.issues), 0)

    def test_parse_bundle_template_context(self):
        validation = ProductContextParser.parse_file(self.bundle_template_context)
        self.assertTrue(validation.is_valid, f"Template issues: {validation.issues}")
        self.assertEqual(validation.product_name, "VelocityApp")
        self.assertEqual(validation.aha_moment_event, "aha_moment_reached")
        self.assertGreaterEqual(len(validation.jtbd_statements), 1)

    def test_parse_non_compliant_fixture_context(self):
        validation = ProductContextParser.parse_file(self.non_compliant_context)
        self.assertFalse(validation.is_valid)
        self.assertEqual(validation.product_name, "DefectiveApp")
        # Should flag missing JTBD and missing Aha Moment sections
        issue_texts = " ".join(validation.issues)
        self.assertIn("Jobs-to-be-Done", issue_texts)
        self.assertIn("Aha Moment", issue_texts)

    def test_parse_non_existent_file(self):
        fake_path = PROJECT_ROOT / "non_existent_file.md"
        validation = ProductContextParser.parse_file(fake_path)
        self.assertFalse(validation.is_valid)
        self.assertIn("does not exist", validation.issues[0])


class TestTelemetryDetection(unittest.TestCase):
    """Tests static regex pattern detection across multiple language paradigms."""

    def test_detects_all_five_core_events(self):
        for event_name in CORE_EVENTS.keys():
            self.assertIn(
                event_name,
                [
                    "onboarding_started",
                    "onboarding_step_completed",
                    "setup_completed",
                    "aha_moment_reached",
                    "onboarding_abandoned",
                ],
            )

    def test_js_ts_telemetry_patterns(self):
        sample_js = """
        analytics.track('onboarding_started', { flow_id: 'v1' });
        posthog.capture('onboarding_step_completed', { step: 1 });
        mixpanel.track('setup_completed');
        window.analytics.track('aha_moment_reached', { ttv: 45 });
        trackEvent('onboarding_abandoned', { reason: 'exit' });
        gtag('event', 'custom_aha_event', { category: 'activation' });
        """
        detected = set()
        for line in sample_js.splitlines():
            for pattern in check_funnel_events.TELEMETRY_PATTERNS:
                for match in pattern.finditer(line):
                    detected.add(match.group(1))

        expected = {
            "onboarding_started",
            "onboarding_step_completed",
            "setup_completed",
            "aha_moment_reached",
            "onboarding_abandoned",
            "custom_aha_event",
        }
        self.assertTrue(expected.issubset(detected), f"Missing: {expected - detected}")

    def test_python_telemetry_patterns(self):
        sample_py = """
        telemetry.track('onboarding_started')
        tracker.track('aha_moment_reached')
        """
        detected = set()
        for line in sample_py.splitlines():
            for pattern in check_funnel_events.TELEMETRY_PATTERNS:
                for match in pattern.finditer(line):
                    detected.add(match.group(1))

        self.assertIn("onboarding_started", detected)
        self.assertIn("aha_moment_reached", detected)

    def test_object_literal_telemetry_patterns(self):
        sample_obj = """
        dispatch({ event: 'onboarding_started', payload: {} });
        const payload = { eventName: 'setup_completed' };
        """
        detected = set()
        for line in sample_obj.splitlines():
            for pattern in check_funnel_events.TELEMETRY_PATTERNS:
                for match in pattern.finditer(line):
                    detected.add(match.group(1))

        self.assertIn("onboarding_started", detected)
        self.assertIn("setup_completed", detected)

    def test_multiline_telemetry_detection(self):
        sample_multiline = (
            "// Formatted with Prettier\n"
            "analytics.track(\n"
            "  'onboarding_started',\n"
            "  { flow_id: 'v1' }\n"
            ");\n"
            "\n"
            "posthog.capture(\n"
            "  'onboarding_step_completed',\n"
            "  { step: 2 }\n"
            ");\n"
        )
        detected = []
        for pattern in check_funnel_events.TELEMETRY_PATTERNS:
            for match in pattern.finditer(sample_multiline):
                event_name = match.group(1)
                line_no = sample_multiline[: match.start()].count("\n") + 1
                detected.append((event_name, line_no))

        event_dict = dict(detected)
        self.assertIn("onboarding_started", event_dict)
        self.assertEqual(event_dict["onboarding_started"], 2)
        self.assertIn("onboarding_step_completed", event_dict)
        self.assertEqual(event_dict["onboarding_step_completed"], 7)

    def test_optional_chaining_telemetry(self):
        sample_code = """
        analytics?.track('onboarding_started', { flow_id: 'v1' });
        window?.analytics?.track('setup_completed');
        posthog?.capture('aha_moment_reached');
        tracker?.track('onboarding_abandoned');
        """
        detected = set()
        for pattern in check_funnel_events.TELEMETRY_PATTERNS:
            for match in pattern.finditer(sample_code):
                detected.add(match.group(1))

        self.assertIn("onboarding_started", detected)
        self.assertIn("setup_completed", detected)
        self.assertIn("aha_moment_reached", detected)
        self.assertIn("onboarding_abandoned", detected)


class TestEmptyStateAndDeadEndDetection(unittest.TestCase):
    """Tests empty state CTA verification and dead-end route analysis."""

    def test_actionable_empty_state_detection(self):
        valid_component = """
        export function EmptyState({ onAction }) {
          return (
            <div className="empty-state">
              <p>No projects found</p>
              <button onClick={onAction} className="btn-primary">
                Create First Project
              </button>
            </div>
          );
        }
        """
        matches = list(check_funnel_events.ACTIONABLE_CTA_PATTERN.finditer(valid_component))
        self.assertGreaterEqual(len(matches), 1)

        has_active = False
        for m in matches:
            attrs = m.group(1)
            if not check_funnel_events.DISABLED_CTA_PATTERN.search(attrs):
                has_active = True
                break
        self.assertTrue(has_active)

    def test_dead_end_empty_state_detection(self):
        dead_end_component = """
        export function EmptyState() {
          return (
            <div className="empty-state">
              <p>No projects found</p>
            </div>
          );
        }
        """
        matches = list(check_funnel_events.ACTIONABLE_CTA_PATTERN.finditer(dead_end_component))
        self.assertEqual(len(matches), 0)

    def test_disabled_cta_empty_state_detection(self):
        disabled_component = """
        export function EmptyState() {
          return (
            <div className="empty-state">
              <p>No data</p>
              <button disabled className="btn-disabled">Create</button>
              <a href="#">Learn more</a>
            </div>
          );
        }
        """
        matches = list(check_funnel_events.ACTIONABLE_CTA_PATTERN.finditer(disabled_component))
        has_active = False
        for m in matches:
            attrs = m.group(1)
            if not check_funnel_events.DISABLED_CTA_PATTERN.search(attrs):
                has_active = True
                break
        self.assertFalse(has_active)

    def test_disabled_equals_false_cta_not_flagged(self):
        active_component = """
        export function ActiveEmptyState() {
          return (
            <div className="empty-state">
              <p>No projects found</p>
              <Button disabled={false} className="btn-primary">
                Create Project
              </Button>
              <button aria-disabled="false" className="btn-secondary">
                Import Existing
              </button>
            </div>
          );
        }
        """
        matches = list(check_funnel_events.ACTIONABLE_CTA_PATTERN.finditer(active_component))
        self.assertEqual(len(matches), 2)

        for m in matches:
            attrs = m.group(1)
            self.assertFalse(
                bool(check_funnel_events.DISABLED_CTA_PATTERN.search(attrs)),
                f"Active CTA attribute was falsely matched by DISABLED_CTA_PATTERN: {attrs}",
            )


class TestFullFixtureExecution(unittest.TestCase):
    """Runs scanner on synthetic compliant and non-compliant codebases."""

    def setUp(self):
        self.compliant_dir = PROJECT_ROOT / "tests" / "fixtures" / "compliant_project"
        self.non_compliant_dir = (
            PROJECT_ROOT / "tests" / "fixtures" / "non_compliant_project"
        )
        self.script_path = SCRIPTS_DIR / "check_funnel_events.py"

    def test_compliant_fixture_passes_programmatically(self):
        scanner = FunnelScanner(
            project_dir=self.compliant_dir,
            ignore_dirs={"node_modules", ".git", "fixtures"},
            context_file=self.compliant_dir / ".agents" / "product-context.md",
        )
        report = scanner.scan()
        self.assertTrue(report.passed, f"Issues found in compliant fixture: {report.issues}")
        self.assertEqual(len(report.issues), 0)
        self.assertTrue(report.context_validation.is_valid)

        # Verify all 5 core events present
        for event_name in CORE_EVENTS.keys():
            calls = report.detected_events.get(event_name, [])
            self.assertGreaterEqual(
                len(calls),
                1,
                f"Core event '{event_name}' was not detected in compliant fixture",
            )

    def test_compliant_fixture_subprocess_exit_code_zero(self):
        f_out = io.StringIO()
        f_err = io.StringIO()
        with redirect_stdout(f_out), redirect_stderr(f_err):
            exit_code = main([
                "--project-dir",
                str(self.compliant_dir),
                "--context-file",
                str(self.compliant_dir / ".agents" / "product-context.md"),
                "--strict",
            ])
        self.assertEqual(
            exit_code,
            0,
            f"Expected exit code 0 for compliant fixture. Stdout: {f_out.getvalue()}\nStderr: {f_err.getvalue()}",
        )
        self.assertIn("FINAL RESULT: PASSED", f_out.getvalue())

    def test_non_compliant_fixture_programmatically(self):
        scanner = FunnelScanner(
            project_dir=self.non_compliant_dir,
            ignore_dirs={"node_modules", ".git", "fixtures"},
            context_file=self.non_compliant_dir / ".agents" / "product-context.md",
        )
        report = scanner.scan()
        self.assertFalse(report.passed)

        issue_categories = {issue.category for issue in report.issues}
        self.assertIn(Category.MISSING_TELEMETRY.value, issue_categories)
        self.assertIn(Category.UNINSTRUMENTED_STEP.value, issue_categories)
        self.assertIn(Category.DEAD_END_EMPTY_STATE.value, issue_categories)
        self.assertIn(Category.DEAD_END_FLOW.value, issue_categories)
        self.assertIn(Category.CONTEXT_ERROR.value, issue_categories)

    def test_non_compliant_fixture_subprocess_exit_code_one(self):
        f_out = io.StringIO()
        f_err = io.StringIO()
        with redirect_stdout(f_out), redirect_stderr(f_err):
            exit_code = main([
                "--project-dir",
                str(self.non_compliant_dir),
                "--context-file",
                str(self.non_compliant_dir / ".agents" / "product-context.md"),
            ])
        self.assertEqual(
            exit_code,
            1,
            f"Expected exit code 1 for non-compliant fixture. Stdout: {f_out.getvalue()}\nStderr: {f_err.getvalue()}",
        )
        self.assertIn("FINAL RESULT: FAILED", f_out.getvalue())


class TestCommandLineInterface(unittest.TestCase):
    """Tests CLI arguments, exit codes, and output formatting."""

    def setUp(self):
        self.compliant_dir = PROJECT_ROOT / "tests" / "fixtures" / "compliant_project"
        self.script_path = SCRIPTS_DIR / "check_funnel_events.py"

    def test_json_output_format_schema(self):
        f_out = io.StringIO()
        f_err = io.StringIO()
        with redirect_stdout(f_out), redirect_stderr(f_err):
            exit_code = main([
                "--project-dir",
                str(self.compliant_dir),
                "--context-file",
                str(self.compliant_dir / ".agents" / "product-context.md"),
                "--format",
                "json",
            ])
        self.assertEqual(exit_code, 0)

        data = json.loads(f_out.getvalue())
        self.assertEqual(data["status"], "PASS")
        self.assertIn("summary", data)
        self.assertIn("core_telemetry_status", data)
        self.assertIn("events", data)
        self.assertIn("routes", data)
        self.assertIn("empty_states", data)
        self.assertIn("product_context", data)
        self.assertIn("issues", data)

        # Core status validation
        core = data["core_telemetry_status"]
        for event_name in CORE_EVENTS.keys():
            self.assertTrue(core[event_name]["present"])

    def test_invalid_project_dir_returns_code_two(self):
        f_out = io.StringIO()
        f_err = io.StringIO()
        with redirect_stdout(f_out), redirect_stderr(f_err):
            exit_code = main([
                "--project-dir",
                "directory_does_not_exist_xyz123",
            ])
        self.assertEqual(exit_code, 2)

    def test_cli_help_exits_code_zero(self):
        f_out = io.StringIO()
        f_err = io.StringIO()
        with redirect_stdout(f_out), redirect_stderr(f_err):
            exit_code = main(["--help"])
        self.assertEqual(
            exit_code, 0, f"Expected main(['--help']) to return 0, got {exit_code}"
        )
        self.assertIn("Static telemetry and onboarding funnel scanner", f_out.getvalue())


if __name__ == "__main__":
    unittest.main()
