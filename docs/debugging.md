# Debugging

What is different from [Debugging in libogc](https://gamecube.guide/libogc/debugging/): the crash screen, and where messages go.

## Read the crash screen

The address of the instruction that failed is called [`SRR0`](https://gamecube.guide/libogc/api/tuxedo-ppc-spr/). In libogc it is `PC`.

The text is drawn over the picture that is on the TV. If the program crashes before it has started the video, there is no text, so start the video first.

## Read messages from a console

After `SYS_STDIO_Report(true)`, `printf` can also go to a USB Gecko. Choose the slot with [`SYS_EnableGecko`](api/system.md#sys_enablegecko). [Swiss](https://github.com/emukidid/swiss-gc) can choose it for you, with the environment variable `USBGECKO_CHANNEL`. In libogc these messages go only to the debug port of the console, and to Dolphin's log.

The crash screen is not sent to a USB Gecko unless you have called [`CON_EnableGecko`](api/consol.md#con_enablegecko). libogc always sends it to Slot B.

## Turn addresses into lines

Use the other image:

```sh
docker run --rm -v "$PWD:/work" -w /work ghcr.io/extremscorner/libogc2:latest /opt/devkitpro/devkitPPC/bin/powerpc-eabi-addr2line -e program.elf -f -i -p -C 0x800035f4 0x800033c4
```
