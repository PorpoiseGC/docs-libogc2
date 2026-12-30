<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/dvd.h . Do not edit: change the headers, or written/. -->

# ogc/dvd.h

`#include <ogc/dvd.h>`

DVD subsystem.

Work for the drive goes through a queue. You give each command a `dvdcmdblk`, which must stay in memory until the command is done.

- **Two forms.** The plain form puts your thread to sleep until the drive is done. The `Async` form returns at once, and calls your function later from an interrupt.
- **Priority.** `Prio` functions take a priority from 0 to 3. Commands with a lower number go first. The forms without `Prio` use 2.
- **Results.** A callback gets the number of bytes moved, or `DVD_ERROR_OK` when there is nothing to count. A negative number is one of the `DVD_ERROR_*` values.
- **Buffers.** The drive writes straight to memory, so align a buffer to 32 bytes and make its length a multiple of 32. The library looks after the data cache, unless you turn that off with `DVD_SetAutoInvalidation`.

Descriptions on this page that are not in the header were written for these docs, from the library's source.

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

Stops the queue. A command that has started still finishes, and new ones wait until `DVD_Resume`.

### DVD_Resume

**New in libogc2**

```c
void DVD_Resume(void);
```

Starts the queue again after `DVD_Pause`.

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

Tells you if the drive needs a `DVD_Reset` before it can be used again.

**Returns** 1 if it does, or else 0.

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

Tells you if the drive looks ready, without sending it a command.

**Returns** 1 if it does. 0 if the cover is or was open, the disc is missing or wrong, the motor is stopped, or there was a fatal error.

### DVD_GetDriveStatus

```c
s32 DVD_GetDriveStatus(void);
```

Tells you what the drive is doing.

**Returns** one of the `DVD_STATE_*` values. `DVD_STATE_END` means that it has nothing to do, and `DVD_STATE_PAUSING` that `DVD_Pause` stopped the queue.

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
s32 DVD_ReadImmPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    void *buf,
    u32 len,
    s32 prio
);
```

Sends the drive a command of your own and reads a short answer through a register, not memory. `cmdbuf` holds the three words for the drive's command registers. `len` is at most 4 bytes. Waits until the drive is done.

**Returns** `len`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_ReadImmAsyncPrio

**New in libogc2**

```c
s32 DVD_ReadImmAsyncPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    void *buf,
    u32 len,
    dvdcbcallback cb,
    s32 prio
);
```

Does what `DVD_ReadImmPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_WriteImmPrio

**New in libogc2**

```c
s32 DVD_WriteImmPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    const void *buf,
    u32 len,
    s32 prio
);
```

Sends the drive a command of your own, with up to 4 bytes of data through a register. `cmdbuf` holds the three words for the drive's command registers. Waits until the drive is done.

**Returns** `len`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_WriteImmAsyncPrio

**New in libogc2**

```c
s32 DVD_WriteImmAsyncPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    const void *buf,
    u32 len,
    dvdcbcallback cb,
    s32 prio
);
```

Does what `DVD_WriteImmPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadDmaPrio

**New in libogc2**

```c
s32 DVD_ReadDmaPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    void *buf,
    u32 len,
    s32 prio
);
```

Sends the drive a command of your own and reads the answer into memory. `cmdbuf` holds the three words for the drive's command registers. Waits until the drive is done.

**Returns** the number of bytes read, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_ReadDmaAsyncPrio

**New in libogc2**

```c
s32 DVD_ReadDmaAsyncPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    void *buf,
    u32 len,
    dvdcbcallback cb,
    s32 prio
);
```

Does what `DVD_ReadDmaPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_WriteDmaPrio

**New in libogc2**

```c
s32 DVD_WriteDmaPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    const void *buf,
    u32 len,
    s32 prio
);
```

Sends the drive a command of your own, with data from memory. `cmdbuf` holds the three words for the drive's command registers. Waits until the drive is done.

**Returns** the number of bytes written, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_WriteDmaAsyncPrio

**New in libogc2**

```c
s32 DVD_WriteDmaAsyncPrio(
    dvdcmdblk *block,
    const dvdcmdbuf cmdbuf,
    const void *buf,
    u32 len,
    dvdcbcallback cb,
    s32 prio
);
```

