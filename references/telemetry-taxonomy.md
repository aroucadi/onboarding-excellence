# Onboarding Excellence: Telemetry Taxonomy & Data Contracts

This reference manual specifies the standard telemetry event contract, schema specifications, lifecycle state machine, data privacy/PII scrubbing rules, and analytical equations required for onboarding instrumentation.

---

## 1. Onboarding Lifecycle State Machine

The standard onboarding telemetry state machine governs user transitions from acquisition through activation and habit retention:

```
                      [ User Signup / First Route Visit ]
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │      onboarding_started       │
                       └───────────────────────────────┘
                                       │
                ┌──────────────────────┴──────────────────────┐
                ▼                                             ▼
┌──────────────────────────────┐              ┌──────────────────────────────┐
│  onboarding_step_completed   │              │   onboarding_step_skipped    │
│  (step_index: 1, 2, ...)     │              │   (optional steps only)      │
└──────────────────────────────┘              └──────────────────────────────┘
                │                                             │
                └──────────────────────┬──────────────────────┘
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │        setup_completed        │
                       └───────────────────────────────┘
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │      aha_moment_reached       │
                       └───────────────────────────────┘
                                       │
                         [ Habit Formation Retained ]

================================================================================
                    EXCEPTION / EXIT TRANSITION (ANY STATE)
================================================================================
  [ User closes tab / navigates away / clicks dismiss / triggers error ]
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │     onboarding_abandoned      │
                       └───────────────────────────────┘
```

---

## 2. Global Context Properties

Every event payload dispatched by client SDKs (Segment, PostHog, Mixpanel, Amplitude, or custom logger) MUST include these immutable envelope properties:

| Property Key | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `user_id` | `string` | Anonymized user identifier (UUID or salted hash). | `"usr_9f82a1b4-c3de-4f5a"` |
| `session_id` | `string` | Ephemeral session UUID regenerated per browser session. | `"ses_77b312ea-8821-41fa"` |
| `timestamp_iso` | `string` | ISO 8601 UTC timestamp with second precision. | `"2026-11-28T18:25:00Z"` |
| `flow_id` | `string` | Unique identifier of the onboarding variant or experiment. | `"dev_quickstart_v2"` |
| `flow_version` | `string` | Semantic version string of the onboarding code flow. | `"2.1.0"` |
| `platform` | `string` | Execution environment (`web`, `ios`, `android`, `desktop`). | `"web"` |
| `app_version` | `string` | Host application release version. | `"v1.4.2"` |
| `icp_segment` | `string` | User persona or self-selected use-case tier (if identified). | `"fullstack_lead"` |

---

## 3. Standard Core Event Specifications

### 3.1 Event 1: `onboarding_started`
- **Trigger**: Fired when the user first enters the onboarding journey (first page load of `/onboarding`, `/welcome`, or upon completing initial signup authentication).
- **Purpose**: Establishes the denominator for all top-of-funnel onboarding metrics.
- **Specific Properties**:
  - `entry_point` (`string`): The acquisition source or CTA that launched onboarding (e.g., `"marketing_hero_cta"`, `"invite_link"`, `"github_marketplace"`).
  - `referrer` (`string`, optional): External referring URL domain.
  - `is_new_user` (`boolean`): `true` for first-time account creation; `false` if re-entering onboarding.

#### Payload Schema & JSON Example:
```json
{
  "event": "onboarding_started",
  "properties": {
    "user_id": "usr_9f82a1b4-c3de-4f5a",
    "session_id": "ses_77b312ea-8821-41fa",
    "timestamp_iso": "2026-11-28T18:25:00Z",
    "flow_id": "dev_quickstart_v2",
    "flow_version": "2.1.0",
    "platform": "web",
    "app_version": "v1.4.2",
    "entry_point": "marketing_hero_cta",
    "referrer": "https://github.com",
    "is_new_user": true
  }
}
```

---

