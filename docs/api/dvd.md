<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/dvd.h

`#include <ogc/dvd.h>`

DVD subsystem.

**Compared with libogc:** 48 new, 5 changed, 2 [no longer there](#not-in-libogc2).

## Functions

### DVD_Init

```c
void DVD_Init(void);
```

Initializes the DVD subsystem.

You must call this function before calling any other DVD function

### DVD_Pause

```c
void DVD_Pause(void);
```

### DVD_Resume

**New in libogc2**

```c
void DVD_Resume(void);
```

### DVD_Reset

```c
void DVD_Reset(u32 reset_mode);
```

Performs a reset of the drive and FW respectively.

| Parameter | Meaning |
| --- | --- |
| `reset_mode` | [type](#dvd-reset-modes) of reset |

### DVD_ResetRequired

**New in libogc2**

```c
u32 DVD_ResetRequired(void);
```

### DVD_Mount

```c
s32 DVD_Mount(void);
```

Mounts the DVD drive.

This is a synchronous version of [`DVD_MountAsync()`](#dvd_mountasync).

### DVD_CheckDisk

**New in libogc2**

```c
s32 DVD_CheckDisk(void);
```

### DVD_GetDriveStatus

```c
s32 DVD_GetDriveStatus(void);
```

### DVD_MountAsync

```c
s32 DVD_MountAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Mounts the DVD drive.

You **must** call this function in order to access the DVD.

Following tasks are performed:

- Issue a hard reset to the drive.
- Turn on drive's debug mode.
- Patch drive's FW.
- Enable extensions.
- Read disc ID
  The patch code and procedure was taken from the gc-linux DVD device driver.

| Parameter | Meaning |
| --- | --- |
| `block` | pointer to a dvdcmdblk structure used to process the operation |
| `cb` | callback to be invoked upon completion of operation |

### DVD_ControlDrive

```c
s32 DVD_ControlDrive(dvdcmdblk *block, u32 cmd);
```

Controls the drive's motor and behavior.

This is a synchronous version of [`DVD_ControlDriveAsync()`](#dvd_controldriveasync).

| Parameter | Meaning |
| --- | --- |
| `block` | pointer to a dvdcmdblk structure used to process the operation |
| `cmd` | [command](#dvd-motor-control-modes) to control the drive. |

### DVD_ControlDriveAsync

```c
s32 DVD_ControlDriveAsync(dvdcmdblk *block, u32 cmd, dvdcbcallback cb);
```

Controls the drive's motor and behavior.

| Parameter | Meaning |
| --- | --- |
| `block` | pointer to a dvdcmdblk structure used to process the operation |
| `cmd` | [command](#dvd-motor-control-modes) to control the drive. |
| `cb` | callback to be invoked upon completion of operation. |

### DVD_SetGCMOffset

```c
s32 DVD_SetGCMOffset(dvdcmdblk *block, s64 offset);
```

Sets the offset to the GCM. Used for multigame discs.

This is a synchronous version of [`DVD_SetGCMOffsetAsync()`](#dvd_setgcmoffsetasync).

| Parameter | Meaning |
| --- | --- |
| `block` | pointer to a dvdcmdblk structure used to process the operation |
| `offset` | offset to the GCM on disc. |

**Returns** dvd error code

### DVD_SetGCMOffsetAsync

```c
s32 DVD_SetGCMOffsetAsync(dvdcmdblk *block, s64 offset, dvdcbcallback cb);
```

Sets the offset to the GCM. Used for multigame discs.

This is a synchronous version of [`DVD_SetGCMOffsetAsync()`](#dvd_setgcmoffsetasync).

| Parameter | Meaning |
| --- | --- |
| `block` | pointer to a dvdcmdblk structure used to process the operation |
| `offset` | offset to the GCM on disc. |
| `cb` | callback to be invoked upon completion of operation. |

**Returns** dvd error code

### DVD_ReadImmPrio

**New in libogc2**

```c
s32 DVD_ReadImmPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, void *buf, u32 len, s32 prio);
```

### DVD_ReadImmAsyncPrio

**New in libogc2**

```c
s32 DVD_ReadImmAsyncPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, void *buf, u32 len, dvdcbcallback cb, s32 prio);
```

### DVD_WriteImmPrio

**New in libogc2**

```c
s32 DVD_WriteImmPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, const void *buf, u32 len, s32 prio);
```

### DVD_WriteImmAsyncPrio

**New in libogc2**

```c
s32 DVD_WriteImmAsyncPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, const void *buf, u32 len, dvdcbcallback cb, s32 prio);
```

### DVD_ReadDmaPrio

**New in libogc2**

```c
s32 DVD_ReadDmaPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, void *buf, u32 len, s32 prio);
```

### DVD_ReadDmaAsyncPrio

**New in libogc2**

```c
s32 DVD_ReadDmaAsyncPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, void *buf, u32 len, dvdcbcallback cb, s32 prio);
```

### DVD_WriteDmaPrio

**New in libogc2**

```c
s32 DVD_WriteDmaPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, const void *buf, u32 len, s32 prio);
```

### DVD_WriteDmaAsyncPrio

**New in libogc2**

```c
s32 DVD_WriteDmaAsyncPrio(dvdcmdblk *block, const dvdcmdbuf cmdbuf, const void *buf, u32 len, dvdcbcallback cb, s32 prio);
```

### DVD_GcodeRead

**New in libogc2**

```c
s32 DVD_GcodeRead(dvdcmdblk *block, void *buf, u32 len, u32 offset);
```

### DVD_GcodeReadAsync

**New in libogc2**

```c
s32 DVD_GcodeReadAsync(dvdcmdblk *block, void *buf, u32 len, u32 offset, dvdcbcallback cb);
```

### DVD_GcodeWrite

**New in libogc2**

```c
s32 DVD_GcodeWrite(dvdcmdblk *block, const void *buf, u32 len, u32 offset);
```

### DVD_GcodeWriteAsync

**New in libogc2**

```c
s32 DVD_GcodeWriteAsync(dvdcmdblk *block, const void *buf, u32 len, u32 offset, dvdcbcallback cb);
```

### DVD_GetCmdBlockStatus

**Changed from libogc**

```c
s32 DVD_GetCmdBlockStatus(const dvdcmdblk *block);
```

In libogc:

```c
s32 DVD_GetCmdBlockStatus(dvdcmdblk *block);
```

### DVD_SpinUpDrive

```c
s32 DVD_SpinUpDrive(dvdcmdblk *block);
```

### DVD_SpinUpDriveAsync

```c
s32 DVD_SpinUpDriveAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_Inquiry

