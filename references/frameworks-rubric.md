# Onboarding Excellence: Frameworks & Scoring Rubrics

This reference manual provides concrete operational guidelines, diagnostic criteria, and mathematical scoring rubrics across the five foundational behavioral and product design methodologies utilized by the `onboarding-excellence` skill:

1. **Reforge Growth Loops & Activation Sequences** ($Setup \rightarrow Aha \rightarrow Habit$)
2. **Jobs-to-be-Done (JTBD) & Forces of Progress**
3. **Teresa Torres's Opportunity Solution Trees (OST)**
4. **BJ Fogg's Behavior Model** ($B = MAP$)
5. **Nielsen's 10 Usability Heuristics** (Onboarding Specialization)

---

## 1. Reforge Growth Loops: The Activation Sequence

In modern growth architecture, onboarding is not an arbitrary checklist—it is the deterministic pipeline that converts top-of-funnel acquisition into recurring retention loops.

$$\text{Activation Loop} = \text{Setup} \longrightarrow \text{Aha Moment} \longrightarrow \text{Habit Formation}$$

```
┌────────────────────────┐      ┌────────────────────────┐      ┌────────────────────────┐
│      SETUP STAGE       │ ───▶ │   AHA MOMENT STAGE     │ ───▶ │  HABIT FORMATION LOOP  │
│ Minimum viable config  │      │ First emotional value  │      │ Trigger-Action-Reward  │
└────────────────────────┘      └────────────────────────┘      └────────────────────────┘
```

### 1.1 Setup Stage Rubric
The Setup Stage comprises the minimum technical, organizational, or configuration actions required before a user can realistically experience product value.

| Score | Rating | Operational Definition |
| :---: | :--- | :--- |
| **5** | **Exemplary** | $\le 2$ single-click inputs; zero jargon; auto-generated workspace; zero third-party blockers; deferred billing and deferred email verification; state saved client-side. |
| **4** | **Strong** | 3 inputs; clear progress indicator; immediate inline validation; optional skip options for secondary configurations. |
| **3** | **Acceptable** | 4–5 inputs; reasonable defaults provided; minor manual typing required; no blocking email verification. |
| **2** | **Deficient** | 6+ inputs; mandatory team invites before entering product; manual verification required; no progress indicator. |
| **1** | **Broken** | Upfront paywall or credit card requirement without sandbox; mandatory email activation link before UI access; state lost on back navigation. |

### 1.2 Aha Moment Rubric
The Aha Moment is the pivotal point in time where the user first experiences the core utility and emotional payoff of the product.

| Score | Rating | Operational Definition |
| :---: | :--- | :--- |
| **5** | **Exemplary** | Reached in $<60$ seconds; pre-populated sandbox or 1-click starter template; immediate feedback loop; user actively executes primary value action. |
| **4** | **Strong** | Reached in $<180$ seconds; guided interactive tooltip or spotlight on primary action; immediate visual confirmation of output. |
| **3** | **Acceptable** | Reached in 3–5 minutes; requires user to supply small amount of data; step-by-step assistant provided. |
| **2** | **Deficient** | Reached in 5–15 minutes; user dropped onto empty screen with no sample data; manual configuration instructions required. |
| **1** | **Broken** | Requires manual enterprise provisioning, batch data processing, or waiting for external API sync with no interim feedback. |

### 1.3 Habit Formation Loop
The Habit Loop locks in initial activation by establishing an internal or external trigger that draws the user back for repeated engagement.

#### Activation Lifecycle Transition Matrix
| Funnel Phase | Entry Trigger | Primary User Action | Exit Criteria | Primary Telemetry Event | Target SLA / Metric |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Setup** | Account created / SSO complete | Configure workspace name / primary role | Workspace initialized & loaded | `setup_completed` | $< 90$s / $> 80\%$ completion |
| **Aha** | Workspace ready | Execute first core job (run query, publish doc) | Value realized / output visible | `aha_moment_reached` | $< 180$s / $> 60\%$ completion |
| **Habit** | Aha moment reached | Save artifact, invite collaborator, schedule alert | Re-engaged within 72 hours | `habit_milestone_reached` | 3+ sessions in Week 1 |

