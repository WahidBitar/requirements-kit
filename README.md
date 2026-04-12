# requirements-kit

`requirements-kit` is a reusable Codex skill package for turning rough product inputs into structured, repo-native requirements artifacts.

It is designed for BA/PO-style work: feature discovery, feature overview maintenance, broad-brief decomposition into distinct features, story drafting and critique, acceptance criteria writing, story decomposition, shared design-reference management, story design-prompt generation, and spec-kit prompt extraction.

## What the project contains

This repository packages the skill under [`src/`](./src):

- `SKILL.md` defines the skill behavior, operating modes, file conventions, and quality rules.
- `agents/openai.yaml` provides Codex-facing skill metadata.
- `references/` contains templates, workflow guides, and example feature packages.
- `scripts/` contains validators for story quality and feature-package integrity.
- `assets/` contains supporting visual assets for the skill package.

The intended output model is a repo-native requirements tree under `requirements/`, organized by feature and story. The skill should first decide whether the input represents one feature or several, then create a separate feature package for each coherent outcome area instead of collapsing everything into one oversized feature.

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

## What the skill is for

Use this kit when you want Codex to help with requirements work such as:

- running structured feature discovery
- splitting a broad initiative or brief into distinct feature packages
- creating or updating a feature overview
- splitting a feature into deliverable stories
- drafting or reviewing full story details
- writing measurable acceptance criteria
- maintaining feature-level design references and feedback logs
- generating story-level AI design prompts
- extracting `specify` and `plan` prompts from completed stories

The skill is intentionally strict about unknowns. Instead of inventing missing rules, it flags them as `⚠️ TBD` and pushes for concrete, testable requirements.

## Working modes

The skill supports four main modes:

1. `Interactive discovery` for guided feature discovery sessions.
2. `Story drafting / review` for writing, rewriting, critiquing, or assessing story readiness.
3. `Design prompt generation` for creating story-level prompts from requirements plus shared design context.
4. `Spec-kit extraction` for deriving `specify` and `plan` prompts from completed story details.

## Example pack

The example content under [`src/references/examples/`](./src/references/examples/) is included to calibrate quality and validator behavior:

- `feature-001/` is a good reference package with shared feature artifacts and multiple stories.
- `feature-002/` is intentionally broken so validator failures are easy to inspect.

These examples are meant to show structure, linking, and quality expectations. They are not product requirements to copy blindly.

## Validation

Two validator scripts are included:

- [`src/scripts/validate_story.py`](./src/scripts/validate_story.py) checks story completeness and quality signals such as section coverage, ALT/ERR parity, vague language, non-goals, and NFR coverage.
- [`src/scripts/validate_feature_artifacts.py`](./src/scripts/validate_feature_artifacts.py) checks feature-package integrity such as required files, story registry consistency, mirrored context blocks, and relative links.

Example commands:

```bash
python src/scripts/validate_story.py src/references/examples/feature-001/story-001/story-001-full-details.md
python src/scripts/validate_feature_artifacts.py src/references/examples/feature-001
python src/scripts/validate_feature_artifacts.py src/references/examples/feature-002
```

Exit codes are:

- `0` passed
- `1` warnings only
- `2` blocker-level issues found

## Using the package

To use this as a Codex skill, install the contents of [`src/`](./src) as the skill package root so that `SKILL.md` is at the top level of the installed skill folder, for example:

```text
~/.codex/skills/requirements-kit/
├── SKILL.md
├── agents/
├── assets/
├── references/
└── scripts/
```

The package is now oriented around Codex repo workflows: inspect the workspace first, update requirement artifacts on disk, and use the bundled validators before treating a feature package as ready.

For local development:

1. Edit the skill files under `src/`.
2. Use the reference examples to sanity-check structure and writing quality.
3. Run the validators against real or example requirements packages before publishing.

## Repository layout

```text
.
├── LICENSE
├── README.md
└── src/
    ├── SKILL.md
    ├── agents/
    ├── assets/
    ├── references/
    └── scripts/
```
