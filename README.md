# libogc2 docs

[libogc2](https://github.com/extremscorner/libogc2) is Extrems' C library for GameCube and Wii homebrew. It began as the same code as [libogc](https://github.com/devkitPro/libogc) and has changed a lot since.

These docs describe **[libogc2 r2527.dfcb7e4](https://github.com/extremscorner/libogc2/tree/dfcb7e49de75c9dd3dd25a3d59a50e86ef437f9c)**, of 2026-12-23, compared with [libogc v3.2.1](https://github.com/devkitPro/libogc/tree/959871c08ed80d1a63b258bc207218623ea1b0e5), of 2026-10-15.

These are not the official docs. The libogc2 project does not maintain them.

- [Getting started](docs/getting-started.md): get the library and build a program.
- [Read controllers](docs/controllers.md), [save on a memory card](docs/memory-cards.md), [run threads](docs/threads.md): whole programs for one task each.
- [API reference](docs/api/README.md): every public header, made from the comments in the headers.
- [Differences from libogc](docs/api/differences.md): what is new, changed or gone, by header.
- [Coming from libogc](docs/coming-from-libogc.md): how to move a program over.

## Regenerate

You need Node 22 or newer, git and Docker. Doxygen runs in a container, so you do not have to install it.

```sh
node tools/generate.mjs
```

This downloads libogc2 at the commit in `library.json`, reads its headers, and writes `docs/api`, `toc.yaml` and the version at the top of this page. Do not edit those by hand.

To document a newer version, change `commit`, `version` and `date` in `library.json`, and the same three under `compare` for libogc, then run it again. After changing only the generator, `node tools/generate.mjs --again` skips the download and Doxygen.

## Describe a function

Many functions have no comment in the headers. Add a file named after the page to `written/`, such as `written/dvd.md`, with a `###` heading for each function. The generator puts your text on the page. It stops if the function is gone, or if the headers describe it now.

The tools are the same in [docs-libogc](https://github.com/PorpoiseGC/docs-libogc). Change both.

## Test the programs

Every program in `docs/` is tested. A code block that starts with ```` ```c NAME.c ```` is a whole program, and `tests/samples.py` has a test with the same name. The test tool builds the program with the Makefile from Getting started, runs it in Dolphin, presses the buttons, and compares the text on the TV:

```sh
python3 tools/test_samples.py
python3 tools/test_samples.py save list
```

You need Docker, ImageMagick and [gcdev](https://github.com/PorpoiseGC/gcdev) in the folder next to this one. A program without a test stops the tool. `tests/claims.c` checks what the pages say about the library outside the programs.

## Licence

The descriptions from the headers belong to libogc2's authors and are under [its licence](LICENSE-libogc2.txt). They are rearranged here, not original. The tools and the rest of the text are under the [MIT licence](LICENSE).