```c
s32 DVD_Inquiry(dvdcmdblk *block, dvddrvinfo *info);
```

### DVD_InquiryAsync

```c
s32 DVD_InquiryAsync(dvdcmdblk *block, dvddrvinfo *info, dvdcbcallback cb);
```

### DVD_StopMotor

**New in libogc2**

```c
s32 DVD_StopMotor(dvdcmdblk *block);
```

### DVD_StopMotorAsync

**New in libogc2**

```c
s32 DVD_StopMotorAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_ReadAbsPrio

**New in libogc2**

```c
s32 DVD_ReadAbsPrio(dvdcmdblk *block, void *buf, u32 len, s64 offset, s32 prio);
```

### DVD_ReadAbsAsyncPrio

```c
s32 DVD_ReadAbsAsyncPrio(dvdcmdblk *block, void *buf, u32 len, s64 offset, dvdcbcallback cb, s32 prio);
```

### DVD_ReadAbsAsyncForBS

```c
s32 DVD_ReadAbsAsyncForBS(dvdcmdblk *block, void *buf, u32 len, s64 offset, dvdcbcallback cb);
```

### DVD_SeekAbsPrio

**New in libogc2**

```c
s32 DVD_SeekAbsPrio(dvdcmdblk *block, s64 offset, s32 prio);
```

### DVD_SeekAbsAsyncPrio

```c
s32 DVD_SeekAbsAsyncPrio(dvdcmdblk *block, s64 offset, dvdcbcallback cb, s32 prio);
```

### DVD_CancelAsync

**New in libogc2**

```c
s32 DVD_CancelAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_CancelAllAsync

```c
s32 DVD_CancelAllAsync(dvdcbcallback cb);
```

### DVD_PrepareStreamAbs

**New in libogc2**

```c
s32 DVD_PrepareStreamAbs(dvdcmdblk *block, u32 len, s64 offset);
```

### DVD_PrepareStreamAbsAsync

**New in libogc2**

```c
s32 DVD_PrepareStreamAbsAsync(dvdcmdblk *block, u32 len, s64 offset, dvdcbcallback cb);
```

### DVD_CancelStream

**New in libogc2**

```c
s32 DVD_CancelStream(dvdcmdblk *block);
```

### DVD_CancelStreamAsync

**New in libogc2**

```c
s32 DVD_CancelStreamAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_StopStreamAtEnd

```c
s32 DVD_StopStreamAtEnd(dvdcmdblk *block);
```

### DVD_StopStreamAtEndAsync

```c
s32 DVD_StopStreamAtEndAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_GetStreamErrorStatus

**New in libogc2**

```c
s32 DVD_GetStreamErrorStatus(dvdcmdblk *block);
```

### DVD_GetStreamErrorStatusAsync

**New in libogc2**