### 3.2 Event 2: `onboarding_step_completed`
- **Trigger**: Fired immediately upon successful completion and forward progression from an individual wizard step or onboarding card.
- **Purpose**: Measures step-by-step conversion, cognitive load, and locates precise drop-off points.
- **Specific Properties**:
  - `step_index` (`integer`): 1-based sequential step number.
  - `step_name` (`string`): Machine-readable identifier of the step (e.g., `"role_selection"`, `"workspace_naming"`, `"integration_connect"`).
  - `total_steps` (`integer`): Total planned steps in this specific branch.
  - `time_spent_ms` (`integer`): Wall-clock duration spent on this specific step in milliseconds.
  - `fields_completed` (`array[string]`): Keys of input fields successfully completed.
  - `skipped_fields` (`array[string]`): Keys of optional fields left blank or skipped.

#### Payload Schema & JSON Example:
```json
{
  "event": "onboarding_step_completed",
  "properties": {
    "user_id": "usr_9f82a1b4-c3de-4f5a",
    "session_id": "ses_77b312ea-8821-41fa",
    "timestamp_iso": "2026-11-28T18:25:34Z",
    "flow_id": "dev_quickstart_v2",
    "flow_version": "2.1.0",
    "platform": "web",
    "app_version": "v1.4.2",
    "step_index": 2,
    "step_name": "workspace_naming",
    "total_steps": 4,
    "time_spent_ms": 18450,
    "fields_completed": ["workspace_name", "region_slug"],
    "skipped_fields": ["custom_domain"]
  }
}
```

---

### 3.3 Event 3: `setup_completed`
- **Trigger**: Fired when all prerequisite technical configurations, workspace generation, or mandatory profiling actions are finished and the user is ready to execute core product utility.
- **Purpose**: Marks the boundary between the *Setup Phase* and the *Aha Phase*.
- **Specific Properties**:
  - `total_duration_ms` (`integer`): Cumulative duration from `onboarding_started` to `setup_completed` in milliseconds.
  - `total_steps_completed` (`integer`): Total steps executed.
  - `total_steps_skipped` (`integer`): Total optional steps skipped.
  - `setup_type` (`string`): Method used (e.g., `"template_sandbox"`, `"manual_scratch"`, `"import_github"`).

#### Payload Schema & JSON Example:
```json
{
  "event": "setup_completed",
  "properties": {
    "user_id": "usr_9f82a1b4-c3de-4f5a",
    "session_id": "ses_77b312ea-8821-41fa",
    "timestamp_iso": "2026-11-28T18:26:12Z",
    "flow_id": "dev_quickstart_v2",
    "flow_version": "2.1.0",
    "platform": "web",
    "app_version": "v1.4.2",
    "total_duration_ms": 72000,
    "total_steps_completed": 3,
    "total_steps_skipped": 1,
    "setup_type": "template_sandbox"
  }
}
```

---

### 3.4 Event 4: `aha_moment_reached`
- **Trigger**: Fired at the exact instant the user performs their first core value-realizing action (e.g., executing first query, creating first document, sending first message).
- **Purpose**: Definitive commercial metric for first-run product activation.
- **Specific Properties**:
  - `aha_action_name` (`string`): The specific action executed (e.g., `"live_query_executed"`, `"report_exported"`, `"dashboard_published"`).
  - `time_to_aha_ms` (`integer`): Elapsed milliseconds between `onboarding_started` and this event (Time-to-Value).
  - `interaction_count` (`integer`): Total user clicks/interactions since onboarding start.
  - `used_sample_data` (`boolean`): Whether user reached Aha via pre-populated sandbox data.

#### Payload Schema & JSON Example:
```json
{
  "event": "aha_moment_reached",
  "properties": {
    "user_id": "usr_9f82a1b4-c3de-4f5a",
    "session_id": "ses_77b312ea-8821-41fa",
    "timestamp_iso": "2026-11-28T18:27:05Z",
    "flow_id": "dev_quickstart_v2",
    "flow_version": "2.1.0",
    "platform": "web",
    "app_version": "v1.4.2",
    "aha_action_name": "live_query_executed",
    "time_to_aha_ms": 125000,
    "interaction_count": 7,
    "used_sample_data": true
  }
}
```

