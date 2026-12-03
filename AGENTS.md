# AGENTS.md

## Project

Static Pelican blog for <https://stefanjenkner.github.io>. Content lives in `content/`, the theme is the `themes/avocet` submodule, and `.github/workflows/github-pages.yml` builds and deploys `output/`.

## Build

```sh
pip install -r requirements.txt
pelican -v
```

Pin `requirements.txt` to the Pelican release in use; Pelican drives transitive dependencies, so do not bump them independently.

## Writing style

- Start with the problem or purpose in one or two sentences; skip preamble.
- Use short paragraphs, plain words, and a practical first-person voice: "I" for choices, "you" for instructions.
- Use a short heading, code block, and only essential explanation for procedures.
- Link sources inline and close with "Further information" or a caveat; prefer concrete commands over exhaustive option lists.

## Vale

Vale lints `content/**/*.md` only, via pre-commit and CI. Config is `.vale.ini`; styles and vocabulary are in `.github/styles/`. `MinAlertLevel = suggestion`, so all alerts count.

- Run `pre-commit run --all-files` or `vale content/`.
- Add new technical terms to `.github/styles/config/vocabularies/Blog/accept.txt` in the same commit. Entries are case-sensitive regexes (`[Ii]nitrd` for both cases).
- Pre-commit stashes unstaged files: stage the post and vocabulary change together.
- Do not bypass the hook with `--no-verify`; fix the alert or extend the vocabulary.

## Commits

Use semantic messages: short summary, bullet-point details.
