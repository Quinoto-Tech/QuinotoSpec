# Examples

Three reference projects. Only `python-fastapi` is a **playground**: it comes with the complete
`.quinoto-spec/` (8-file discovery, proposal, stories, tasks, and changelog). The other two show
what the stack looks like, without a generated pipeline.

| Example | Stack | `.quinoto-spec/` | What it's for |
|---------|-------|------------------|----------------|
| [`python-fastapi`](python-fastapi/README.md) | Python 3.11+ · FastAPI · pytest | **Complete** | Playground: see the real pipeline and try `@quinotospec.help` |
| [`node-express`](node-express/README.md) | Node.js · Express | No | Stack reference for JS/TS projects |
| [`rust-axum`](rust-axum/README.md) | Rust · Axum | No | Stack reference for Rust projects |

## Start with the playground

```bash
cd python-fastapi
pip install -r requirements.txt
pytest -v
uvicorn app.main:app --reload
```

Then read, in this order:

1. `.quinoto-spec/discovery/01-stack-profile.md` — what context is generated
2. `.quinoto-spec/proposals/users-api/proposal.md` — how scope is defined
3. `.quinoto-spec/changelog/` — how the delivery is recorded

Full details in the [playground README](python-fastapi/README.md).

## Use an example as a base for your project

```bash
cp -r examples/python-fastapi ../my-project
cd ../my-project
rm -rf .quinoto-spec      # optional: you want your own pipeline, not the demo's
@quinotospec.discovery
```

Examples are packaged with the release (`scripts/package-release.sh`), so they serve as an offline reference.
