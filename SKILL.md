---
name: onboarding-excellence
description: Use when evaluating, redesigning, or instrumenting user onboarding funnels, first-run activation journeys, empty states, and product telemetry across web and mobile apps.
metadata:
  author: Open Agent Skills Team
  tags:
    - onboarding
    - activation
    - telemetry
    - growth-loops
    - empty-states
---

# Onboarding Excellence: Product Onboarding Evaluation, Redesign & Telemetry Instrumentation

> *"Onboarding is not a tour; it is the fastest, lowest-friction bridge between a user's intent and their first experience of realized value."*

`onboarding-excellence` transforms first-run product experiences from leaky, generic walkthroughs into high-converting, behaviorally sound activation engines. It equips agents and product teams to systematically evaluate, redesign, and instrument onboarding funnels across web, mobile, and desktop applications.

---

## Purpose

`onboarding-excellence` guides AI agents and product engineering teams in evaluating, redesigning, and instrumenting first-run user experiences. It replaces generic walkthroughs with high-converting activation funnels grounded in Reforge Growth Loops, Jobs-to-be-Done (JTBD), BJ Fogg's Behavior Model (B=MAP), and Nielsen's Usability Heuristics.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Codebase Access:** Web or mobile codebase containing routes, onboarding steps, or empty states.
- **Product Context:** Project `.agents/product-context.md` (recommended) or ICP/JTBD framing.

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/check_funnel_events.py` | Standalone CLI tool to scan web/mobile projects for onboarding routes, empty state CTAs, and telemetry instrumentation | `run_script("scripts/check_funnel_events.py", ["--project-dir", "<path>", "--context-file", "<context_path>", "--strict"])` |

---

## When to Activate

Activate this skill whenever you are tasked with:
- **Auditing existing onboarding flows**: Diagnosing drop-off, friction, high churn rates between signup and Day 1, or poor activation metrics.
- **Designing greenfield onboarding journeys**: Architecting first-run user experiences, signups, role selection wizards, and interactive sandbox environments.
- **Optimizing Time-to-Value (TTV)**: Accelerating how quickly users cross the chasm from registration to their quantifiable "Aha Moment."
- **Empty State Engineering**: Transforming blank slates, dashboards, and zero-data screens into action-oriented conversion catalysts.
- **Telemetry & Funnel Instrumentation**: Implementing or auditing analytics events (`onboarding_started`, `onboarding_step_completed`, `setup_completed`, `aha_moment_reached`, `onboarding_abandoned`) and running automated codebase funnel validation.

### Activation Triggers & Keywords
`audit onboarding`, `onboarding flow`, `signup friction`, `activation funnel`, `time to value`, `Aha moment`, `empty state`, `first run experience`, `growth loops`, `reforge activation`, `fogg behavior model`, `check_funnel_events.py`.

---

## Workspace Context Integration (`.agents/product-context.md`)

Prior to performing an audit or redesign, always search for project-specific business context:

1. **Check for Context File**: Look for `.agents/product-context.md` at the workspace root.
2. **Extract Key Parameters**:
   - `ICP Persona`: Technical tier, role, team size, and immediate trigger.
   - `Core JTBD`: Job Story (`When [situation], I want to [action], So I can [outcome]`).
   - `Aha Moment Event`: Quantifiable threshold of value delivery and specific telemetry event name.
   - `Target TTV`: Target wall-clock time and click budget to reach value.
   - `Conversion Baseline`: Current baseline vs. target activation percentage.
3. **If Missing**:
   - Offer to scaffold `.agents/product-context.md` using the bundle's template at `.agents/product-context.md`.
   - Alternatively, conduct an abbreviated Phase 1 Discovery interview to populate essential context before proceeding.

---

## Instructions

Execute the following 4-phase sequential workflow for every onboarding engagement. Use imperative commands, run verification scripts, and validate artifacts before proceeding.

### Phase 1: Discovery Framing

1. **Identify the Ideal Customer Profile (ICP)**:
   - Profile the user's role, technical sophistication tier (Novice, Competent, Power User), and immediate emotional state upon signing up.
2. **Formulate the Core JTBD Job Story**:
   - Express the user's core intent using standard Job Story syntax:
     > **When** `[specific situation, context, or trigger]`,  
     > **I want to** `[motivation, core action, or capability]`,  
     > **So I can** `[desired functional, emotional, or social outcome]`.
3. **Define the Quantifiable Aha Moment**:
   - Distinguish *Setup Completion* (account ready) from the *Aha Moment* (first realization of value).
   - *Examples*:
     - Slack: 2,000 messages sent across a team.
     - Loom: First video recorded and shared via link.
     - VelocityApp: First query executed with real-time latency graphs displayed.
4. **Establish the Time-to-Value (TTV) Budget**:
   - Specify maximum acceptable elapsed time (e.g., `< 180 seconds`) and interaction budget (e.g., `≤ 5 active clicks`).
5. **Produce Deliverable**: **Discovery Framing Card** summarizing ICP, JTBD, Aha definition, and TTV targets.

---

### Phase 2: Behavioral & Usability Friction Audit

1. **Inspect BJ Fogg Behavior Model ($B = MAP$) Dynamics**:
   - Behavior occurs when **Motivation ($M$)**, **Ability ($A$)**, and a **Prompt ($P$)** converge at or above the Action Line.
   - Audit the **6 Elements of Simplicity (Ability)**:
     - **Time**: How many seconds does each step take?
     - **Money**: Are upfront paywalls or payment details demanded before value?
     - **Physical Effort**: Clicks, keystrokes, form fields, page transitions.
     - **Brain Cycles (Mental Effort)**: Jargon, cognitive load, ambiguous choices.
     - **Social Deviance**: Forcing awkward team invites or public broadcasts.
     - **Non-Routine**: Deviating from familiar web/app design conventions.
   - Audit **Prompts**: Are prompts actionable Facilitators (when motivation is high but ability low) or Sparks (when ability is high but motivation low)?
2. **Evaluate Nielsen's 10 Usability Heuristics**:
   - Evaluate against the 10 heuristics with a focus on first-run flows:
     - *Visibility of system status*: Step indicators, progress bars, deterministic spinners.
     - *User control and freedom*: Unambiguous "Back", "Skip", or "Save & Finish Later".
     - *Error prevention & recovery*: Inline validation, non-destructive defaults, input retention.
     - *Recognition rather than recall*: Clickable cards over blank input boxes.
3. **Categorize Severity (0 to 4 Scale)**:
   - **4 - Usability Catastrophe**: Blocks forward progress entirely; user is trapped or data lost.
   - **3 - Major Usability Issue**: Severe cognitive friction or high drop-off likelihood.
   - **2 - Minor Usability Issue**: Annoyance or momentary confusion that slows progression.
   - **1 - Cosmetic Issue**: Visual polish or minor phrasing infelicity.
   - **0 - No Issue**: Follows best practices.
4. **Produce Deliverable**: **Friction Audit Matrix** tabulating Screen/Step, Heuristic/Fogg Element, Severity, Root Cause, and Recommended Remedy.

---

### Phase 3: Onboarding Redesign Plan

1. **Architect Reforge Growth Loops Staging**:
   - **Setup Stage**:
     - Strip all non-essential profiling questions.
     - Enforce progressive profiling (defer company size, phone number, and secondary preferences until after activation).
     - Store partial inputs in client-side state/localStorage so navigation never wipes data.
   - **Aha Bridge Stage**:
     - Fast-track the user directly to their first core action.
     - Provide **Interactive Sandboxes** or **Pre-populated Templates** (never start with a zero-data blank screen).
   - **Habit Formation Loop**:
     - Establish the trigger-action-reward cycle (e.g., automated summary email, bookmark suggestion, collaboration link).
2. **Structure High-Converting Empty States**:
   Every empty screen MUST include:
   - **Visual Anchor Preview**: High-fidelity graphic or ghosted skeleton showing what populated value looks like.
   - **Educational Benefit Statement**: 1 concise sentence explaining what this view does and why it matters.
   - **Primary Action CTA**: Prominent, high-contrast button triggering immediate creation (e.g., "Create First Project").
   - **Sample / Template Fallback**: Secondary 1-click option to load sample data or clone a pre-made template.
3. **Streamline Progressive Disclosure & Branching**:
   - Use a single high-intent fork (e.g., "What is your primary goal today? [Option A] [Option B]") to route users into tailored mini-flows.
   - Never present more than 3 branching options upfront.
4. **Produce Deliverable**: **Onboarding Redesign Blueprint** featuring step-by-step wireframe specs, copy guidelines, and empty state mockups.

---

### Phase 4: Telemetry Instrumentation & Discovery Validation

1. **Instrument the 5 Standard Core Events**:
   - `onboarding_started`: Fired upon entering the onboarding route.
   - `onboarding_step_completed`: Fired upon successfully completing each wizard step.
   - `setup_completed`: Fired when required configuration/workspace setup is completed.
   - `aha_moment_reached`: Fired at the exact instant the user experiences core product value.
   - `onboarding_abandoned`: Fired on exit, modal dismissal, or tab close before activation.
2. **Execute Automated Codebase Verification**:
   - Run the bundled verification script using `run_script` or command line:
     ```bash
     python scripts/check_funnel_events.py --project-dir <project_path> --context-file <context_path> --strict
     ```
   - Agent programmatic invocation:
     ```python
     run_script("scripts/check_funnel_events.py", ["--project-dir", "<project_path>", "--context-file", "<context_path>", "--strict"])
     ```
   - Verify that:
     - All 5 core events (or declared custom Aha events) are detected.
     - No uninstrumented wizard steps exist.
     - No dead-end routes (missing forward navigation) exist.
     - No dead-end empty states (empty states lacking active CTAs) exist.
3. **Formulate Experimentation & Validation Hypothesis**:
   - Construct a testable hypothesis:
     > *"By replacing the 6-step profiling questionnaire with a 1-click template sandbox in Step 2, we hypothesize that Setup-to-Aha conversion will increase from 33% to 55% within 14 days, with zero regression in Day-7 retention."*
4. **Produce Deliverable**: **Verification & Instrumentation Report** with test logs, event payload schemas, and experimentation parameters.

---

## Strict Anti-Pattern Constraints (The 6 Deadly Sins)

Every onboarding evaluation or redesign produced by this skill MUST enforce these six non-negotiable rules:

### 🚫 Anti-Pattern 1: The Multi-Step Tooltip Carousel
- **Violation**: Forcing users through a 4+ step modal or floating tooltip tour (e.g., Intro.js/Shepherd clicking "Next", "Next", "Got it") before allowing interaction.
- **Constraint**: Strictly forbid mandatory tooltip carousels >3 steps. Replace with contextual, inline helper hints or interactive checklist items that activate on demand.

### 🚫 Anti-Pattern 2: Form Amnesia / State Loss
- **Violation**: Losing user input, form field data, or uploaded assets when validation fails, when the user navigates "Back", or on page refresh.
- **Constraint**: All multi-step wizards MUST preserve form state in persistent client state (e.g., `localStorage`, URL search params, or persistent form stores).

### 🚫 Anti-Pattern 3: Premature Blocking Verification
- **Violation**: Demanding email inbox link verification, phone OTP, or credit card details before the user is permitted to see or interact with the product.
- **Constraint**: Defer blocking verification. Allow sandbox exploration or reverse trials where users access core value immediately, validating email asynchronously.

### 🚫 Anti-Pattern 4: Dead-End Empty States
- **Violation**: Rendering a blank white canvas or generic "No items found" / "No data available" message with no primary action button.
- **Constraint**: Every empty state MUST feature an actionable Primary CTA and an option to load pre-configured sample data.

### 🚫 Anti-Pattern 5: The Upfront Interrogation
- **Violation**: Subjecting new signups to a 6+ question demographic/profiling questionnaire ("What is your company size?", "What industry?", "How did you hear about us?") before delivering value.
- **Constraint**: Limit initial intake to maximum 1 high-impact intent question. Defer all secondary profiling until after the Aha moment is reached.

### 🚫 Anti-Pattern 6: Passive Dashboard Dumping
- **Violation**: Completing signup and immediately dumping the user onto an empty, unguided analytics dashboard with zero directional guidance.
- **Constraint**: New users arriving on the dashboard MUST be greeted with an interactive "Getting Started" progress checklist or an active template sandbox.

---

## Limitations

- **Static Analysis Scope:** `scripts/check_funnel_events.py` inspects static route patterns, JSX/TSX/HTML components, and telemetry function invocations. Runtime network tracking requests are not captured without live execution.
- **Dynamic Routing:** Highly abstracted dynamic routing (e.g., server-driven UI engines) may require explicit step annotations in `.agents/product-context.md`.

---

## Troubleshooting

| Error / Symptom | Probable Cause | Actionable Solution |
| :--- | :--- | :--- |
| `MISSING_TELEMETRY` | Required funnel event not invoked in route | Instrument `onboarding_started`, `onboarding_step_completed`, `setup_completed`, or `aha_moment_reached` in component |
| `DEAD_END_FLOW` | Onboarding screen lacks outbound navigation | Add an active continue/submit CTA button allowing forward user progression |
| `DEAD_END_EMPTY_STATE` | Empty state view lacks primary action button | Add an active Primary CTA button (e.g., "Create First Project") or sample template loader |
| `CONTEXT_ERROR` | `.agents/product-context.md` missing required sections | Add required ICP, JTBD, and Aha Moment definitions using template in `.agents/product-context.md` |

---

## Tooling & Reference Architecture

Consult the comprehensive reference guides bundled with this skill:

- **`references/frameworks-rubric.md`**: Concrete scoring matrices for Reforge Growth Loops, Jobs-to-be-Done (Functional/Emotional/Social), Teresa Torres's Opportunity Solution Trees (OST), BJ Fogg's Behavior Model ($B=MAP$), and Nielsen's 10 Usability Heuristics.
- **`references/telemetry-taxonomy.md`**: Complete onboarding event specifications, JSON schemas, PII scrubbing rules, and funnel conversion equations.
- **`scripts/check_funnel_events.py`**: Pure Python standard library CLI tool to scan any project for onboarding routes, empty states, and telemetry instrumentation. Run with `--help` for full options.
- **`.agents/product-context.md`**: Template for integrating product business context, ICP, JTBD, and conversion targets into automated agent workflows.
