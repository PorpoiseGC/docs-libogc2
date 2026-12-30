# Working on the docs of libogc2

This repository has docs about [libogc2](https://github.com/extremscorner/libogc2), a library by other people. They are not its official docs. [gamecube.guide](https://gamecube.guide/libogc2/) shows them.

## Know which files are generated

| Files | Made by | To change them |
| --- | --- | --- |
| `docs/api/` | `tools/generate.mjs` | Change `written/`, `library.json` or the tool |
| `docs/releases/`, `releases.json` | `tools/releases.mjs` | Change the tool |
| `toc.yaml` | Both | Change `guides` or `groups` in `library.json` |
| The lines `Reference:` and the links to `api/` in `docs/*.md` | `tools/generate.mjs` | Run it again |
| The line "These docs describe" in `README.md` | `tools/generate.mjs` | Change `library.json` |

People write everything else: the other pages in `docs/`, the descriptions in `written/`, and the programs in `tests/`.

## Regenerate

You need Node 22 or newer, git and Docker.

| You changed | Run |
| --- | --- |
| A page, `written/`, or `guides` in `library.json` | `node tools/generate.mjs --again` |
| The version in `library.json` | `node tools/generate.mjs` |
| Nothing, but libogc2 has new commits | `node tools/releases.mjs` |

`--again` uses the Doxygen output in `.cache`. Without that folder, run the command without `--again` once.

## Update to a new version

1. Take the newest commit of `master`. The version is `r`, the number of commits (`git rev-list --count HEAD`), a period and the first seven characters of the commit.
2. Put `commit`, `version` and `date` in `library.json`. Under `compare`, put the version of libogc that `docs-libogc` describes.
3. Run `node tools/generate.mjs`, and then `node tools/releases.mjs`. If the first one stops because the headers describe a function that `written/` has, take that function out of `written/`.
4. Read `git diff docs/api`. For each function that changed or is gone, search the other pages in `docs/` and correct them.
5. If a new header is "Not in a group", add it to `groups` in `library.json`.
6. [Test the examples](README.md#test-the-examples) with a container that has the new version.
7. Commit. The site shows the new docs when its `data/libraries.json` names that commit.

## Write

- Before you write a page, a description or a message, read [WRITING.md](WRITING.md). Run `python3 tools/check_prose.py` after each change.
- Check each claim in the source of libogc2, at the commit in `library.json`. It is in `.cache/libogc2`.
- **A page here has only what is different from libogc.** Everything that is the same in both belongs in [docs-libogc](https://github.com/PorpoiseGC/docs-libogc). The API reference has everything.
- Each C example is a part of a program with a test. See [Test the examples](README.md#test-the-examples). Never change a test to make it pass.
- The tools and `WRITING.md` are the same in both repositories. Change both.
- For commits and pull requests, follow [CONTRIBUTING.md](CONTRIBUTING.md#commits-and-pull-requests).
- Take nothing from Nintendo's tools, manuals or games.
- libogc2 does not accept contributions made with an LLM. Never offer it text or code from here.
