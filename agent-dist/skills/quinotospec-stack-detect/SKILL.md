---
name: quinotospec-stack-detect
description: Identifies the project's technology stack (language, frameworks, test runners, etc.) by analyzing key configuration files.
---

# Quinotospec Stack Detect

This skill enables the agent to automatically identify the technologies used in the project.

## Analysis Instructions

To detect the tech stack, search for and analyze the following files in the project root:

### 1. Main Languages and Frameworks
- **JavaScript/TypeScript**: `package.json` (Look in `dependencies` and `devDependencies`).
- **Python**: `requirements.txt`, `pyproject.toml`, `Pipfile`, `setup.py`.
- **Go**: `go.mod`.
- **Rust**: `Cargo.toml`.
- **PHP**: `composer.json`.
- **Java/Kotlin**: `pom.xml`, `build.gradle`.
- **Ruby**: `Gemfile`.
- **Empty project / no markers**: If the directory does not contain any of the above configuration files or source code, classify the state as empty project (`empty-project`) and delegate to `/quinotospec.init` to offer an interactive scaffold.

### 2. Testing Frameworks
- **Python**: `pytest`, `unittest`, `tox`.
- **JavaScript**: `jest`, `vitest`, `mocha`, `cypress`, `playwright`.
- **Go**: `testing` (standard).

### 3. DevOps and CI/CD Tools
- **Docker**: `Dockerfile`, `docker-compose.yml`.
- **GitHub Actions**: `.github/workflows/`.
- **Husky/Lint-staged**: Configurations in `package.json`.

## Expected Output Format

Generate a summary in Markdown format (will be saved to `.quinoto-spec/discovery/01-stack-profile.md`) with the following structure:

```markdown
# 🛠️ Stack Profile: [Project Name]

**Discovery Date:** YYYY-MM-DD

## 🏗️ Core Technologies
- **Language:** [e.g. Python 3.10+]
- **Primary Framework:** [e.g. Django 4.2]
- **Package Manager:** [e.g. pipenv]

## 🧪 Quality & Testing
- **Test Runner:** [e.g. Pytest]
- **Linter/Formatter:** [e.g. Black, Flake8]

## 🚢 Infrastructure & DevOps
- **Containerization:** [e.g. Docker]
- **CI/CD:** [e.g. GitHub Actions]

## 📝 Coding Standards (Detected)
- [E.g.: "Uses Service Layer", "Hexagonal Architecture", "Strict Typing"]
```

## Detection Example

If a `package.json` is found with `"next": "14.x"` and `"vitest": "1.x"`, the profile should reflect:
- Core: Next.js (React)
- Testing: Vitest