---

## 2. Jobs-to-be-Done (JTBD) Framework

Users do not buy software; they "hire" a product to make progress in a specific life or operational circumstance.

### 2.1 The Three Dimensions of Customer Need
1. **Functional Job**: The practical, objective task or transformation (e.g., *"Convert raw CSV logs into an interactive customer churn dashboard"*).
2. **Emotional Job**: How the user needs to feel during and after the task (e.g., *"Feel confident that my calculations are accurate and relief that I didn't spend the weekend in Excel"*).
3. **Social Job**: How the user wants to be perceived by peers, superiors, or clients (e.g., *"Be recognized by leadership as data-driven, proactive, and technically capable"*).

### 2.2 The Job Story Syntax
Every onboarding journey must be validated against an explicit Job Story:

> **When** [Specific Situation/Trigger],  
> **I want to** [Core Action/Capability],  
> **So I can** [Desired Progress/Outcome].

*Example*:
> **When** our staging deployment fails right before a critical investor demo,  
> **I want to** immediately pinpoint the anomalous query latency without searching through multi-gigabyte server logs,  
> **So I can** resolve the bottleneck in under 5 minutes and preserve our team's engineering credibility.

### 2.3 The Forces of Progress Equation
Onboarding succeeds only when the motivating forces overcome the resisting forces:

`Forces of Progress: (Push of Current Pain + Pull of New Solution) > (Anxiety of the Unknown + Habit of the Status Quo)`

```
          MOTIVATING FORCES                       RESISTING FORCES
    ┌───────────────────────────┐           ┌───────────────────────────┐
    │  PUSH OF PRESENT PAIN     │           │   ANXIETY OF THE NEW      │
    │  - Slow, manual workflows │           │   - Will this break prod? │
    │  - Frustrated stakeholders│           │   - Will I look foolish?  │
    └───────────────────────────┘           └───────────────────────────┘
                  +                                       +
    ┌───────────────────────────┐           ┌───────────────────────────┐
    │   PULL OF NEW PROMISE     │     VS    │  HABIT OF THE PRESENT     │
    │  - Instant automated graph│           │   - "We already use Excel"│
    │  - Modern developer UX    │           │   - Muscle memory inertia │
    └───────────────────────────┘           └───────────────────────────┘
```

- **Onboarding Interventions for Anxiety**: Reversible actions ("Sandbox mode"), security assurances ("SOC2 compliant"), instant undo, and zero credit-card requirements.
- **Onboarding Interventions for Habit**: Direct import from familiar formats (e.g., "Import from Notion/CSV"), familiar keyboard shortcuts, and zero-learning-curve defaults.

---

## 3. Teresa Torres's Opportunity Solution Trees (OST)

To prevent teams from jumping to superficial onboarding gimmicks (such as flashy tooltip tours), use the Opportunity Solution Tree hierarchy to anchor every redesign in verified customer problems.

```
                      [ DESIRED OUTCOME ]
                 Increase Day-7 Activation to 50%
                               │
       ┌───────────────────────┴───────────────────────┐
       ▼                                               ▼
[ OPPORTUNITY 1 ]                               [ OPPORTUNITY 2 ]
Users abandon during setup                     Users don't understand dashboard
because manual config is tedious               because it is empty upon entry
       │                                               │
 ┌─────┴─────┐                                   ┌─────┴─────┐
 ▼           ▼                                   ▼           ▼
[SOL 1A]   [SOL 1B]                            [SOL 2A]    [SOL 2B]
1-click    Auto-detect                         Interactive High-converting
template   repo settings                       sample data empty state CTA
```

### 3.1 Four-Part Assumption Testing Matrix
Prior to writing code for any onboarding redesign solution, score the underlying assumptions:

