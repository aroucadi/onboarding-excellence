# Skill Specification: onboarding-excellence

- **Name:** onboarding-excellence
- **Author:** Open Agent Skills Team
- **Tags:** onboarding, activation, telemetry, growth-loops, empty-states
- **Target Bottleneck:** Default coding agents generate multi-step tooltip carousels, lose form state on navigation, dump users onto dead-end empty screens, and skip telemetry instrumentation between registration and the Aha moment.
- **Measurable Value Delta:** Converts leaky multi-step walkthroughs into behaviorally sound activation funnels (Setup -> Aha -> Habit) with verified telemetry coverage and zero dead-end empty states.
- **Verification Script:** `scripts/check_funnel_events.py` (Python 3 stdlib, deterministic exit codes: 0 = compliant, 1 = issues found, 2 = CLI error).
- **Supported Harnesses:** Google Antigravity, Claude Code, Gemini CLI, Cursor, Windsurf, OpenAI Codex.
