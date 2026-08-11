# Notes — blog.targeting.ai

Quarto blog. Every post is a rendered document; posts that show numbers
execute their code at render time and the output is frozen into the repo.

## Writing a post

```bash
uv sync
source .venv/bin/activate
mkdir -p posts/<slug> && $EDITOR posts/<slug>/index.qmd
quarto render                      # runs chunks, writes _freeze/
git add posts/<slug> _freeze && git commit && git push
```

Pushing to `main` publishes. CI renders with Quarto **1.8.27** only — no Python.
That works because `_freeze/` is committed, so **you must render locally before
pushing** or the post ships without its output.

Bumping the Quarto version means bumping it in `.github/workflows/publish.yml`
and re-rendering everything in the same commit.

## Not in this repo

Anything private. No `.env` values, no cluster internals, no client material,
no third-party personal data. This repo is public and its history is permanent.