| Assumption Domain | Diagnostic Question | Validation Method | Risk Threshold |
| :--- | :--- | :--- | :--- |
| **Desirability** | Do users actually want this starter template, or do they prefer starting blank? | Click-through on role picker card; exit survey poll. | Drop-off $> 30\%$ indicates mismatch. |
| **Usability** | Can a first-time user execute the primary action without reading documentation? | Unmoderated usability test; time on task telemetry. | $> 120$s or misclicks $> 2$ indicates flaw. |
| **Feasibility** | Can we provision sample sandbox environments in $< 200$ms without API lag? | Backend latency profiling and load testing. | Latency $> 1000$ms ruins immediate Aha payoff. |
| **Viability** | Does providing instant sandbox access expose resources to abuse or violate billing? | Rate limiting, bot detection, and cost-per-onboard audit. | Abuse rate must remain $< 0.1\%$. |

---

## 4. BJ Fogg's Behavior Model ($B = MAP$)

The Fogg Behavior Model dictates that target behavior ($B$) occurs when **Motivation ($M$)**, **Ability ($A$)**, and a **Prompt ($P$)** occur simultaneously at or above the Action Line.

$$B = M \times A \times P$$

```
High ▲                   / (Action Line)
     │                  /  
     │    Target       /   
M    │    Behavior    /    Prompts succeed
O    │    Happens    /     above line
T    │              / 
I    │             /       Prompts fail
V    │            /        below line
A    │           /
T    │          /
I    │         /
O    │        /
N    │       /
Low  ▼──────/───────────────────────────────▶
    Hard to Do            Easy to Do (High)
                   ABILITY
```

### 4.1 The 6 Elements of Simplicity (Ability)
To increase Ability during onboarding, you must reduce friction across all six simplicity dimensions:

