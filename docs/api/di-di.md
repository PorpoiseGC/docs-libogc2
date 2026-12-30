<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/di/di.h . Do not edit: change the headers, or written/. -->

# di/di.h

`#include <di/di.h>`

**Compared with libogc:** 1 new, 1 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### DI_Init

```c
int DI_Init(void);
```

### DI_LoadDVDX

```c
void DI_LoadDVDX(bool load);
```

### DI_UseCache

```c
void DI_UseCache(bool use);
```

### DI_SetInitCallback

```c
void DI_SetInitCallback(di_callback cb);
```

### DI_Mount

```c
void DI_Mount(void);
```

### DI_Close

```c
void DI_Close(void);
```

### DI_GetStatus

```c
int DI_GetStatus(void);
```

### DI_Identify

```c
int DI_Identify(DI_DriveID *id);
```

### DI_CheckDVDSupport

```c
int DI_CheckDVDSupport(void);
```

### DI_ReadDiscID

```c
int DI_ReadDiscID(u64 *id);
```

### DI_GetError

```c
int DI_GetError(uint32_t *error);
```

### DI_GetCoverRegister

```c
int DI_GetCoverRegister(uint32_t *status);
```

### DI_Reset

```c
int DI_Reset(void);
```

### DI_StopMotor

```c
int DI_StopMotor(void);
```

### DI_Eject

```c
int DI_Eject(void);
```

### DI_KillDrive

```c
int DI_KillDrive(void);
```

### DI_ReadDVD

```c
int DI_ReadDVD(void *buf, uint32_t len, uint32_t lba);
```

### DI_ReadDVDAsync

```c
int DI_ReadDVDAsync(
    void *buf,
    uint32_t len,
    uint32_t lba,
    ipccallback ipc_cb
);
```

### DI_Read

```c
int DI_Read(void *buf, u32 size, u32 offset);
```

### DI_UnencryptedRead

```c
int DI_UnencryptedRead(void *buf, u32 size, u32 offset);
```

### DI_ReadDVDConfig

```c
int DI_ReadDVDConfig(uint32_t *val, uint32_t flag);
```

### DI_ReadDVDCopyright

```c
int DI_ReadDVDCopyright(uint32_t *copyright);
```

### DI_ReadDVDDiscKey

```c
int DI_ReadDVDDiscKey(void *buf);
```

### DI_ReadDVDPhysical

```c
int DI_ReadDVDPhysical(void *buf);
```

### DI_ReadBCA

**New in libogc2**

```c
int DI_ReadBCA(void *buf);
```

### DI_ReportKey

```c
int DI_ReportKey(int keytype, uint32_t lba, void *buf);
```

### DI_OpenPartition

```c
int DI_OpenPartition(u32 offset);
```

### DI_ClosePartition

```c
int DI_ClosePartition(void);
```

## Structures

### DI_DriveID

```c
typedef struct{
    uint16_t rev;
    uint16_t dev_code;
    uint32_t rel_date;
}DI_DriveID;
```

## Types

### di_callback

```c
typedef int(* di_callback) (uint32_t status, uint32_t error);
```

### read_func

```c
typedef int(* read_func) (void *, uint32_t, uint32_t);
```

### read_func_async

```c
typedef int(* read_func_async) (void *, uint32_t, uint32_t, ipccallback);
```

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `di_fd` | `int` |  |
| `__io_wiidvd` | `DISC_INTERFACE` | Changed |

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `DVD_IDENTIFY` | `0x12` |
| `DVD_READ_DISCID` | `0x70` |
| `DVD_LOW_READ` | `0x71` |
| `DVD_WAITFORCOVERCLOSE` | `0x79` |
| `DVD_READ_PHYSICAL` | `0x80` |
| `DVD_READ_COPYRIGHT` | `0x81` |
| `DVD_READ_DISCKEY` | `0x82` |
| `DVD_GETCOVER` | `0x88` |
| `DVD_RESET` | `0x8A` |
| `DVD_OPEN_PARTITION` | `0x8B` |
| `DVD_CLOSE_PARTITION` | `0x8C` |
| `DVD_READ_UNENCRYPTED` | `0x8D` |
| `DVD_REPORTKEY` | `0xA4` |
| `DVD_READ` | `0xD0` |
| `DVD_READ_CONFIG` | `0xD1` |
| `DVD_READ_BCA` | `0xDA` |
| `DVD_GET_ERROR` | `0xE0` |
| `DVD_SET_MOTOR` | `0xE3` |
| `DVD_READY` | `0x1` |
| `DVD_INIT` | `0x2` |
| `DVD_UNKNOWN` | `0x4` |
| `DVD_NO_DISC` | `0x8` |
| `DVD_IOS_ERROR` | `0x10` |
| `DVD_D0` | `0x20` |
| `DVD_A8` | `0x40` |
| `DVD_COVER_DISC_INSERTED` | `0x02` |
| `LIBDI_MAX_RETRIES` | `16` |
| `DEVICE_TYPE_WII_DVD` | `(('W'<<24)\|('D'<<16)\|('V'<<8)\|'D')` |

## Not in libogc2

These are in libogc's `di/di.h`, but not in libogc2.

- `DI_Read_BCA()`
