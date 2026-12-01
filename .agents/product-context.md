---
version: "1.0"
product_name: "VelocityApp"
product_category: "B2B SaaS Developer Tools"
target_ttv_minutes: 5
conversion_baseline_pct: 14.2
target_conversion_pct: 35.0
aha_moment_event: "aha_moment_reached"
---

# Product Onboarding & Value Delivery Context

This document defines the behavioral and business context governing first-run user experiences, onboarding funnels, and activation metrics for this repository. It is automatically consumed by the `onboarding-excellence` skill and verified by `scripts/check_funnel_events.py`.

---

## 1. Ideal Customer Profile (ICP)
- **Primary Persona**: Senior Full-Stack Engineer / Tech Lead / Platform Architect
- **Team Size / Archetype**: High-growth engineering teams (10–150 engineers)
- **Technical Competency Tier**: High (comfortable with CLI, APIs, and modern web frameworks)
- **Trigger Event**: Recently experienced broken onboarding funnels or high drop-off during first-run user activation in their own customer-facing apps.
- **Core Pain Points**:
  - High friction in initial developer setup (>30 minutes before first successful run).
  - Lack of visibility into where new users abandon their product.
  - Complicated multi-step modal tours that annoy engineers and get dismissed immediately.

---

## 2. Jobs-to-be-Done (JTBD)
- **Core Functional Job**:
  - **When** a new developer signs up to test our telemetry and onboarding platform,
  - **I want to** configure their initial workspace and run their first query in under 5 minutes,
  - **So I can** demonstrate immediate technical capability and secure team buy-in.
- **Secondary Job 1 (Time-to-Value)**:
  - **When** evaluating our tool against incumbents,
  - **I want to** experience a working interactive sandbox without entering credit card details or waiting for sales,
  - **So I can** verify that the product solves our specific data pipeline latency problem.
- **Secondary Job 2 (Team Expansion)**:
  - **When** the lead engineer validates the initial prototype,
  - **I want to** invite 2–3 teammates with pre-configured project templates,
  - **So I can** transition the prototype into an active team workflow seamlessly.

---

## 3. The Aha Moment & Value Delivery Threshold
- **Aha Moment Definition**: The user successfully runs their first live query and sees real-time visualized metrics on their dashboard.
- **Telemetry Event**: `aha_moment_reached`
- **Required Event Properties**:
  - `query_type`: `"live_pipeline"`
  - `execution_time_ms`: `< 500`
  - `items_processed`: `>= 1`
- **Target Time-to-Value (TTV)**: `<= 5 minutes` from account creation.
- **Leading Indicator of Habit**: User creates at least 2 saved queries within the first 48 hours of onboarding.

---

## 4. Onboarding Funnel Architecture (Reforge Growth Loop)
- **Phase 1: Minimum Friction Setup**:
  - Step 1: Account registration (social/SSO or email+pass).
  - Step 2: Name workspace & select primary data source.
  - *Anti-pattern constraint*: Never require billing, phone verification, or lengthy profile surveys before delivering value.
- **Phase 2: Aha Moment Velocity**:
  - Pre-populate workspace with high-fidelity sample data.
  - Guide the user directly to the primary query CTA.
  - Trigger `aha_moment_reached` immediately upon query completion.
- **Phase 3: Habit Formation & Retention**:
  - Prompt user to save query or invite a teammate.
  - Deliver automated contextual summary email 24 hours later showing workspace performance.

---

## 5. Metrics & Conversion Baselines
| Funnel Milestone | Current Baseline | Target Milestone | Target Maximum Drop-off |
| :--- | :--- | :--- | :--- |
| **Signup Started -> Completed** | 78.0% | 90.0% | 10.0% |
| **Signup Completed -> Setup Completed** | 42.5% | 75.0% | 25.0% |
| **Setup Completed -> Aha Moment Reached** | 33.4% | 60.0% | 40.0% |
| **Total Funnel (Signup -> Aha Moment)** | **14.2%** | **35.0%** | **65.0%** |
| **Day 7 Habit Retention Rate** | 18.0% | 38.0% | N/A |
