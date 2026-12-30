<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/mmce.h . Do not edit: change the headers, or written/. -->

# ogc/mmce.h

`#include <ogc/mmce.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### MMCE_ProbeEx

**New in libogc2**

```c
s32 MMCE_ProbeEx(s32 chan);
```

### MMCE_GetDeviceID

**New in libogc2**

```c
s32 MMCE_GetDeviceID(s32 chan, u32 *id);
```

### MMCE_GetAccessMode

**New in libogc2**

```c
s32 MMCE_GetAccessMode(s32 chan, u8 *mode);
```

### MMCE_SetAccessMode

**New in libogc2**

```c
s32 MMCE_SetAccessMode(s32 chan, u8 mode);
```

### MMCE_GetDiskID

**New in libogc2**

```c
s32 MMCE_GetDiskID(s32 chan, dvddiskid *diskID);
```

### MMCE_SetDiskID

**New in libogc2**

```c
s32 MMCE_SetDiskID(s32 chan, const dvddiskid *diskID);
```

### MMCE_GetDiskInfo

**New in libogc2**

```c
s32 MMCE_GetDiskInfo(s32 chan, char diskInfo[64]);
```

### MMCE_SetDiskInfo

**New in libogc2**

```c
s32 MMCE_SetDiskInfo(s32 chan, const char diskInfo[64]);
```

### MMCE_GetGameID

**New in libogc2**

```c
s32 MMCE_GetGameID(s32 chan, char gameID[10]);
```

### MMCE_SetGameID

**New in libogc2**

```c
s32 MMCE_SetGameID(s32 chan, const char gameID[10]);
```

### MMCE_ReadSectors

**New in libogc2**

```c
s32 MMCE_ReadSectors(s32 chan, u32 sector, u16 numSectors, void *buffer);
```

### MMCE_WriteSectors

**New in libogc2**

```c
s32 MMCE_WriteSectors(
    s32 chan,
    u32 sector,
    u16 numSectors,
    const void *buffer
);
```

### MMCE_IsAttached

**New in libogc2**

```c
bool MMCE_IsAttached(s32 chan);
```

## Macros

### DEVICE_TYPE_GAMECUBE_MMCE

**New in libogc2**

```c
#define DEVICE_TYPE_GAMECUBE_MMCE(x) (('G'<<24)|('M'<<16)|('C'<<8)|('0'+(x)))
```

## Types

### MMCE_MODE_READONLY and others

**New in libogc2**

```c
enum {
    MMCE_MODE_READONLY = 0,
    MMCE_MODE_READWRITE,
};
```

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `__io_mmcea` | `DISC_INTERFACE` | New |
| `__io_mmceb` | `DISC_INTERFACE` | New |
| `__io_mmce2` | `DISC_INTERFACE` | New |

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `MMCE_RESULT_READY` | `0` | New |
| `MMCE_RESULT_BUSY` | `-1` | New |
| `MMCE_RESULT_WRONGDEVICE` | `-2` | New |
| `MMCE_RESULT_NOCARD` | `-3` | New |
| `MMCE_RESULT_VERSION` | `-4` | New |
| `MMCE_RESULT_FATAL_ERROR` | `-128` | New |