Does what `DVD_WriteDmaPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GcodeRead

**New in libogc2**

```c
s32 DVD_GcodeRead(dvdcmdblk *block, void *buf, u32 len, u32 offset);
```

Reads from the SD card of a GC Loader. `len` is in bytes, but `offset` is in blocks of 512 bytes. Waits until the drive is done.

**Returns** the number of bytes read, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GcodeReadAsync

**New in libogc2**

```c
s32 DVD_GcodeReadAsync(
    dvdcmdblk *block,
    void *buf,
    u32 len,
    u32 offset,
    dvdcbcallback cb
);
```

Does what `DVD_GcodeRead` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GcodeWrite

**New in libogc2**

```c
s32 DVD_GcodeWrite(dvdcmdblk *block, const void *buf, u32 len, u32 offset);
```

Writes to the SD card of a GC Loader. Both `len` and `offset` are in blocks of 512 bytes. Waits until the drive is done.

**Returns** the number of blocks written, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GcodeWriteAsync

**New in libogc2**

```c
s32 DVD_GcodeWriteAsync(
    dvdcmdblk *block,
    const void *buf,
    u32 len,
    u32 offset,
    dvdcbcallback cb
);
```

Does what `DVD_GcodeWrite` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetCmdBlockStatus

**Changed from libogc**

```c
s32 DVD_GetCmdBlockStatus(const dvdcmdblk *block);
```

In libogc:

```c
s32 DVD_GetCmdBlockStatus(dvdcmdblk *block);
```

Tells you how far a command is. `DVD_STATE_COVER_CLOSED` is reported as `DVD_STATE_BUSY`.

**Returns** one of the `DVD_STATE_*` values.

### DVD_SpinUpDrive

```c
s32 DVD_SpinUpDrive(dvdcmdblk *block);
```

Resets the drive's registers and starts the motor. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_SpinUpDriveAsync

```c
s32 DVD_SpinUpDriveAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_SpinUpDrive` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_Inquiry

```c
s32 DVD_Inquiry(dvdcmdblk *block, dvddrvinfo *info);
```

Asks the drive for its version and release date, and puts them in `info`. Waits until the drive is done.

**Returns** the size of the answer, 32 bytes, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_InquiryAsync

```c
s32 DVD_InquiryAsync(dvdcmdblk *block, dvddrvinfo *info, dvdcbcallback cb);
```

Does what `DVD_Inquiry` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_StopMotor

**New in libogc2**

```c
s32 DVD_StopMotor(dvdcmdblk *block);
```

Stops the motor. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_StopMotorAsync

**New in libogc2**

```c
s32 DVD_StopMotorAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_StopMotor` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadAbsPrio

**New in libogc2**

```c
s32 DVD_ReadAbsPrio(
    dvdcmdblk *block,
    void *buf,
    u32 len,
    s64 offset,
    s32 prio
);
```

Reads `len` bytes, starting `offset` bytes from the start of the disc. Waits until the drive is done.

It refuses an `offset` below 0, or at 8,511,160,320 or above.

**Returns** the number of bytes read, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_ReadAbsAsyncPrio

```c
s32 DVD_ReadAbsAsyncPrio(
    dvdcmdblk *block,
    void *buf,
    u32 len,
    s64 offset,
    dvdcbcallback cb,
    s32 prio
);
```

Does what `DVD_ReadAbsPrio` does, but returns at once and calls `cb` when it is done. It does not check `offset`.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadAbsAsyncForBS

```c
s32 DVD_ReadAbsAsyncForBS(
    dvdcmdblk *block,
    void *buf,
    u32 len,
    s64 offset,
    dvdcbcallback cb
);
```

Reads like `DVD_ReadAbsAsync`, with its own command number inside the library. It is meant for programs that start a disc.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_SeekAbsPrio

**New in libogc2**

```c
s32 DVD_SeekAbsPrio(dvdcmdblk *block, s64 offset, s32 prio);
```

Moves the drive's head to `offset` bytes from the start of the disc, so that a later read there starts sooner. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_SeekAbsAsyncPrio

```c
s32 DVD_SeekAbsAsyncPrio(
    dvdcmdblk *block,
    s64 offset,
    dvdcbcallback cb,
    s32 prio
);
```

Does what `DVD_SeekAbsPrio` does, but returns at once and calls `cb` when it is done. It does not check `offset`.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_CancelAsync

**New in libogc2**

```c
s32 DVD_CancelAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Cancels a command. A waiting command leaves the queue, and a read that has started is broken off. The command's own callback gets `DVD_ERROR_CANCELED`, then `cb` gets `DVD_ERROR_OK`. `cb` may be `NULL`.

**Returns** 1, or 0 if it could not cancel, for example because another cancel is not done yet.

### DVD_CancelAllAsync

```c
s32 DVD_CancelAllAsync(dvdcbcallback cb);
```

Cancels every command in the queue, and the one that has started. `cb` is called once, at the end.

**Returns** 1, or 0 if it could not cancel the command that has started.

### DVD_PrepareStreamAbs

**New in libogc2**

```c
s32 DVD_PrepareStreamAbs(dvdcmdblk *block, u32 len, s64 offset);
```

Starts streamed audio from the disc. Both `len` and `offset` are in bytes, and must be multiples of 32,768. Waits until the drive is done.

