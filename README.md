# libogc2 docs

[libogc2](https://github.com/extremscorner/libogc2) is Extrems' C library for GameCube and Wii homebrew. It began as the same code as [libogc](https://github.com/devkitPro/libogc) and has changed a lot since. Its official reference is in the package `libogc2-docs`. These docs are not official.

These docs describe **[libogc2 r2527.dfcb7e4](https://github.com/extremscorner/libogc2/tree/dfcb7e49de75c9dd3dd25a3d59a50e86ef437f9c)**, of 2026-12-23, compared with [libogc v3.2.1](https://github.com/devkitPro/libogc/tree/959871c08ed80d1a63b258bc207218623ea1b0e5), of 2026-10-15.

The docs here are not the official ones. The libogc2 project does not maintain them.

**The user docs contain only what is different from libogc.** For everything else, read the [docs of libogc](https://gamecube.guide/libogc/), which are also right for libogc2.

- [Getting started](docs/getting-started.md): get the library and build a program.
- [Coming from libogc](docs/coming-from-libogc.md): a list of what to change in a program that you have.
- **By subject:** [text](docs/text.md), [drawing](docs/drawing.md), [controllers](docs/controllers.md), [sound](docs/sound.md), [saving](docs/saving.md), [files on an SD card](docs/files.md), [network](docs/network.md), [discs](docs/discs.md), [memory](docs/memory.md), [threads](docs/threads.md) and [debugging](docs/debugging.md).
- [API reference](docs/api/README.md): every public header, made from the comments in the headers.
- [Releases](docs/releases/README.md): what changed in each version of libogc2.
- [Differences from libogc](docs/api/differences.md): what is new, changed or gone, by header.

## Take part

[CONTRIBUTING.md](CONTRIBUTING.md) says how to send a change, and [WRITING.md](WRITING.md) has the rules for the pages. [AGENTS.md](AGENTS.md) lists the generated files and the steps for an update.

## Regenerate

You need Node 22 or newer, git and Docker. Doxygen runs in a container, so you do not have to install it.

```sh
node tools/generate.mjs
```

The command downloads libogc2 at the commit in `library.json`, reads its headers, and writes `docs/api`, `toc.yaml`, the version at the top of this page, and the line `Reference:` below each C example. Do not edit those by hand. On the site, the edit button of an API page opens the header in libogc2's own repository.

To document a newer version, change `commit`, `version` and `date` in `library.json`, and the same three under `compare` for libogc, then run it again. After changing only the generator, `node tools/generate.mjs --again` skips the download and Doxygen.

## Add a new release

Run the second tool:

```sh
node tools/releases.mjs
```

This reads the commits of libogc2 from git. It writes `releases.json`, `docs/releases` and their part of `toc.yaml`. The releases do not depend on the version that the API reference describes. The tool tells you when a newer version exists. [AGENTS.md](AGENTS.md#update-to-a-new-version) has the steps for an update of everything.

## Describe a function

Many functions have no comment in the headers. Add a file named after the page to `written/`, such as `written/dvd.md`, with a `###` heading for each function. The generator puts your text on the page. It stops if the function is gone, or if the headers describe it.

The tools are the same in [docs-libogc](https://github.com/PorpoiseGC/docs-libogc). Change both.

## Test the examples

Every C example in `docs/` is tested. It must be a part of a program in `tests/`, line for line. In a comparison, the lines with `+` must be in a program here, and the lines with `-` in a program of docs-libogc, if that folder is next to this one. `tests/samples.py` has a test with the name of each program. The test tool builds the program with `tests/Makefile`, runs it in Dolphin, presses the buttons, and compares the text on the TV:

```sh
python3 tools/test_samples.py
python3 tools/test_samples.py save list
python3 tools/test_samples.py --build
python3 tools/test_samples.py --build files --change sd:/=cardb:/
```

`--build` only builds the programs, into `.cache/samples/build/NAME/program.dol`. `--change OLD=NEW` replaces a text in the program first, for a try on a console with another card slot or address, and builds into `NAME-changed`. The tests of discs make their disc with `hdiutil`, so they need a Mac.

What a program gets from Swiss has its own tool. It starts `tests/swiss.c` with the real [Swiss](https://github.com/emukidid/swiss-gc/releases), and also needs a Mac:

```sh
python3 tools/test_samples.py --build swiss
python3 tools/test_swiss.py swiss_r2191.dol
```

You need Docker, ImageMagick and [gcdev](https://github.com/PorpoiseGC/gcdev) in the folder next to this one. A program without a test stops the tool, and so does an example that is in no program. `tests/claims.c` checks what the pages say about the library outside the programs.

## Licence

The descriptions from the headers belong to libogc2's authors and are under [its licence](LICENSE-libogc2.txt). They are rearranged here, not original. The tools and the rest of the text are under the [MIT licence](LICENSE).
