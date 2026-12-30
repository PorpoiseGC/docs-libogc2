# Helping with the docs of libogc2

Thank you for looking. A report helps most: [tell us](https://github.com/PorpoiseGC/docs-libogc2/issues) which page you read, what you tried, and where you had to guess.

## Choose the right place

| What is wrong | Where to change it |
| --- | --- |
| A page such as Controllers | The file in `docs/`. Read [WRITING.md](WRITING.md) first |
| A function without a description | [Describe it](README.md#describe-a-function) in `written/` |
| A description that comes from a header | In [libogc2](https://github.com/extremscorner/libogc2) itself. It does not accept contributions made with an LLM |
| A page in `docs/api` or `docs/releases` | The tool that makes it. [AGENTS.md](AGENTS.md#know-which-files-are-generated) lists them |

## Change something

You can open a pull request without an issue, also for something large.

1. Check each claim in the source of libogc2, at the version that the README names.
2. If you add an example, [write a test for it](README.md#test-the-examples).
3. Run the checks:

```sh
node tools/generate.mjs --again
python3 tools/check_prose.py
python3 tools/test_samples.py
```

The first command needs `node tools/generate.mjs` once before it.

## What we cannot take

- Anything from Nintendo's development kit, manuals or games, or from a leak. Do not use it as a reference either.
- Text or code that you did not write, unless its license allows it and you name it.

You may use AI, as we do. Read and run what it wrote before you send it, and say what you tried yourself.

Your contribution comes under the [MIT license](LICENSE), like the rest.

## Commits and pull requests

Say what changed and why, in as few words as that takes. The diff shows how.

- **Title:** a command, such as "Fix", "Add" or "Keep". Start with a capital, no period at the end, no `feat:` or `fix:` prefix. Aim for 50 characters, never more than 72.
- **One purpose.** If the title needs a comma or a second "and", split the change. Keep renames and formatting apart from behavior.
- **Name the thing.** Write `DVD_Mount()` or "the Saving page", not "some fixes". The title must make sense in a list a year from now.
- **Body:** only when the title leaves a question open. Give the problem and who meets it, then what is different now. Usually one to three sentences.
- **Say what can surprise:** a changed API, a cost, a risk. Give numbers for anything called faster or smaller.
- **Links and credit:** `Fixes #12`, `Requires #34`, `Thanks to @name`. Summarize what is behind a link.
- **Leave out:** how you worked, what you tried first, a list of files, a retelling of the diff, and a list of passed checks. A rule for later changes goes into the docs.
- **Format:** one paragraph is one line, never wrapped by hand. Attribution lines that AI tools add stay as they are.

A pull request is squashed into one commit, so its title follows the same rules. Its description can say how to try the change, and where a reviewer should look. Skip headings for a small change. Drop every template line that has nothing to say.

| | Good | Bad |
|---|---|---|
| Commit | **Count text rows from 1 in the cursor example**<br>The example counted from 0, so readers put text one row too high. | **Text improvements, and other fixes**<br>Changed `text.md` and `text.c`. First tried a note, which was not clear. All tests pass. |
| Pull request | **Say how to stop a thread that waits**<br>A program that left with a waiting thread hung on exit. The Threads page now shows how to wake and join it. | **Threads improvements**<br>This PR introduces comprehensive thread docs. Files changed: … Checks: `check_prose.py` ✓, … |

Commit template:

```text
<Command that says what changes>

<The problem and who meets it. What is different now. What can surprise.>

Fixes #<number>
```

Pull request template:

```markdown
<What was wrong or missing, and what is different now.>

**Try it:** <command>
**Look at:** <risk or open question>
Fixes #<number>
```
