# Contributing to onboarding-excellence

We welcome community contributions to **`onboarding-excellence`**! This repository is built on substance, behavioral product psychology, deterministic verification, and the **Open Agent Skills Standard**.

---

## The 5 Pillars of the Open Agent Skills Standard

All skills and contributions must satisfy these 5 core requirements:

1. **Valid YAML Frontmatter (`SKILL.md`):**
   - Must include `name` (lowercase kebab-case) and `description` (>= 20 characters, specific triggers and scope).
   - Must include `metadata.author` and `metadata.tags`.

2. **Strict Line Limit (< 500 lines):**
   - Keep `SKILL.md` concise (target: 120–280 lines) for fast discovery and low token overhead.
   - Move detailed rubrics, checklists, and schemas into `references/*.md` for progressive disclosure on demand.

3. **Deterministic Verification Scripts (`scripts/`):**
   - Every skill must include at least one automated helper or validation script.
   - Scripts **must strictly rely on Python 3 standard library** (zero external pip dependencies) to ensure immediate execution in any environment.
   - Deterministic exit codes:
     - `0`: Clean / PASS
     - `1`: Validation findings / smells detected
     - `2`: CLI usage / path error

4. **Zero-Hype Copy Policy:**
   - No marketing buzzwords (`revolutionary`, `game-changer`, `10x`, `supercharge`, `mind-blowing`, `magic`, etc.).
   - No star-begging phrases ("please star", "help us reach 1,000 stars", etc.).
   - Document concrete failure modes, measurable before/after metrics, and honest limitations.

5. **60-Second Install Contract:**
   - Document single-command copy-paste installation for major harnesses: Google Antigravity, Claude Code, Gemini CLI, Cursor, Windsurf, and Codex.

---

## Development Workflow

### 1. Prerequisites
- Python 3.9+ (no `pip install` required)
- Git 2.20+

### 2. Local Verification Gate
Before submitting any pull request or commit, run the test suite and repository checks:

```bash
# Run unit test suite:
python3 -m unittest discover -s tests

# Run funnel scanner against compliant fixture:
python3 scripts/check_funnel_events.py \
  --project-dir tests/fixtures/compliant_project \
  --context-file tests/fixtures/compliant_project/.agents/product-context.md \
  --strict

# Run SkillEvaluator quality check (if installed):
skillevaluator quality-check .
```

Ensure all tests pass with code `0`.

### 3. Repository Structure Conventions
```text
onboarding-excellence/
├── SKILL.md              # Core instructions (<500 lines, YAML frontmatter)
├── scripts/              # Zero-dependency Python 3 stdlib verification tools
│   └── check_funnel_events.py
├── references/           # In-depth rubrics loaded on demand
│   ├── frameworks-rubric.md
│   └── telemetry-taxonomy.md
├── tests/                # Automated unit tests and test fixtures
│   ├── test_check_funnel_events.py
│   └── fixtures/
├── .agents/              # Repo-level context contract
│   ├── product-context.md
│   └── skill-spec.md
├── CONTRIBUTING.md       # Contribution guidelines
└── README.md             # Top-fold value prop, visual proof, 1-line install
```

### 4. Git Commit Guidelines
Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:
- `feat:` New onboarding audit rule, telemetry check, or capability
- `fix:` Bug fix in scripts, templates, or instructions
- `docs:` Documentation improvements or reference guides
- `chore:` Maintenance, repository hygiene, or packaging updates
- `refactor:` Code restructuring without behavioral change

### 5. Pull Request Checklist
- [ ] `SKILL.md` has valid frontmatter and is under 500 lines.
- [ ] Helper scripts run on Python stdlib with zero external dependencies.
- [ ] `python -m unittest discover -s tests` passes with exit code `0`.
- [ ] No marketing buzzwords or star-begging added.
- [ ] Documentation updated to reflect changes.
