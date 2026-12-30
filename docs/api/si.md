<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/si.h . Do not edit: change the headers, or written/. -->

# ogc/si.h

`#include <ogc/si.h>`

**Compared with libogc:** 1 new.

## Functions

### SI_Sync

```c
u32 SI_Sync(void);
```

### SI_Busy

```c
u32 SI_Busy(void);
```

### SI_IsChanBusy

```c
u32 SI_IsChanBusy(s32 chan);
```

### SI_SetXY

```c
void SI_SetXY(u16 line, u8 cnt);
```

### SI_EnablePolling

```c
void SI_EnablePolling(u32 poll);
```

### SI_DisablePolling

```c
void SI_DisablePolling(u32 poll);
```

### SI_SetCommand

```c
void SI_SetCommand(s32 chan, u32 cmd);
```

### SI_GetStatus

```c
u32 SI_GetStatus(s32 chan);
```

### SI_GetResponse

```c
u32 SI_GetResponse(s32 chan, void *buf);
```

### SI_GetResponseRaw

```c
u32 SI_GetResponseRaw(s32 chan);
```

### SI_SetSamplingRate

```c
void SI_SetSamplingRate(u32 samplingrate);
```

### SI_RefreshSamplingRate

```c
void SI_RefreshSamplingRate(void);
```

### SI_Transfer

```c
u32 SI_Transfer(
    s32 chan,
    void *out,
    u32 out_len,
    void *in,
    u32 in_len,
    SICallback cb,
    u32 us_delay
);
```

### SI_DecodeType

```c
u32 SI_DecodeType(u32 type);
```

### SI_GetTypeAsync

```c
u32 SI_GetTypeAsync(s32 chan, SICallback cb);
```

### SI_GetType

```c
u32 SI_GetType(s32 chan);
```

### SI_Probe

```c
u32 SI_Probe(s32 chan);
```

### SI_GetTypeString

**New in libogc2**

```c
char *SI_GetTypeString(u32 type);
```

### SI_GetCommand

```c
u32 SI_GetCommand(s32 chan);
```

### SI_TransferCommands

```c
void SI_TransferCommands(void);
```

### SI_RegisterPollingHandler

```c
u32 SI_RegisterPollingHandler(RDSTHandler handler);
```

### SI_UnregisterPollingHandler

```c
u32 SI_UnregisterPollingHandler(RDSTHandler handler);
```

### SI_EnablePollingInterrupt

```c
u32 SI_EnablePollingInterrupt(s32 enable);
```

## Macros

### SI_CHAN_BIT

```c
#define SI_CHAN_BIT(chan) (SI_CHAN0_BIT>>(chan))
```

## Types

### SICallback

```c
typedef void(* SICallback) (s32, u32);
```

### RDSTHandler

```c
typedef void(* RDSTHandler) (u32, void *);
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `SI_CHAN0` | `0` |
| `SI_CHAN1` | `1` |
| `SI_CHAN2` | `2` |
| `SI_CHAN3` | `3` |
| `SI_MAX_CHAN` | `4` |
| `SI_CHAN0_BIT` | `0x80000000` |
| `SI_CHAN1_BIT` | `0x40000000` |
| `SI_CHAN2_BIT` | `0x20000000` |
| `SI_CHAN3_BIT` | `0x10000000` |
| `SI_ERROR_UNDER_RUN` | `0x0001` |
| `SI_ERROR_OVER_RUN` | `0x0002` |
| `SI_ERROR_COLLISION` | `0x0004` |
| `SI_ERROR_NO_RESPONSE` | `0x0008` |
| `SI_ERROR_WRST` | `0x0010` |
| `SI_ERROR_RDST` | `0x0020` |
| `SI_ERROR_UNKNOWN` | `0x0040` |
| `SI_ERROR_BUSY` | `0x0080` |
| `SI_TYPE_MASK` | `0x18000000u` |
| `SI_TYPE_N64` | `0x00000000u` |
| `SI_TYPE_DOLPHIN` | `0x08000000u` |
| `SI_TYPE_GC` | `SI_TYPE_DOLPHIN` |
| `SI_GC_WIRELESS` | `0x80000000u` |
| `SI_GC_NOMOTOR` | `0x20000000u` |
| `SI_GC_STANDARD` | `0x01000000u` |
| `SI_WIRELESS_RECEIVED` | `0x40000000u` |
| `SI_WIRELESS_IR` | `0x04000000u` |
| `SI_WIRELESS_STATE` | `0x02000000u` |
| `SI_WIRELESS_ORIGIN` | `0x00200000u` |
| `SI_WIRELESS_FIX_ID` | `0x00100000u` |
| `SI_WIRELESS_TYPE` | `0x000f0000u` |
| `SI_WIRELESS_LITE_MASK` | `0x000c0000u` |
| `SI_WIRELESS_LITE` | `0x00040000u` |
| `SI_WIRELESS_CONT_MASK` | `0x00080000u` |
| `SI_WIRELESS_CONT` | `0x00000000u` |
| `SI_WIRELESS_ID` | `0x00c0ff00u` |
| `SI_WIRELESS_TYPE_ID` | `(SI_WIRELESS_TYPE \| SI_WIRELESS_ID)` |
| `SI_N64_CONTROLLER` | `(SI_TYPE_N64 \| 0x05000000)` |
| `SI_N64_MIC` | `(SI_TYPE_N64 \| 0x00010000)` |
| `SI_N64_KEYBOARD` | `(SI_TYPE_N64 \| 0x00020000)` |
| `SI_N64_MOUSE` | `(SI_TYPE_N64 \| 0x02000000)` |
| `SI_GBA` | `(SI_TYPE_N64 \| 0x00040000)` |
| `SI_GC_CONTROLLER` | `(SI_TYPE_GC \| SI_GC_STANDARD)` |
| `SI_GC_RECEIVER` | `(SI_TYPE_GC \| SI_GC_WIRELESS)` |
| `SI_GC_WAVEBIRD` | `(SI_TYPE_GC \| SI_GC_WIRELESS \| SI_GC_STANDARD \| SI_WIRELESS_STATE \| SI_WIRELESS_FIX_ID)` |
| `SI_GC_KEYBOARD` | `(SI_TYPE_GC \| 0x00200000)` |
| `SI_GC_STEERING` | `(SI_TYPE_GC \| 0x00000000)` |
