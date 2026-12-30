<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/dvdlow.h . Do not edit: change the headers, or written/. -->

# ogc/dvdlow.h

`#include <ogc/dvdlow.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### DVD_LowReset

**New in libogc2**

```c
void DVD_LowReset(u32 reset_mode);
```

### DVD_LowSetResetCoverCallback

**New in libogc2**

```c
dvdcallbacklow DVD_LowSetResetCoverCallback(dvdcallbacklow cb);
```

### DVD_LowBreak

**New in libogc2**

```c
s32 DVD_LowBreak(void);
```

### DVD_LowClearCallback

**New in libogc2**

```c
dvdcallbacklow DVD_LowClearCallback(void);
```

### DVD_LowSeek

**New in libogc2**

```c
s32 DVD_LowSeek(s64 offset, dvdcallbacklow cb);
```

### DVD_LowRead

**New in libogc2**

```c
s32 DVD_LowRead(void *buf, u32 len, s64 offset, dvdcallbacklow cb);
```

### DVD_LowReadDiskID

**New in libogc2**

```c
s32 DVD_LowReadDiskID(dvddiskid *diskID, dvdcallbacklow cb);
```

### DVD_LowRequestError

**New in libogc2**

```c
s32 DVD_LowRequestError(dvdcallbacklow cb);
```

### DVD_LowStopMotor

**New in libogc2**

```c
s32 DVD_LowStopMotor(dvdcallbacklow cb);
```

### DVD_LowInquiry

**New in libogc2**

```c
s32 DVD_LowInquiry(dvddrvinfo *info, dvdcallbacklow cb);
```

### DVD_LowWaitCoverClose

**New in libogc2**

```c
s32 DVD_LowWaitCoverClose(dvdcallbacklow cb);
```

### DVD_LowGetCoverStatus

**New in libogc2**

```c
s32 DVD_LowGetCoverStatus(void);
```

### DVD_LowAudioStream

**New in libogc2**

```c
s32 DVD_LowAudioStream(u32 subcmd, u32 len, s64 offset, dvdcallbacklow cb);
```

### DVD_LowAudioBufferConfig

**New in libogc2**

```c
s32 DVD_LowAudioBufferConfig(s32 enable, u32 size, dvdcallbacklow cb);
```

### DVD_LowRequestAudioStatus

**New in libogc2**

```c
s32 DVD_LowRequestAudioStatus(u32 subcmd, dvdcallbacklow cb);
```

### DVD_LowEnableExtensions

**New in libogc2**

```c
s32 DVD_LowEnableExtensions(u8 enable, dvdcallbacklow cb);
```

### DVD_LowSpinMotor

**New in libogc2**

```c
s32 DVD_LowSpinMotor(u32 mode, dvdcallbacklow cb);
```

### DVD_LowSetStatus

**New in libogc2**

```c
s32 DVD_LowSetStatus(u32 status, dvdcallbacklow cb);
```

### DVD_LowUnlockDrive

**New in libogc2**

```c
s32 DVD_LowUnlockDrive(dvdcallbacklow cb);
```

### DVD_LowPatchDriveCode

**New in libogc2**

```c
s32 DVD_LowPatchDriveCode(dvdcallbacklow cb);
```

### DVD_LowSpinUpDrive

**New in libogc2**

```c
s32 DVD_LowSpinUpDrive(dvdcallbacklow cb);
```

### DVD_LowControlMotor

**New in libogc2**

```c
s32 DVD_LowControlMotor(u32 mode, dvdcallbacklow cb);
```

### DVD_LowFuncCall

**New in libogc2**

```c
s32 DVD_LowFuncCall(u32 address, dvdcallbacklow cb);
```

### DVD_LowReadmem

**New in libogc2**

```c
s32 DVD_LowReadmem(u32 address, void *buffer, dvdcallbacklow cb);
```

### DVD_LowSetGCMOffset

**New in libogc2**

```c
s32 DVD_LowSetGCMOffset(s64 offset, dvdcallbacklow cb);
```

### DVD_LowSetOffset

**New in libogc2**

```c
s32 DVD_LowSetOffset(s64 offset, dvdcallbacklow cb);
```

### DVD_LowReadImm

**New in libogc2**

```c
s32 DVD_LowReadImm(dvdcmdbuf cmdbuf, dvdcallbacklow cb);
```

### DVD_LowWriteImm

**New in libogc2**

```c
s32 DVD_LowWriteImm(dvdcmdbuf cmdbuf, u32 immbuf, dvdcallbacklow cb);
```

### DVD_LowReadDma

**New in libogc2**

```c
s32 DVD_LowReadDma(dvdcmdbuf cmdbuf, void *buf, u32 len, dvdcallbacklow cb);
```

### DVD_LowWriteDma

**New in libogc2**

```c
s32 DVD_LowWriteDma(dvdcmdbuf cmdbuf, void *buf, u32 len, dvdcallbacklow cb);
```

### DVD_LowGcodeRead

**New in libogc2**

```c
s32 DVD_LowGcodeRead(void *buf, u32 len, u32 offset, dvdcallbacklow cb);
```

### DVD_LowGcodeWriteBuffer

**New in libogc2**

```c
s32 DVD_LowGcodeWriteBuffer(void *buf, u32 len, dvdcallbacklow cb);
```

### DVD_LowGcodeWrite

**New in libogc2**

```c
s32 DVD_LowGcodeWrite(u32 len, u32 offset, dvdcallbacklow cb);
```

## Types

### dvdcallbacklow

**New in libogc2**

```c
typedef void(* dvdcallbacklow) (s32 result);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `DVD_COVER_RESET` | `0` | New |
| `DVD_COVER_OPEN` | `1` | New |
| `DVD_COVER_CLOSED` | `2` | New |