Do not use it while a stream that was told to stop at its end is still playing. The drive then ignores the request, and this function keeps waiting. Use `DVD_PrepareStreamAbsAsync`.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_PrepareStreamAbsAsync

**New in libogc2**

```c
s32 DVD_PrepareStreamAbsAsync(
    dvdcmdblk *block,
    u32 len,
    s64 offset,
    dvdcbcallback cb
);
```

Does what `DVD_PrepareStreamAbs` does, but returns at once and calls `cb` when it is done. `cb` gets `DVD_ERROR_IGNORED` if a stream that was told to stop at its end is still playing.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_CancelStream

**New in libogc2**

```c
s32 DVD_CancelStream(dvdcmdblk *block);
```

Stops streamed audio at once. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_CancelStreamAsync

**New in libogc2**

```c
s32 DVD_CancelStreamAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_CancelStream` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_StopStreamAtEnd

```c
s32 DVD_StopStreamAtEnd(dvdcmdblk *block);
```

Lets streamed audio play to its end, then stops it. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_StopStreamAtEndAsync

```c
s32 DVD_StopStreamAtEndAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_StopStreamAtEnd` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamErrorStatus

**New in libogc2**

```c
s32 DVD_GetStreamErrorStatus(dvdcmdblk *block);
```

Asks the drive for the state of streamed audio. Waits until the drive is done.

**Returns** the drive's answer, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamErrorStatusAsync

**New in libogc2**

```c
s32 DVD_GetStreamErrorStatusAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_GetStreamErrorStatus` does, but returns at once and calls `cb` when it is done. `cb` gets the answer as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamPlayAddr

**New in libogc2**

```c
s32 DVD_GetStreamPlayAddr(dvdcmdblk *block);
```

Asks the drive where on the disc streamed audio is playing. Waits until the drive is done.

**Returns** the place, in bytes from the start of the disc, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamPlayAddrAsync

**New in libogc2**

```c
s32 DVD_GetStreamPlayAddrAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_GetStreamPlayAddr` does, but returns at once and calls `cb` when it is done. `cb` gets the place as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamStartAddr

**New in libogc2**

```c
s32 DVD_GetStreamStartAddr(dvdcmdblk *block);
```

Asks the drive where on the disc the current stream starts. Waits until the drive is done.

**Returns** the place, in bytes from the start of the disc, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamStartAddrAsync

**New in libogc2**

```c
s32 DVD_GetStreamStartAddrAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_GetStreamStartAddr` does, but returns at once and calls `cb` when it is done. `cb` gets the place as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamLength

**New in libogc2**

```c
s32 DVD_GetStreamLength(dvdcmdblk *block);
```

Asks the drive how long the current stream is. Waits until the drive is done.

**Returns** the drive's answer, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamLengthAsync

**New in libogc2**

```c
s32 DVD_GetStreamLengthAsync(dvdcmdblk *block, dvdcbcallback cb);
```

Does what `DVD_GetStreamLength` does, but returns at once and calls `cb` when it is done. `cb` gets the answer as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadDiskID

```c
s32 DVD_ReadDiskID(dvdcmdblk *block, dvddiskid *id, dvdcbcallback cb);
```

Reads the first 32 bytes of the disc, which say which game it is, into `id`. Calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 if `block` or `id` is `NULL`.

### DVD_SetAutoInvalidation

```c
u32 DVD_SetAutoInvalidation(u32 auto_inv);
```

Says if the library looks after the data cache for buffers that you give it. It does so unless you turn it off with 0. Then call `DCInvalidateRange` before a read, and `DCStoreRange` before a write, yourself.

**Returns** the old setting.

### DVD_GetCurrentDiskID

```c
dvddiskid *DVD_GetCurrentDiskID(void);
```

Gives the ID of the disc that `DVD_Mount` found.

**Returns** a pointer to it. It is not `NULL` when there is no disc.

### DVD_GetDriveInfo

```c
dvddrvinfo *DVD_GetDriveInfo(void);
```

## Macros

### DVD_ReadImm

**New in libogc2**

```c
#define DVD_ReadImm(block, cmdbuf, buf, len) DVD_ReadImmPrio(block,cmdbuf,buf,len,2)
```

Calls `DVD_ReadImmPrio` with priority 2.

### DVD_ReadImmAsync

**New in libogc2**

```c
#define DVD_ReadImmAsync(block, cmdbuf, buf, len, cb) DVD_ReadImmAsyncPrio(block,cmdbuf,buf,len,cb,2)
```

Calls `DVD_ReadImmAsyncPrio` with priority 2.

### DVD_WriteImm

**New in libogc2**

```c
#define DVD_WriteImm(block, cmdbuf, buf, len) DVD_WriteImmPrio(block,cmdbuf,buf,len,2)
```

