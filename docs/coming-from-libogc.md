# Coming from libogc

libogc2 began as the same code as libogc, and most of a small program compiles for either. This page lists what to change, and what to check because the compiler does not say anything. For every name, see [Differences from libogc](api/differences.md).

libogc2 says that it is largely compatible with libogc 2.1.0 and older. libogc has changed a lot since, above all in 3.0.0, so a newer program needs more work.

libogc2's author suggests comparing the [GameCube examples](https://github.com/extremscorner/gamecube-examples/compare/v20210525...master) before and after their move.

## Change the Makefile

Change [the first line of the Makefile](getting-started.md#change-the-makefile), and run `make clean`. Never link a library that was built for the other library, because types have other sizes. Use packages named `libogc2-*`. The plain C libraries in `ppc-*`, such as zlib, work with both.

## What the compiler finds

| What | libogc | libogc2 |
| --- | --- | --- |
| [`if_config`](api/network.md#if_config) | Five arguments. The last is the number of tries | Four |
| [Reset callback](api/system.md#resetcallback) | `void f(u32 irq, void *ctx)` | `void f(void)` |
| [`IRQ_Request`](api/irq.md#irq_request) | A handler and a pointer of your own | A handler only |
| [`guVecNormalize`](api/gu.md#other-constants) | Changes the vector you give it | Takes a source and a result. They may be the same: `guVecNormalize(&v, &v)` |
| [Memory card work area](saving.md#name-the-work-area) | [`CARD_WORKAREA_SIZE`](https://gamecube.guide/libogc/api/card/) | [`CARD_WORKAREA`](api/card.md#other-constants) |
| [`CARD_GetBlockCount`](api/card.md#card_getblockcount) | Fills in a `u32` | Fills in a `u16` |
| Disc reads with a priority | [`DVD_ReadPrio`](https://gamecube.guide/libogc/api/dvd/#dvd_readprio) | [`DVD_ReadAbsPrio`](api/dvd.md#dvd_readabsprio) |
| SD card interfaces | `&__io_gcsda` | [`get_io_gcsda()`](api/sdcard-gcsd.md#get_io_gcsda). The old name gives a warning |
| Network | `net_*` and standard sockets | `net_*` only |

## What to check yourself

These compile without an error, and then do something else.

| What | libogc | libogc2 |
| --- | --- | --- |
| [`LWP_CreateThread`](api/lwp.md#lwp_createthread) and similar | Below 0 is an error | Anything but 0 is an error |
| [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown), `Held` and `Up` | `u16` | `u32`. A `u16` loses the extra buttons |
| [Text position](text.md#put-text-in-one-place), `\x1b[4;10H` | Rows and columns count from 1 | From 0 |
| [`\x1b[K` and `\x1b[2J`](text.md#clear-text) | Work with any width of text area | Expect a text area as wide as the framebuffer |
| [`\x1b[0m`](text.md#reset-the-color) in a text | Resets the color | Use `\x1b[39m`, which works in both |
| [`sec_t`](api/disc_io.md#sec_t), a sector number | 32 bits | 64 bits. Check your `printf` formats |
| [`FEATURE_*`](api/disc_io.md#other-constants) flags | | The same names with other values. Use the names, not numbers |
| [`MAX_VOLUME`](api/asndlib.md#voice-volume) in [`asndlib.h`](api/asndlib.md) | 255 | 256. It does not fit in a `u8` |
| [`AESND_PlayVoice`](api/aesndlib.md#aesnd_playvoice) frequency | `f32` | `u32`. A fraction is lost |

## Support both

`ogc/libversion.h` is in both libraries, but only libogc2 defines `_LIBOGC2_REVISION_`. Put the differences in one header:

```c both.h
#include <gccore.h>
#include <network.h>
#include <ogc/libversion.h>

#ifdef _LIBOGC2_REVISION_
#define NET_CONFIG(ip, mask, gateway) if_config((ip), (mask), (gateway), true)
#define RESET_CALLBACK(name) static void name(void)
#else
#define NET_CONFIG(ip, mask, gateway) if_config((ip), (mask), (gateway), true, 20)
#define RESET_CALLBACK(name) static void name(u32 irq, void *context)
#endif

#ifndef CARD_WORKAREA
#define CARD_WORKAREA CARD_WORKAREA_SIZE
#endif
```

Reference: [`if_config`](api/network.md#if_config), [`CARD_WORKAREA`](api/card.md#other-constants), [`CARD_WORKAREA_SIZE`](https://gamecube.guide/libogc/api/card/)