1. **Time**: How much wall-clock time does this step demand?
2. **Money**: Does this step demand financial commitments or credit card input?
3. **Physical Effort**: How many clicks, scrolls, keystrokes, or page switches are required?
4. **Brain Cycles (Mental Effort)**: How much cognitive energy, decision-making, or jargon comprehension is required?
5. **Social Deviance**: Does this step force the user to violate social norms (e.g., spamming colleagues' inboxes with invites)?
6. **Non-Routine**: Does this step force the user to adopt unfamiliar gestures, bizarre UI patterns, or non-standard hotkeys?

### 4.2 Fogg Ability Friction Scoring Matrix
Audit each screen or step in the onboarding funnel using the 1–5 simplicity scale:

| Simplicity Dimension | 1 (Extreme Friction) | 3 (Moderate Friction) | 5 (Effortless Simplicity) |
| :--- | :--- | :--- | :--- |
| **Time** | $> 10$ minutes | 2–5 minutes | $< 30$ seconds |
| **Money** | Mandatory payment info required | Paid tier with free trial card | Completely free / no card required |
| **Physical Effort** | $\ge 8$ form fields, multi-page | 3–4 form fields, single page | 1 click / SSO / smart default |
| **Brain Cycles** | Unexplained technical parameters | Contextual tooltips provided | Self-evident visual cards |
| **Social Deviance** | Mandatory team invites to proceed | Optional team invites | Single-player utility first |
| **Non-Routine** | Custom proprietary navigation | Standard web form controls | Standard patterns (Tab, Enter, Next) |

**Friction Score Calculation**:
$$\text{Simplicity Index} = \sum_{i=1}^{6} \text{Dimension Score}_i \quad (\text{Range: } 6 \text{ to } 30)$$
- **Score 25–30**: **Frictionless**. High probability of conversion.
- **Score 18–24**: **Moderate Friction**. Monitor drop-off telemetry.
- **Score < 18**: **Severe Friction**. High risk of immediate funnel abandonment.

### 4.3 Prompt Taxonomy
Prompts must be precisely matched to the user's behavioral state:
- **Facilitator**: Deploy when Motivation is High, but Ability is Low. (e.g., *"Click here to populate this workspace with pre-built customer data"*).
- **Spark**: Deploy when Ability is High, but Motivation is Low. (e.g., *"See how your latency drops by 40% with one query"*).
- **Signal**: Deploy when both Motivation and Ability are High. (e.g., A subtle status pulse or gentle progress indicator).

---

## 5. Nielsen's 10 Usability Heuristics (Onboarding Edition)

Jakob Nielsen's 10 Heuristics specialized for first-run experiences and wizard flows:

### 5.1 Severity Rating Scale
- **0 - No Issue**: Follows recognized ergonomic conventions.
- **1 - Cosmetic Issue**: Visual misalignment, minor typo, or subtle spacing discrepancy.
- **2 - Minor Usability Issue**: Causes slight hesitation or momentary confusion, but user recovers independently.
- **3 - Major Usability Issue**: Substantial cognitive friction or user disorientation; causes $>15\%$ drop-off.
- **4 - Usability Catastrophe**: Completely traps user, destroys entered data, or halts progression entirely.

### 5.2 Heuristic Diagnostic Criteria

#### 1. Visibility of System Status
- **Standard**: The system should always keep users informed about what is going on, through appropriate feedback within reasonable time.
- **Onboarding Requirements**:
  - Distinct progress indicator (e.g., "Step 2 of 4: Workspace Setup").
  - Deterministic loaders with explanatory copy (e.g., "Configuring data pipeline... 4s").
  - Instant visual confirmation when inputs are validated.

#### 2. Match Between System and Real World
- **Standard**: Speak the users' language with words, phrases, and concepts familiar to the user, rather than system-oriented terms.
- **Onboarding Requirements**:
  - Avoid internal technical jargon (use "Project Name" instead of "Namespace Partition Key").
  - Organize role selection around actual job titles (e.g., "Frontend Developer", "Product Manager", "Agency Founder").

#### 3. User Control and Freedom
- **Standard**: Users often perform actions by mistake and need a clearly marked "emergency exit" to leave the unwanted state.
- **Onboarding Requirements**:
  - Every step must support "Back" without erasing previously filled fields.
  - Non-essential steps must provide an explicit "Skip for now" link.
  - Support easy cancellation or exit without locking account access.

#### 4. Consistency and Standards
- **Standard**: Users should not have to wonder whether different words, situations, or actions mean the same thing.
- **Onboarding Requirements**:
  - Standard button positioning (Primary CTA bottom-right or centered; Secondary/Back bottom-left).
  - Consistent terminology throughout all screens (do not interchange "Project", "Workspace", and "Environment").

#### 5. Error Prevention
- **Standard**: A careful design that prevents a problem from occurring in the first place is better than good error messages.
- **Onboarding Requirements**:
  - Client-side input masking (e.g., phone numbers, domain slugs).
  - Real-time inline availability check (e.g., workspace URL availability).
  - Sensible defaults selected to minimize manual choices.

#### 6. Recognition Rather than Recall
- **Standard**: Minimize the user's memory load by making elements, actions, and options visible.
- **Onboarding Requirements**:
  - Use visual selector cards with icons for use-case selection instead of open text fields.
  - Present pre-defined templates rather than asking users to define schema from scratch.

#### 7. Flexibility and Efficiency of Use
- **Standard**: Accelerators — unseen by the novice user — may often speed up the interaction for the expert user.
- **Onboarding Requirements**:
  - Provide "Quick Start / Express Setup" for power users and "Guided Walkthrough" for first-timers.
  - Support keyboard navigation (`Enter` to advance, `Esc` to close modals).

#### 8. Aesthetic and Minimalist Design
- **Standard**: Interfaces should not contain information that is irrelevant or rarely needed.
- **Onboarding Requirements**:
  - Strip global navigation headers, footer links, and marketing promotions during onboarding.
  - Keep each screen focused on a single decision or input cluster.

#### 9. Help Users Recognize, Diagnose, and Recover from Errors
- **Standard**: Error messages should be expressed in plain language, precisely indicate the problem, and constructively suggest a solution.
- **Onboarding Requirements**:
  - Place inline error messages directly underneath the invalid input.
  - Retain all valid user input; never clear password or form fields upon error.
  - Offer constructive fixes (e.g., *"Workspace name already taken. Try 'acme-dev' or 'acme-hq'"*).

#### 10. Help and Documentation
- **Standard**: Even though it is better if the system can be used without documentation, it may be necessary to provide help.
- **Onboarding Requirements**:
  - Contextual help tooltips accessible via hover or focus without obscuring input fields.
  - Non-intrusive collapsible checklist ("3 steps remaining to launch") pinned to dashboard.
