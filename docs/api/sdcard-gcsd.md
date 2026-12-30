<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/sdcard/gcsd.h . Do not edit: change the headers, or written/. -->

# sdcard/gcsd.h

`#include <sdcard/gcsd.h>`

**Compared with libogc:** 4 new, 3 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### get_io_gcsda

**New in libogc2**

```c
DISC_INTERFACE *get_io_gcsda(void);
```

### get_io_gcsdb

**New in libogc2**

```c
DISC_INTERFACE *get_io_gcsdb(void);
```

### get_io_gcsd2

**New in libogc2**

```c
DISC_INTERFACE *get_io_gcsd2(void);
```

## Macros

### DEVICE_TYPE_GAMECUBE_SD

**New in libogc2**

```c
#define DEVICE_TYPE_GAMECUBE_SD(x) (('G'<<24)|('S'<<16)|('D'<<8)|('0'+(x)))
```

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `__io_gcsda` | `DISC_INTERFACE` | Changed |
| `__io_gcsdb` | `DISC_INTERFACE` | Changed |
| `__io_gcsd2` | `DISC_INTERFACE` | Changed |

## Not in libogc2

These are in libogc's `sdcard/gcsd.h`, but not in libogc2.

- `DEVICE_TYPE_GC_SD`
