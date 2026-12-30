<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/tree/HEAD/include . Do not edit: change the headers, or written/. -->

# libogc2 API reference

Every public header of libogc2 r2527.dfcb7e4, except lwIP's. It is made from the comments in the headers.

**New** and **Changed** compare it with libogc v3.2.1. [All differences](differences.md) are also on one page.

The last column shows how many functions have a description. The others are listed with their signature.

## Graphics and video

| Header | What it is for | Described |
| --- | --- | --- |
| [`ogc/gx.h`](gx.md) | GX subsystem. | 210 of 267 |
| [`ogc/gx_struct.h`](gx_struct.md) | support header |  |
| [`ogc/gu.h`](gu.md) | GU/Matrix subsystem. The GU/Matrix subsystem is used for many matrix- , vector- and quaternion-related operations. The matrix functions are coupled tightly with GX (GX will take [`Mtx`](gu.md#mtx) for many of its own matrix-related functions, for example). This library supports 3x3, 3x4, 4x3 and 4x4 matrices. This library has functions for manipulating vectors as well; some of its functions are for transforming matrices using vectors. It also includes functions for using and converting between quaternions. Although quaternions are not used natively in libogc, they work well with rotation functions as they aren't susceptible to "gimbal lock". You can use the appropriate functions to freely convert between quaternions and matrices. > [!NOTE] > Many of the functions come in two flavors: C and "paired single". Both perform the same exact operations, but with a key difference: the C versions are written in pure C and are slightly more accurate, while the PS versions are hand-written assembly routines utilizing the Gekko's "paired-single" extension, which is much faster for almost every operation but slightly less accurate. When building for the GameCube or Wii (which is probably always), the library is configured to automatically use the paired-single tuned versions, as the speed difference is worth the accuracy hit. If you want to use the C routine and take the performance hit instead, prefix the function with "c\_". You are not limited to using only one or the other collection; you can use both in your code if you wish. > [!WARNING] > Some functions (notably [`guFrustum()`](gu.md#gufrustum) and related) take a 4x4 matrix, while the rest work only on 4x3 matrices. Make sure you are passing the correct matrix type to each function, as passing the wrong one can create subtle bugs. | 9 of 95 |
| [`ogc/video.h`](video.md) | VIDEO subsystem. | 18 of 31 |
| [`ogc/video_types.h`](video_types.md) | support header | 1 of 2 |
| [`ogc/color.h`](color.md) |  |  |
| [`ogc/texconv.h`](texconv.md) | GX texture helper functions. | 0 of 1 |
| [`ogc/tpl.h`](tpl.md) |  | 0 of 7 |
| [`ogc/consol.h`](consol.md) | Console subsystem. | 6 of 6 |

## Controllers and serial ports

| Header | Described |
| --- | --- |
| [`ogc/pad.h`](pad.md) | 0 of 35 |
| [`ogc/si.h`](si.md) | 0 of 24 |
| [`ogc/si_steering.h`](si_steering.md) | 0 of 6 |
| [`ogc/n64.h`](n64.md) | 0 of 10 |

## Sound

| Header | What it is for | Described |
| --- | --- | --- |
| [`ogc/audio.h`](audio.md) | AUDIO subsystem. | 22 of 22 |
| [`ogc/dsp.h`](dsp.md) | DSP subsystem. | 10 of 16 |
| [`asndlib.h`](asndlib.md) | ASND library. | 26 of 27 |
| [`aesndlib.h`](aesndlib.md) |  | 0 of 22 |
| [`mp3player.h`](mp3player.md) |  | 0 of 6 |
| [`gcmodplay.h`](gcmodplay.md) |  | 0 of 11 |
| [`ogc/mic.h`](mic.md) |  | 0 of 42 |

## Discs, cards and storage

| Header | What it is for | Described |
| --- | --- | --- |
| [`ogc/dvd.h`](dvd.md) | DVD subsystem. | 69 of 71 |
| [`ogc/dvdlow.h`](dvdlow.md) |  | 0 of 33 |
| [`ogc/card.h`](card.md) | Memory card subsystem. | 37 of 46 |
| [`ogc/exi.h`](exi.md) | EXI subsystem. | 18 of 24 |
| [`ogc/mmce.h`](mmce.md) |  | 0 of 14 |
| [`ogc/disc_io.h`](disc_io.md) |  |  |
| [`ogc/aram.h`](aram.md) | ARAM subsystem. | 15 of 16 |
| [`ogc/arqueue.h`](arqueue.md) |  | 2 of 10 |
| [`ogc/arqmgr.h`](arqmgr.md) | ARAM queue management subsystem. | 5 of 6 |
| [`sdcard/gcsd.h`](sdcard-gcsd.md) |  | 0 of 4 |
| [`sdcard/card_cmn.h`](sdcard-card_cmn.md) |  |  |
| [`sdcard/card_io.h`](sdcard-card_io.md) |  | 0 of 63 |
| [`iso9660.h`](iso9660.md) |  | 0 of 3 |
| [`ogc/usbgecko.h`](usbgecko.md) |  | 0 of 15 |

## Network

| Header | Described |
| --- | --- |
| [`network.h`](network.md) | 0 of 56 |
| [`smb.h`](smb.md) | 1 of 21 |

## Threads and time

| Header | What it is for | Described |
| --- | --- | --- |
| [`ogc/lwp.h`](lwp.md) | Thread subsystem I. | 22 of 22 |
| [`ogc/mutex.h`](mutex.md) | Thread subsystem III. | 6 of 6 |
| [`ogc/cond.h`](cond.md) | Thread subsystem V. | 6 of 6 |
| [`ogc/semaphore.h`](semaphore.md) | Thread subsystem IV. | 7 of 7 |
| [`ogc/message.h`](message.md) | Thread subsystem II. | 8 of 8 |
| [`ogc/lwp_watchdog.h`](lwp_watchdog.md) |  | 0 of 7 |
| [`ogc/timesupp.h`](timesupp.md) |  | 0 of 26 |

## System

| Header | What it is for | Described |
| --- | --- | --- |
| [`gccore.h`](gccore.md) | Core header which includes all subsequent subsystem headers. | 0 of 3 |
| [`ogcsys.h`](ogcsys.md) |  |  |
| [`gctypes.h`](gctypes.md) | Data type definitions. |  |
| [`ogc/system.h`](system.md) | OS functions and initialization. | 15 of 90 |
| [`ogc/cache.h`](cache.md) | Cache subsystem. | 21 of 46 |
| [`ogc/irq.h`](irq.md) | Interrupt subsystem. | 5 of 8 |
| [`ogc/context.h`](context.md) |  |  |
| [`ogc/cast.h`](cast.md) |  | 0 of 16 |
| [`ogc/machine/processor.h`](machine-processor.md) |  | 0 of 78 |
| [`ogc/machine/asm.h`](machine-asm.md) |  | 0 of 4 |
| [`debug.h`](debug.md) |  | 2 of 2 |
| [`malloc.h`](malloc.md) |  | 0 of 52 |
| [`machine/malloc.h`](machine-malloc.md) |  | 0 of 52 |
| [`machine/string.h`](machine-string.md) |  | 0 of 4 |
| [`sys/string.h`](sys-string.md) |  | 0 of 2 |
| [`sys/mkdev.h`](sys-mkdev.md) |  | 0 of 3 |

## Wii

| Header | Described |
| --- | --- |
| [`ogc/ipc.h`](ipc.md) | 0 of 26 |
| [`ogc/ios.h`](ios.md) | 0 of 10 |
| [`ogc/es.h`](es.md) | 0 of 60 |
| [`ogc/isfs.h`](isfs.md) | 0 of 34 |
| [`ogc/stm.h`](stm.md) | 0 of 7 |
| [`ogc/conf.h`](conf.md) | 0 of 27 |
| [`ogc/usb.h`](usb.md) | 0 of 36 |
| [`ogc/usbstorage.h`](usbstorage.md) | 0 of 14 |
| [`ogc/usbmouse.h`](usbmouse.md) | 0 of 5 |
| [`ogc/wiilaunch.h`](wiilaunch.md) | 0 of 7 |
| [`di/di.h`](di-di.md) | 0 of 28 |
| [`sdcard/wiisd_io.h`](sdcard-wiisd_io.md) |  |
| [`wiiuse/wpad.h`](wiiuse-wpad.md) | 0 of 34 |
| [`wiiuse/wiiuse.h`](wiiuse-wiiuse.md) | 5 of 42 |
| [`bte/bte.h`](bte-bte.md) | 0 of 18 |
| [`bte/bd_addr.h`](bte-bd_addr.md) | 0 of 3 |
| [`wiikeyboard/keyboard.h`](wiikeyboard-keyboard.md) | 0 of 6 |
| [`wiikeyboard/usbkeyboard.h`](wiikeyboard-usbkeyboard.md) | 0 of 8 |
| [`wiikeyboard/wsksymdef.h`](wiikeyboard-wsksymdef.md) | 0 of 5 |

## Internals

| Header | Described |
| --- | --- |
| [`ogc/lwp_config.h`](lwp_config.md) |  |
| [`ogc/lwp_heap.h`](lwp_heap.md) | 0 of 4 |
| [`ogc/lwp_messages.h`](lwp_messages.md) | 0 of 9 |
| [`ogc/lwp_mutex.h`](lwp_mutex.md) | 0 of 4 |
| [`ogc/lwp_objmgr.h`](lwp_objmgr.md) | 0 of 9 |
| [`ogc/lwp_priority.h`](lwp_priority.md) | 0 of 1 |
| [`ogc/lwp_queue.h`](lwp_queue.md) | 0 of 5 |
| [`ogc/lwp_sema.h`](lwp_sema.md) | 0 of 4 |
| [`ogc/lwp_stack.h`](lwp_stack.md) | 0 of 2 |
| [`ogc/lwp_states.h`](lwp_states.md) |  |
| [`ogc/lwp_threadq.h`](lwp_threadq.md) | 0 of 15 |
| [`ogc/lwp_threads.h`](lwp_threads.md) | 0 of 25 |
| [`ogc/lwp_tqdata.h`](lwp_tqdata.md) |  |
| [`ogc/lwp_wkspace.h`](lwp_wkspace.md) | 0 of 1 |
| [`ogc/sys_state.h`](sys_state.md) |  |
| [`modplay/defines.h`](modplay-defines.md) |  |
| [`modplay/freqtab.h`](modplay-freqtab.md) |  |
| [`modplay/mixer.h`](modplay-mixer.md) | 0 of 2 |
| [`modplay/modplay.h`](modplay-modplay.md) | 0 of 11 |
| [`modplay/semitonetab.h`](modplay-semitonetab.md) |  |