```c
s32 DVD_GetStreamErrorStatusAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_GetStreamPlayAddr

**New in libogc2**

```c
s32 DVD_GetStreamPlayAddr(dvdcmdblk *block);
```

### DVD_GetStreamPlayAddrAsync

**New in libogc2**

```c
s32 DVD_GetStreamPlayAddrAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_GetStreamStartAddr

**New in libogc2**

```c
s32 DVD_GetStreamStartAddr(dvdcmdblk *block);
```

### DVD_GetStreamStartAddrAsync

**New in libogc2**

```c
s32 DVD_GetStreamStartAddrAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_GetStreamLength

**New in libogc2**

```c
s32 DVD_GetStreamLength(dvdcmdblk *block);
```

### DVD_GetStreamLengthAsync

**New in libogc2**

```c
s32 DVD_GetStreamLengthAsync(dvdcmdblk *block, dvdcbcallback cb);
```

### DVD_ReadDiskID

```c
s32 DVD_ReadDiskID(dvdcmdblk *block, dvddiskid *id, dvdcbcallback cb);
```

### DVD_SetAutoInvalidation

```c
u32 DVD_SetAutoInvalidation(u32 auto_inv);
```

### DVD_GetCurrentDiskID

```c
dvddiskid *DVD_GetCurrentDiskID(void);
```

### DVD_GetDriveInfo

```c
dvddrvinfo *DVD_GetDriveInfo(void);
```

## Macros

### DVD_ReadImm

**New in libogc2**

```c
#define DVD_ReadImm(block, cmdbuf, buf, len)
```

### DVD_ReadImmAsync

**New in libogc2**

```c
#define DVD_ReadImmAsync(block, cmdbuf, buf, len, cb)
```

### DVD_WriteImm

**New in libogc2**

```c
#define DVD_WriteImm(block, cmdbuf, buf, len)
```

### DVD_WriteImmAsync

**New in libogc2**

```c
#define DVD_WriteImmAsync(block, cmdbuf, buf, len, cb)
```

### DVD_ReadDma

**New in libogc2**

```c
#define DVD_ReadDma(block, cmdbuf, buf, len)
```

### DVD_ReadDmaAsync

**New in libogc2**

```c
#define DVD_ReadDmaAsync(block, cmdbuf, buf, len, cb)
```

### DVD_WriteDma

**New in libogc2**

```c
#define DVD_WriteDma(block, cmdbuf, buf, len)
```

### DVD_WriteDmaAsync

**New in libogc2**

```c
#define DVD_WriteDmaAsync(block, cmdbuf, buf, len, cb)
```

### DVD_ReadAbs

**New in libogc2**

```c
#define DVD_ReadAbs(block, buf, len, offset)
```

### DVD_ReadAbsAsync

**New in libogc2**

```c
#define DVD_ReadAbsAsync(block, buf, len, offset, cb)
```

### DVD_SeekAbs

**New in libogc2**

```c
#define DVD_SeekAbs(block, offset)
```

### DVD_SeekAbsAsync

**New in libogc2**

```c
#define DVD_SeekAbsAsync(block, offset, cb)
```

### DVD_SetUserData

```c
#define DVD_SetUserData(block, data)
```

### DVD_GetUserData

```c
#define DVD_GetUserData(block)
```

## Structures

### dvddiskid

**Changed from libogc**

```c
typedef struct _dvddiskid {
    char gamename[4];
    char company[2];
    u8 disknum;
    u8 gamever;
    u8 streaming;
    u8 streambufsize;
    u8 pad[18];
    u32 magic;
} dvddiskid;
```

In libogc:

```c
typedef struct _dvddiskid {
    s8 gamename[4];
    s8 company[2];
    u8 disknum;
    u8 gamever;
    u8 streaming;
    u8 streambufsize;
    u8 pad[22];
} dvddiskid;
```

forward typedef for struct [`_dvddiskid`](#dvddiskid)

This structure holds the game vendors copyright informations. Additionally it holds certain parameters for audiocontrol and multidisc support.

| Field | Meaning |
| --- | --- |
| `gamename` | vendors game key |
| `company` | vendors company key |
| `disknum` | number of disc when multidisc support is used. |
| `gamever` | version of game |
| `streaming` | flag to control audio streaming |
| `streambufsize` | size of buffer used for audio streaming |
| `pad` | padding |
| `magic` | magic number |

### dvdcmdblk

**Changed from libogc**

```c
typedef struct _dvdcmdblk {
    lwp_node node;
    u32 cmd;
    s32 state;
    s64 offset;
    u32 len;
    void *buf;
    dvdcmdbuf cmdbuf;
    u32 immbuf;
    union _dvdcmdblk ;
    u32 currtxsize;
    u32 txdsize;
    dvddiskid *id;
    dvdcbcallback cb;
    void *usrdata;
} dvdcmdblk;
```

In libogc:

```c
typedef struct _dvdcmdblk {
    lwp_node node;
    u32 cmd;
    s32 state;
    s64 offset;
    u32 len;
    void *buf;
    u32 currtxsize;
    u32 txdsize;
    dvddiskid *id;
    dvdcbcallback cb;
    void *usrdata;
} dvdcmdblk;
```

forward typedef for struct [`_dvdcmdblk`](#dvdcmdblk)

This structure is used internally to control the requested operation.

### dvddrvinfo

```c
typedef struct _dvddrvinfo {
    u16 rev_level;
    u16 dev_code;
    u32 rel_date;
    u8 pad[24];
} dvddrvinfo;
```

forward typedef for struct [`_dvddrvinfo`](#dvddrvinfo)

This structure structure holds the drive version infromation. Use [`DVD_Inquiry()`](#dvd_inquiry) to retrieve this information.

| Field | Meaning |
| --- | --- |
| `dev_code` | device code |
| `rel_date` | release date |
| `pad` | padding |

### dvdfileinfo

```c
typedef struct _dvdfileinfo {
    dvdcmdblk block;
    u32 addr;
    u32 len;
    dvdcallback cb;
} dvdfileinfo;
```

forward typedef for struct [`_dvdfileinfo`](#dvdfileinfo)

This structure is used internally to control the requested file operation.

## Types

### dvdcbcallback

```c
typedef void(* dvdcbcallback) (s32 result, dvdcmdblk *block);
```

function pointer typedef for the user's operations callback

### dvdcmdbuf

**New in libogc2**

```c
typedef u32 dvdcmdbuf[3];
```

command buffer for user operations

### dvdcallback

```c
typedef void(* dvdcallback) (s32 result, dvdfileinfo *info);
```

function pointer typedef for the user's DVD operation callback

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `__io_gcdvd` | `DISC_INTERFACE` | Changed |
| `__io_gcode` | `DISC_INTERFACE` | New |

## Constants

### DVD state codes

| Name | Value | Compared |
| --- | --- | --- |
| `DVD_STATE_FATAL_ERROR` | `-1` |  |
| `DVD_STATE_END` | `0` |  |
| `DVD_STATE_BUSY` | `1` |  |
| `DVD_STATE_WAITING` | `2` |  |
| `DVD_STATE_COVER_CLOSED` | `3` |  |
| `DVD_STATE_NO_DISK` | `4` |  |
| `DVD_STATE_COVER_OPEN` | `5` |  |
| `DVD_STATE_WRONG_DISK` | `6` |  |
| `DVD_STATE_MOTOR_STOPPED` | `7` |  |
| `DVD_STATE_PAUSING` | `8` | New |
| `DVD_STATE_IGNORED` | `9` | Was `8` |
| `DVD_STATE_CANCELED` | `10` |  |
| `DVD_STATE_RETRY` | `11` |  |
| `DVD_ERROR_OK` | `0` |  |
| `DVD_ERROR_FATAL` | `-1` |  |
| `DVD_ERROR_IGNORED` | `-2` |  |
| `DVD_ERROR_CANCELED` | `-3` |  |
| `DVD_ERROR_COVER_CLOSED` | `-4` |  |

### DVD reset modes

| Name | Value | Meaning |
| --- | --- | --- |
| `DVD_RESETHARD` | `0` | Performs a hard reset. Complete new boot of FW. |
| `DVD_RESETSOFT` | `1` | Performs a soft reset. FW restart and drive spinup |
| `DVD_RESETNONE` | `2` | Only initiate DI registers |

### DVD motor control modes

| Name | Value | Meaning |
| --- | --- | --- |
| `DVD_SPINMOTOR_DOWN` | `0x00000000` | Stop DVD drive |
| `DVD_SPINMOTOR_UP` | `0x00000100` | Start DVD drive |
| `DVD_SPINMOTOR_ACCEPT` | `0x00004000` | Force DVD to accept the disk |
| `DVD_SPINMOTOR_CHECKDISK` | `0x00008000` | Force DVD to perform a disc check |

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `DEVICE_TYPE_GAMECUBE_DVD` | `(('G'<<24)\|('D'<<16)\|('V'<<8)\|'D')` |  |
| `DEVICE_TYPE_GAMECUBE_GCODE` | `(('G'<<24)\|('C'<<16)\|('L'<<8)\|'D')` | New |

## Not in libogc2

These are in libogc's `ogc/dvd.h`, but not in libogc2.

- `DVD_ReadPrio()`
- `DVD_SeekPrio()`
