# Start from Swiss

What a program gets when [Swiss](https://github.com/emukidid/swiss-gc) starts it: arguments, its own folder, the player's settings and a video mode. Arguments and the folder work the same way in libogc. The settings are only in libogc2.

libogc2's author wrote the full list in [Interactions with Swiss](https://libogc2.org/wiki/Interactions-with-Swiss). This page shows how to use the main parts.

## Read arguments

Swiss passes text to `main`. Make a file with the name of the program and the ending `.cli`, with one argument on each line. For `boot.dol`, that is `boot.cli`:

```text
level=3
music off
```

The first argument, `argv[0]`, is the path of the program, such as `sd:/homebrew/boot.dol`. The lines of the file follow, and a line may have spaces:

```c
	for (int i = 0; i < argc; i++)
		printf("  %s\n", argv[i]);
```

Without Swiss there may be no arguments at all, so check `argc` before you read `argv[0]`.

## Find files beside the program

`fatInitDefault` makes the folder of the program the working folder. A path without a device name then starts there:

```c
	FILE *level = fopen("data/level1.txt", "r");
```

For `sd:/homebrew/boot.dol`, this opens `sd:/homebrew/data/level1.txt`. The program then also works from another folder or another card slot.

## Read the player's settings

Swiss passes settings as environment variables. `getenv` returns `NULL` for one that is not set, as with an older Swiss or another loader:

```c
	char *language = getenv("LANG");
	char *sound = getenv("AUDIO_SOUND_MODE");
```

| Name | What it has |
| --- | --- |
| `LANG` | The language and country, such as `fr_FR.UTF-8`. Swiss can also set one that [`SYS_GetLanguage`](api/system.md#sys_getlanguage) has no value for |
| `AUDIO_SOUND_MODE` | `MONO`, `STEREO`, `SURROUND`, `DPL2` or `DTS`. [`SYS_GetSoundMode`](api/system.md#sys_getsoundmode) knows only mono and stereo |
| `PWD` | The folder that is open in Swiss |

libogc2 reads others itself, such as `TZ` for the time zone and `USBGECKO_CHANNEL` for [messages to a USB Gecko](debugging.md). The [author's page](https://libogc2.org/wiki/Interactions-with-Swiss) lists them all.

## Use the video mode that the player chose

Swiss can set a video mode for programs. [`VIDEO_GetPreferredMode`](api/video.md#video_getpreferredmode) follows that choice in libogc2:

| The player chooses | libogc2 | libogc |
| --- | --- | --- |
| 480i, with a component cable | 480i | 480p |
| 480p, with a component cable | 480p | 480p |
| 240p | 240p | 480i |
| 288p | 288p | 576i |

libogc chooses a progressive mode whenever a component cable is connected. Take sizes from the mode, such as `mode->xfbHeight`, because the frame can have 240 lines. See [Drawing](drawing.md#use-a-low-resolution).

## Start with a disc image

If the program is in a folder below `apps`, such as `apps/mygame/boot.dol`, and that folder has a `data.iso`, `argv[0]` is the path of `data.iso`. The working folder stays the folder of the program.
