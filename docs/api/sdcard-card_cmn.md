<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/sdcard/card_cmn.h . Do not edit: change the headers, or written/. -->

# sdcard/card_cmn.h

`#include <sdcard/card_cmn.h>`

**Compared with libogc:** no differences.

## Structures

### DEV_INFO

```c
typedef struct _dev_info {
    u32 CpV;
    u32 HpC;
    u32 SpH;
    u32 allS;
    u32 szS;
    u32 PBpV;
    u32 LBpV;
    u32 SpB;
    u32 PpB;
    u32 szP;
} DEV_INFO;
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `CARDIO_ERROR_READY` | `0` |
| `CARDIO_ERROR_BUSY` | `-1` |
| `CARDIO_ERROR_WRONGDEVICE` | `-2` |
| `CARDIO_ERROR_NOCARD` | `-3` |
| `CARDIO_ERROR_IDLE` | `-4` |
| `CARDIO_ERROR_IOERROR` | `-5` |
| `CARDIO_ERROR_IOTIMEOUT` | `-6` |
| `CARDIO_ERROR_NOTPERMITTED` | `-107` |
| `CARDIO_ERROR_ROOTENTRY` | `-108` |
| `CARDIO_ERROR_OUTOFROOTENTRY` | `-109` |
| `CARDIO_ERROR_FILEEXIST` | `-110` |
| `CARDIO_ERROR_NOEMPTYCLUSTER` | `-111` |
| `CARDIO_ERROR_EOF` | `-112` |
| `CARDIO_ERROR_SYSTEMPARAM` | `-113` |
| `CARDIO_ERROR_FILEOPENED` | `-114` |
| `CARDIO_ERROR_FILENOTOPENED` | `-115` |
| `CARDIO_ERROR_FILENAMETOOLONG` | `-116` |
| `CARDIO_ERROR_INVALIDNAME` | `-117` |
| `CARDIO_ERROR_NOLONGNAME` | `-118` |
| `CARDIO_ERROR_INCORRECTFAT` | `-119` |
| `CARDIO_ERROR_NOTFOUND` | `-120` |
| `CARDIO_ERROR_OUTOFMEMORY` | `-121` |
| `CARDIO_ERROR_INVALIDFAT` | `-122` |
| `CARDIO_ERROR_INVALIDMBR` | `-123` |
| `CARDIO_ERROR_INVALIDPBR` | `-124` |
| `CARDIO_ERROR_NOEMPTYBLOCK` | `-125` |
| `CARDIO_ERROR_INTERNAL` | `-126` |
| `CARDIO_ERROR_INVALIDPARAM` | `-127` |
| `CARDIO_ERROR_FATALERROR` | `-128` |
| `MAX_DRIVE` | `3` |
| `SECTOR_SIZE` | `512` |
| `NOT_INITIALIZED` | `0` |
| `INITIALIZING` | `1` |
| `INITIALIZED` | `2` |
