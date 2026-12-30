<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/mic.h . Do not edit: change the headers, or written/. -->

# ogc/mic.h

`#include <ogc/mic.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### MIC_Init

**New in libogc2**

```c
void MIC_Init(void);
```

### MIC_ProbeEx

**New in libogc2**

```c
s32 MIC_ProbeEx(s32 chan);
```

### MIC_GetResultCode

**New in libogc2**

```c
s32 MIC_GetResultCode(s32 chan);
```

### MIC_GetErrorCount

**New in libogc2**

```c
u32 MIC_GetErrorCount(s32 chan);
```

### MIC_MountAsync

**New in libogc2**

```c
s32 MIC_MountAsync(
    s32 chan,
    s16 *buffer,
    s32 size,
    MICCallback detachCallback,
    MICCallback attachCallback
);
```

### MIC_Mount

**New in libogc2**

```c
s32 MIC_Mount(s32 chan, s16 *buffer, s32 size, MICCallback detachCallback);
```

### MIC_Unmount

**New in libogc2**

```c
s32 MIC_Unmount(s32 chan);
```

### MIC_GetRingBufferSize

**New in libogc2**

```c
s32 MIC_GetRingBufferSize(s32 chan, s32 *size);
```

### MIC_SetStatusAsync

**New in libogc2**

```c
s32 MIC_SetStatusAsync(s32 chan, u32 status, MICCallback setCallback);
```

### MIC_SetStatus

**New in libogc2**

```c
s32 MIC_SetStatus(s32 chan, u32 status);
```

### MIC_GetStatus

**New in libogc2**

```c
s32 MIC_GetStatus(s32 chan, u32 *status);
```

### MIC_SetParamsAsync

**New in libogc2**

```c
s32 MIC_SetParamsAsync(
    s32 chan,
    s32 size,
    s32 rate,
    s32 gain,
    MICCallback setCallback
);
```

### MIC_SetParams

**New in libogc2**

```c
s32 MIC_SetParams(s32 chan, s32 size, s32 rate, s32 gain);
```

### MIC_GetParams

**New in libogc2**

```c
s32 MIC_GetParams(s32 chan, s32 *size, s32 *rate, s32 *gain);
```

### MIC_SetBufferSizeAsync

**New in libogc2**

```c
s32 MIC_SetBufferSizeAsync(s32 chan, s32 size, MICCallback setCallback);
```

### MIC_SetBufferSize

**New in libogc2**

```c
s32 MIC_SetBufferSize(s32 chan, s32 size);
```

### MIC_GetBufferSize

**New in libogc2**

```c
s32 MIC_GetBufferSize(s32 chan, s32 *size);
```

### MIC_SetRateAsync

**New in libogc2**

```c
s32 MIC_SetRateAsync(s32 chan, s32 rate, MICCallback setCallback);
```

### MIC_SetRate

**New in libogc2**

```c
s32 MIC_SetRate(s32 chan, s32 rate);
```

### MIC_GetRate

**New in libogc2**

```c
s32 MIC_GetRate(s32 chan, s32 *rate);
```

### MIC_SetGainAsync

**New in libogc2**

```c
s32 MIC_SetGainAsync(s32 chan, s32 gain, MICCallback setCallback);
```

### MIC_SetGain

**New in libogc2**

```c
s32 MIC_SetGain(s32 chan, s32 gain);
```

### MIC_GetGain

**New in libogc2**

```c
s32 MIC_GetGain(s32 chan, s32 *gain);
```

### MIC_GetButton

**New in libogc2**

```c
s32 MIC_GetButton(s32 chan, u32 *button);
```

### MIC_GetDeviceID

**New in libogc2**

```c
s32 MIC_GetDeviceID(s32 chan, u32 *id);
```

### MIC_SetOutAsync

**New in libogc2**

```c
s32 MIC_SetOutAsync(s32 chan, u32 pattern, MICCallback setCallback);
```

### MIC_SetOut

**New in libogc2**

```c
s32 MIC_SetOut(s32 chan, u32 pattern);
```

### MIC_GetOut

**New in libogc2**

```c
s32 MIC_GetOut(s32 chan, u32 *pattern);
```

### MIC_StartAsync

**New in libogc2**

```c
s32 MIC_StartAsync(s32 chan, MICCallback startCallback);
```

### MIC_Start

**New in libogc2**

```c
s32 MIC_Start(s32 chan);
```

### MIC_StopAsync

**New in libogc2**

```c
s32 MIC_StopAsync(s32 chan, MICCallback stopCallback);
```

### MIC_Stop

**New in libogc2**

```c
s32 MIC_Stop(s32 chan);
```

### MIC_ResetAsync

**New in libogc2**

```c
s32 MIC_ResetAsync(s32 chan, MICCallback resetCallback);
```

### MIC_Reset

**New in libogc2**

```c
s32 MIC_Reset(s32 chan);
```

### MIC_IsActive

**New in libogc2**

```c
bool MIC_IsActive(s32 chan);
```

### MIC_IsAttached

**New in libogc2**

```c
bool MIC_IsAttached(s32 chan);
```

### MIC_GetCurrentTop

**New in libogc2**

```c
s32 MIC_GetCurrentTop(s32 chan);
```

### MIC_UpdateIndex

**New in libogc2**

```c
s32 MIC_UpdateIndex(s32 chan, s32 index, s32 samples);
```

### MIC_GetSamplesLeft

**New in libogc2**

```c
s32 MIC_GetSamplesLeft(s32 chan, s32 index);
```

### MIC_GetSamples

**New in libogc2**

```c
s32 MIC_GetSamples(s32 chan, s16 *buffer, s32 index, s32 samples);
```

### MIC_SetExiCallback

**New in libogc2**

```c
MICCallback MIC_SetExiCallback(s32 chan, MICCallback exiCallback);
```

### MIC_SetTxCallback

**New in libogc2**

```c
MICCallback MIC_SetTxCallback(s32 chan, MICCallback txCallback);
```

## Types

### MICCallback

**New in libogc2**

```c
typedef void(* MICCallback) (s32 chan, s32 result);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `MIC_RINGBUFFER_SIZE` | `(12*1024)` | New |
| `MIC_RESULT_UNLOCKED` | `1` | New |
| `MIC_RESULT_READY` | `0` | New |
| `MIC_RESULT_BUSY` | `-1` | New |
| `MIC_RESULT_WRONGDEVICE` | `-2` | New |
| `MIC_RESULT_NOCARD` | `-3` | New |
| `MIC_RESULT_INVALID_STATE` | `-4` | New |
| `MIC_RESULT_FATAL_ERROR` | `-128` | New |
| `MIC_BUTTON_0` | `0x0001` | New |
| `MIC_BUTTON_1` | `0x0002` | New |
| `MIC_BUTTON_2` | `0x0004` | New |
| `MIC_BUTTON_3` | `0x0008` | New |
| `MIC_BUTTON_4` | `0x0010` | New |
| `MIC_BUTTON_TALK` | `MIC_BUTTON_4` | New |
| `MIC_BMC` | `0x00000000` | New |
