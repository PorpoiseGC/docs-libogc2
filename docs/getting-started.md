# Getting started

libogc2 is the layer between your program and the console. This page shows how to get it and how to build with it.

## Get it

With [Docker](https://docs.docker.com/get-started/get-docker/), one image has the compiler and libogc2:

```sh
docker pull ghcr.io/extremscorner/libogc2:latest
```

Without Docker, install devkitPPC with [devkitPro's instructions](https://devkitpro.org/wiki/Getting_Started), then add [libogc2's own package source](https://github.com/extremscorner/pacman-packages).

## Build a program

[Your first program](https://gamecube.guide/handbook/making/first-program/) in the Handbook has a whole program with its Makefile, and explains each line. It is made for libogc2.

A Makefile for the GameCube includes libogc2's rules, which know the compiler, its options and how to make a DOL file:

```make
include $(DEVKITPRO)/libogc2/gamecube_rules
```

Link `-logc` last, before `-lm`. Then run `make` in your project's folder:

```sh
docker run --rm -v "$PWD:/work" -w /work ghcr.io/extremscorner/libogc2:latest make
```

## The parts you meet first

| Header | What it does |
| --- | --- |
| [`gccore.h`](api/gccore.md) | Includes most of the others |
| [`ogc/video.h`](api/video.md) | Puts a picture on the television |
| [`ogc/pad.h`](api/pad.md) | Reads the controllers |
| [`ogc/gx.h`](api/gx.md) | Draws with the graphics chip |
| [`asndlib.h`](api/asndlib.md) | Plays sounds |
| [`ogc/card.h`](api/card.md) | Saves on a memory card |
| [`ogc/lwp.h`](api/lwp.md) | Runs threads |
| [`network.h`](api/network.md) | Uses the network |

## Next

- [Coming from libogc](coming-from-libogc.md) if you have a program that uses libogc.
- [How a game is put together](https://gamecube.guide/handbook/making/structure/) explains the loop, timing and memory.
- [All headers](api/README.md) lists the rest.