Calls `DVD_WriteImmPrio` with priority 2.

### DVD_WriteImmAsync

**New in libogc2**

```c
#define DVD_WriteImmAsync(block, cmdbuf, buf, len, cb) DVD_WriteImmAsyncPrio(block,cmdbuf,buf,len,cb,2)
```

Calls `DVD_WriteImmAsyncPrio` with priority 2.

### DVD_ReadDma

**New in libogc2**

```c
#define DVD_ReadDma(block, cmdbuf, buf, len) DVD_ReadDmaPrio(block,cmdbuf,buf,len,2)
```

Calls `DVD_ReadDmaPrio` with priority 2.

### DVD_ReadDmaAsync

**New in libogc2**

```c
#define DVD_ReadDmaAsync(block, cmdbuf, buf, len, cb) DVD_ReadDmaAsyncPrio(block,cmdbuf,buf,len,cb,2)
```

Calls `DVD_ReadDmaAsyncPrio` with priority 2.

### DVD_WriteDma

**New in libogc2**

```c
#define DVD_WriteDma(block, cmdbuf, buf, len) DVD_WriteDmaPrio(block,cmdbuf,buf,len,2)
```

Calls `DVD_WriteDmaPrio` with priority 2.

### DVD_WriteDmaAsync

**New in libogc2**

```c
#define DVD_WriteDmaAsync(block, cmdbuf, buf, len, cb) DVD_WriteDmaAsyncPrio(block,cmdbuf,buf,len,cb,2)
```

Calls `DVD_WriteDmaAsyncPrio` with priority 2.

### DVD_ReadAbs

**New in libogc2**

```c
#define DVD_ReadAbs(block, buf, len, offset) DVD_ReadAbsPrio(block,buf,len,offset,2)
```

Calls `DVD_ReadAbsPrio` with priority 2.

### DVD_ReadAbsAsync

**New in libogc2**

```c
#define DVD_ReadAbsAsync(block, buf, len, offset, cb) DVD_ReadAbsAsyncPrio(block,buf,len,offset,cb,2)
```

Calls `DVD_ReadAbsAsyncPrio` with priority 2.

### DVD_SeekAbs

**New in libogc2**

```c
#define DVD_SeekAbs(block, offset) DVD_SeekAbsPrio(block,offset,2)
```

Calls `DVD_SeekAbsPrio` with priority 2.

### DVD_SeekAbsAsync

**New in libogc2**

```c
#define DVD_SeekAbsAsync(block, offset, cb) DVD_SeekAbsAsyncPrio(block,offset,cb,2)
```

Calls `DVD_SeekAbsAsyncPrio` with priority 2.

### DVD_SetUserData

```c
#define DVD_SetUserData(block, data) ((block)->usrdata = (data))
```

Keeps a pointer of your own in the command block, to use in the callback.

### DVD_GetUserData

```c
#define DVD_GetUserData(block) ((block)->usrdata)
```

## Structures

### dvddiskid

**Changed from libogc**

```c
struct _dvddiskid {
    char gamename[4];
    char company[2];
    u8 disknum;
    u8 gamever;
    u8 streaming;
    u8 streambufsize;
    u8 pad[18];
    u32 magic;
};
typedef struct _dvddiskid dvddiskid;
```

In libogc:

```c
struct _dvddiskid {
    s8 gamename[4];
    s8 company[2];
    u8 disknum;
    u8 gamever;
    u8 streaming;
    u8 streambufsize;
    u8 pad[22];
};
typedef struct _dvddiskid dvddiskid;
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
struct _dvdcmdblk {
    lwp_node node;
    u32 cmd;
    s32 state;
    union {
        struct {
            s64 offset;
            u32 len;
            void *buf;
        };
        struct {
            dvdcmdbuf cmdbuf;
            u32 immbuf;
        };
    };
    u32 currtxsize;
    u32 txdsize;
    dvddiskid *id;
    dvdcbcallback cb;
    void *usrdata;
};
typedef struct _dvdcmdblk dvdcmdblk;
```

In libogc:

```c
struct _dvdcmdblk {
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
};
typedef struct _dvdcmdblk dvdcmdblk;
```

forward typedef for struct [`_dvdcmdblk`](#dvdcmdblk)

This structure is used internally to control the requested operation.

### dvddrvinfo

```c
struct _dvddrvinfo {
    u16 rev_level;
    u16 dev_code;
    u32 rel_date;
    u8 pad[24];
};
typedef struct _dvddrvinfo dvddrvinfo;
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
struct _dvdfileinfo {
    dvdcmdblk block;
    u32 addr;
    u32 len;
    dvdcallback cb;
};
typedef struct _dvdfileinfo dvdfileinfo;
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
