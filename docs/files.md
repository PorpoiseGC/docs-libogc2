# Files on an SD card

What is different from [Files on an SD card in libogc](https://gamecube.guide/libogc/files/): more places, more file systems, and the names of the SD interfaces. The functions for files are the same.

libogc2 has its own version of the library, in the package `libogc2-libdvm`. The Makefile stays the same, with `-lfat`.

## More places

`fatInitDefault` finds these too:

| Name | What it is |
| --- | --- |
| `sd:/` | Also the SD card in a memory card emulator, such as MemCard PRO GC |
| `carda:/` | Also an adapter in Serial Port 1 |
| `dvd:/` | The SD card in a GC Loader |
| `ram:/` | A memory expansion for the [sound memory](memory.md) |

## More file systems

Cards with exFAT, ext2, ext3 and ext4 also work. In libogc, only FAT does.

## Find files beside the program

When [Swiss](https://github.com/emukidid/swiss-gc) starts the program, `fatInitDefault` makes the folder of the program the working folder. A path without a name in front, such as `data/level1.bin`, then starts there.

## Use one place only

The interfaces are functions here. The old names still work, with a warning:

| libogc | libogc2 |
| --- | --- |
| `&__io_gcsda` | [`get_io_gcsda()`](api/sdcard-gcsd.md#get_io_gcsda) |
| `&__io_gcsdb` | [`get_io_gcsdb()`](api/sdcard-gcsd.md#get_io_gcsdb) |
| `&__io_gcsd2` | [`get_io_gcsd2()`](api/sdcard-gcsd.md#get_io_gcsd2) |
