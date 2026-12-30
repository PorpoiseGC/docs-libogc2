# Getting started

Build a program with libogc2 instead of libogc. Follow [Getting started with libogc](https://gamecube.guide/libogc/getting-started/), and change three things.

## Get libogc2

With [Docker](https://docs.docker.com/get-started/get-docker/), one image has the compiler and libogc2:

```sh
docker pull ghcr.io/extremscorner/libogc2:latest
```

Without Docker, install devkitPPC with [devkitPro's instructions](https://devkitpro.org/wiki/Getting_Started), then add [libogc2's own package source](https://github.com/extremscorner/pacman-packages).

## Get the official reference

libogc2 has its own reference, made from the same headers. Install the package `libogc2-docs`, and open `/opt/devkitpro/libogc2/gamecube/share/doc/libogc2/html/index.html`:

```sh
sudo dkp-pacman -S libogc2-docs
```

## Change the Makefile

Only the first line is different:

```diff
-include $(DEVKITPPC)/gamecube_rules
+include $(DEVKITPRO)/libogc2/gamecube_rules
```

Then build with the other image:

```sh
docker run --rm -v "$PWD:/work" -w /work ghcr.io/extremscorner/libogc2:latest make
```

## Change screen.h

Make the text area as wide as the framebuffer, which [clearing text](text.md#clear-text) expects:

```diff
-	CON_Init(screen, 20, 20, mode->fbWidth - 40, mode->xfbHeight - 40, mode->fbWidth * VI_DISPLAY_PIX_SZ);
+	CON_Init(screen, 0, 20, mode->fbWidth, mode->xfbHeight - 40, mode->fbWidth * VI_DISPLAY_PIX_SZ);
```

A TV can cut off the edges, so start each line of text with two spaces.

## Next

Learn from the [docs of libogc](https://gamecube.guide/libogc/). They are also right for libogc2, apart from what these pages say:

- **The basics:** [Text](text.md), [Drawing](drawing.md), [Controllers](controllers.md), [Sound](sound.md) and [Saving](saving.md).
- **Go further:** [Start from Swiss](swiss.md), [Files on an SD card](files.md), [Network](network.md), [Discs](discs.md), [Memory](memory.md), [Threads](threads.md) and [Debugging](debugging.md).

A subject without a page here, such as [The main loop](https://gamecube.guide/libogc/main-loop/) or [Time](https://gamecube.guide/libogc/time/), is the same in both.

To move a program that you already have, see [Coming from libogc](coming-from-libogc.md).