---

### 3.5 Event 5: `onboarding_abandoned`
- **Trigger**: Fired when a user navigates away, closes the tab, clicks "Cancel/Exit", or remains inactive for $>10$ minutes before reaching the Aha moment.
- **Purpose**: Diagnoses drop-off velocity and isolates behavioral drop-off triggers.
- **Specific Properties**:
  - `last_completed_step_index` (`integer`): Index of last step completed prior to abandonment.
  - `last_completed_step_name` (`string`): Name of last step completed.
  - `abandoned_at_step_index` (`integer`): Step where the abandonment occurred.
  - `abandoned_at_step_name` (`string`): Name of screen where drop-off happened.
  - `time_spent_total_ms` (`integer`): Total milliseconds elapsed in onboarding.
  - `abandon_reason` (`string`): Categorized exit reason (`"tab_closed"`, `"explicit_dismiss"`, `"validation_error"`, `"timeout"`).
  - `error_encountered` (`string`, optional): Error message text if drop-off was triggered by system or validation failure.

#### Payload Schema & JSON Example:
```json
{
  "event": "onboarding_abandoned",
  "properties": {
    "user_id": "usr_9f82a1b4-c3de-4f5a",
    "session_id": "ses_77b312ea-8821-41fa",
    "timestamp_iso": "2026-11-28T18:28:45Z",
    "flow_id": "dev_quickstart_v2",
    "flow_version": "2.1.0",
    "platform": "web",
    "app_version": "v1.4.2",
    "last_completed_step_index": 2,
    "last_completed_step_name": "workspace_naming",
    "abandoned_at_step_index": 3,
    "abandoned_at_step_name": "database_credential_entry",
    "time_spent_total_ms": 225000,
    "abandon_reason": "explicit_dismiss",
    "error_encountered": null
  }
}
```

---

## 4. Strict Privacy & PII Scrubbing Rules

To ensure GDPR, CCPA, and enterprise security compliance, client-side telemetry instrumentation MUST adhere to these four cardinal rules:

1. **Zero Raw Text or Contact Details**:
   - 🚫 **Forbidden**: Never log raw email addresses, full names, telephone numbers, passwords, API tokens, IP addresses, credit card numbers, or proprietary user text input.
   - ✅ **Required**: Log presence indicators (e.g., `"has_custom_domain": true`) or categorical enums (e.g., `"email_domain_type": "corporate"`).
2. **Deterministic Pseudonymization**:
   - `user_id` must be an irreversible internal UUID or salted hash.
3. **Property Key Nomenclature**:
   - All event names and property keys MUST strictly follow lowercase `snake_case` (e.g., `time_to_aha_ms`, not `timeToAhaMs` or `time-to-aha`).
4. **Idempotency & Deduplication**:
   - Telemetry callers must attach a deterministic deduplication token or ensure step events trigger exactly once per forward transition.

---

## 5. Funnel Analytics Equations

Use these mathematical definitions to evaluate onboarding performance:

### 5.1 Step-to-Step Conversion Rate ($CR_{step\_n}$)
Measures transition efficiency between consecutive steps:

$$CR_{step\_n} = \frac{\text{Count}(onboarding\_step\_completed_{n})}{\text{Count}(onboarding\_step\_completed_{n-1})} \times 100\%$$

### 5.2 Cumulative Funnel Conversion Rate ($CR_{aha}$)
The definitive metric for onboarding efficacy:

$$CR_{aha} = \frac{\text{Count}(aha\_moment\_reached)}{\text{Count}(onboarding\_started)} \times 100\%$$

### 5.3 Median Time-to-Value (TTV)
The median elapsed time required for a user to reach the Aha Moment:

$$TTV = \text{Median}\Big( \text{timestamp}(aha\_moment\_reached) - \text{timestamp}(onboarding\_started) \Big)$$

### 5.4 Step Drop-off Velocity ($Drop_{step\_n}$)
Quantifies user loss at specific friction points:

$$Drop_{step\_n} = 100\% - CR_{step\_n}$$
