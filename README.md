# requirements-kit

A Claude Code plugin that helps product teams discover, sharpen, and package requirements as repo-native feature artifacts.

Designed for BA/PO-style work: feature discovery, feature overview maintenance, story drafting and critique, acceptance criteria writing, story decomposition, shared design-reference management, story design-prompt generation, and spec-kit prompt extraction.

## Installation

Install from a local path or a GitHub marketplace:

```bash
# From local clone
claude plugin install /path/to/requirements-kit

# Or add as a marketplace source and install
claude plugin marketplace add <marketplace-url>
claude plugin install requirements-kit
```

## What the plugin provides

### Skill: requirements-kit

Auto-triggers when you ask about creating requirements, feature packages, story drafting, discovery sessions, or any structured requirements work. Supports four operating modes:

1. **Interactive discovery** (`/discover`) — guided 7-phase BA session
2. **Story drafting / review** (`/draft-story`, `/review-story`) — write, critique, or assess story readiness
3. **Design prompt generation** (`/design-prompt`) — create AI design prompts from stories + shared design context
4. **Spec-kit extraction** (`/spec-kit`) — derive specify and plan prompts from completed stories

### Commands

| Command | Purpose |
|:---|:---|
| `/discover [brief]` | Start a guided 7-phase feature discovery session |
| `/draft-story [notes-or-path]` | Draft a story from notes, brief, or raw requirements |
| `/review-story <path>` | Critique and assess readiness of a story file |
| `/design-prompt <path>` | Generate an AI design prompt from a completed story |
| `/spec-kit <path>` | Extract specify and plan prompts from a completed story |
| `/validate-story <path>` | Run structural validation on a story file |
| `/validate-feature <path>` | Run structural validation on a feature package |

### Hooks

A PostToolUse hook reminds you to run validators after writing story or feature files to `requirements/`.

### Validators

Two Python scripts enforce structural quality:

- `validate_story.py` — checks section presence (1-13), ALT/ERR parity, TBD hygiene, vague language, NFR coverage
- `validate_feature_artifacts.py` — checks required files, story registry consistency, context block mirroring, link resolution

**Requires:** Python 3.9+

```bash
python scripts/validate_story.py requirements/feature-001/story-001/story-001-full-details.md
python scripts/validate_feature_artifacts.py requirements/feature-001
```

Exit codes: `0` passed, `1` warnings only, `2` blocker-level issues.

## Output model

The plugin produces a repo-native requirements tree under `requirements/`:

```text
requirements/
└── feature-001/
    ├── feature-001-overview.md
    ├── feature-001-design-reference.md
    ├── feature-001-resources/
    │   ├── diagrams.md
    │   ├── feedback-notes.md
    │   └── change-requests.md
    └── story-001/
        ├── story-001-full-details.md
        ├── story-001-design-prompt.md
        ├── story-001-spec-specify-prompt.md
        └── story-001-spec-plan.md
```

## Example pack

Example content under `skills/requirements-kit/references/examples/` calibrates quality and validator behavior:

- `feature-001/` — good reference package with shared feature artifacts and two stories
- `feature-002/` — intentionally broken so validator failures are easy to inspect

## Repository layout

```text
.
├── .claude-plugin/
│   └── plugin.json
├── commands/
│   ├── discover.md
│   ├── draft-story.md
│   ├── review-story.md
│   ├── design-prompt.md
│   ├── spec-kit.md
│   ├── validate-story.md
│   └── validate-feature.md
├── hooks/
│   └── hooks.json
├── scripts/
│   ├── validate_story.py
│   └── validate_feature_artifacts.py
├── skills/
│   └── requirements-kit/
│       ├── SKILL.md
│       └── references/
├── LICENSE
└── README.md
```
