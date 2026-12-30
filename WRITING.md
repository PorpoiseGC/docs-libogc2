# Write docs, comments and messages

Follow these rules when you change a page in `docs/`, a description in `written/`, or a comment or message of the tools. They do not apply to `docs/api` and `docs/releases`, which have the words of the library's authors. The rules are [Porpoise's](https://gamecube.guide/porpoise/docs/writing/), for pages about a C library. For commits and pull requests, see [CONTRIBUTING.md](CONTRIBUTING.md#commits-and-pull-requests).

## Before you write

1. Choose one reader: someone who writes a program with the library. For the page Coming from libogc, choose someone who has a program already.
2. Choose one kind of page. The examples follow these rules:

| Kind | The reader wants to | Shape | Example |
| --- | --- | --- | --- |
| Start | build and run a first program | numbered steps, and each ends with something to see | Getting started |
| How-to | do one task | a heading for each task, a sentence, code | Controllers |
| Differences | know what to change | the change as a comparison, then why | Coming from libogc |
| Sample program | copy something that works | a sentence, the whole program | A counter that saves |
| Troubleshooting | fix something | what you see, what to do | Troubleshooting |

3. Read the source of the library for every claim. Do not write from memory or from another page.

## Pages

1. **Cut.** Delete every sentence that does not help the reader do, choose or fix something. Then read the page again and cut once more. A page that no reader needs is deleted.
2. **Say first what the reader can do with the page.** Put the answer before the reason.
3. **Describe what is true today.** Do not tell how it was found, tried or repaired. That belongs in the commit message.
4. **Use the word that people search for.** The [glossary](https://gamecube.guide/porpoise/docs/glossary/) has the terms. Link a term where a page first uses it. If a name in the code is unusual, give the usual word beside it.
5. **Name the thing.** A sentence must make sense when someone reads only that sentence. Do not start with "It", "This" or "Both" for something in another sentence.
6. **Say who acts:** you, the player, the library, [Dolphin](https://gamecube.guide/porpoise/docs/glossary/#dolphin), or a function.
7. **Keep it short:** one idea in a sentence, at most 25 words. At most 80 words in a paragraph.
8. **Say what code does before you show it.** For a whole program, also say which file it goes in.
9. **Give numbers with units,** and say what happens outside the range.
10. **After a step, say what the reader should see,** and what to do if they see something else.
11. **Write headings and link texts that work alone.** A heading is what someone types into a search box.
12. **State a limit where the reader meets it.** Do not describe how it was tested.
13. **Explain a fact once** and link to it. Repeat it only where a reader would make a mistake without it.
14. **Do not praise, and do not call anything easy.**

| Bad | Good |
|---|---|
| `It is still pressed there.` | If the player holds A while a menu opens, `PAD_ButtonsHeld` still has `PAD_BUTTON_A`, and `PAD_ButtonsDown` does not. |
| `This one is different in libogc2.` | `LWP_CreateThread` returns a positive number for an error in libogc2, and a negative number in libogc. |
| `Wait a moment before you read it.` | The first `PAD_ScanPads` calls find no controller. Read it for a few [frames](https://gamecube.guide/porpoise/docs/glossary/#frame) before you say that it is missing. |

These everyday words have more than one meaning. Write the exact one:

| Do not write | Write |
|---|---|
| picture | frame, for what the TV shows 60 times a second. Image, for a file. Screenshot, for a saved screen. Texture, on a model |
| words, letters | text, characters, font |
| dots | pixels |
| place, corner | position, [vertex](https://gamecube.guide/porpoise/docs/glossary/#vertex) |
| see-through, solid | transparent, opaque |
| shoulder button | left trigger, right trigger |
| beside the game | in the background |
| pretend console | simulated console |
| the code broke | the game crashed |

Names in the code stay as they are, such as `VIDEO_ClearFrameBuffer`.

## Links to the API

`node tools/generate.mjs --again` links each function, type and constant that the API reference describes. It does that in the text, and in the line `Reference:` below each C example. Write the name in backticks, and do not write these links by hand.

## Descriptions in written/

A description is shown in the API reference, below the signature. Someone may read only that one text.

1. **Start with what the function does or returns,** in one sentence of at most 20 words: "Returns", "Draws", "Waits".
2. **Never lean on the entry before it.** `The same for the right one` says nothing in a search result.
3. **Give the unit and the range of each number.** Say what happens outside the range.
4. **Say what it returns when it fails,** and what the caller should do.
5. **Say if it waits,** and if an interrupt callback may call it.
6. **Leave out** types that the signature shows, and how the code works inside.

## Other comments

1. **Write a comment only for what the code cannot say:** a reason, a unit, a rule of the hardware, an order that matters. If a comment explains a name, change the name.
2. **Describe the code as it is.** A comment must make sense to someone who never saw the change.
3. **For a workaround, give four things:** what is at fault and its version, what goes wrong, what this code does, and when it can go.
4. **A `TODO` has a link to an issue.**

## Messages

1. **Say what is wrong, and with which file, name or value.**
2. **Then say what to do,** as a command to copy if there is one.
3. **Use the words of the person who reads it.** A reader of the docs does not know the names inside the tools.
4. **Do not guess, joke or blame.**

Good: "dvd.md is not under guides in library.json. Add it there."

## Check your work

```sh
node tools/generate.mjs --again
python3 tools/check_prose.py
```

The first command also finds pages that `library.json` does not list. The second one checks the wording. An error stops it. A warning is a question: keep the sentence if it is right. Do not reword a sentence only to silence the script.

Then read the page as someone who has only the page. Repair each sentence that you had to read twice, and each place where you had to guess.

## Claims about a library

When a page says that a library does something wrong or unexpected, a test in `tests/` must show it. Reading the source is not enough. If the test does not show it, the page does not say it.
