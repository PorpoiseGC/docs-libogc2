<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/exi.h . Do not edit: change the headers, or written/. -->

# ogc/exi.h

`#include <ogc/exi.h>`

EXI subsystem.

**Compared with libogc:** 10 new, 2 [no longer there](#not-in-libogc2).

## Functions

### EXI_ProbeEx

```c
s32 EXI_ProbeEx(s32 nChn);
```

Performs an extended probe of the EXI channel.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to probe |

**Returns** 1 on success, \<=0 on error

### EXI_Probe

```c
s32 EXI_Probe(s32 nChn);
```

Probes the EXI channel.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to probe |

**Returns** 1 on success, \<=0 on error

### EXI_Lock

```c
s32 EXI_Lock(s32 nChn, s32 nDev, EXICallback unlockCB);
```

Try to lock the desired EXI channel on the given device.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to lock |
| `nDev` | EXI device to lock |
| `unlockCB` | pointer to callback to call when [`EXI_Unlock()`](#exi_unlock) is called. Thus allowing us a small way of mutual exclusion. |

**Returns** 1 on success, \<=0 on error

### EXI_LockEx

**New in libogc2**

```c
s32 EXI_LockEx(s32 nChn, s32 nDev);
```

### EXI_Unlock

```c
s32 EXI_Unlock(s32 nChn);
```

Unlock the desired EXI channel.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to unlock |

**Returns** 1 on success, \<=0 on error

### EXI_Select

```c
s32 EXI_Select(s32 nChn, s32 nDev, s32 nFrq);
```

Selects the spedified EXI channel on the given device with the given frequency.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `nDev` | EXI device to select |
| `nFrq` | EXI frequency to select |

**Returns** 1 on success, \<=0 on error

### EXI_SelectEx

**New in libogc2**

```c
s32 EXI_SelectEx(s32 nChn, s32 nDev, s32 nFrq);
```

### EXI_SelectSD

```c
s32 EXI_SelectSD(s32 nChn, s32 nDev, s32 nFrq);
```

Performs a special select, for SD cards or adapters respectively, on the given device with the given frequence.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `nDev` | EXI device to select |
| `nFrq` | EXI frequency to select |

**Returns** 1 on success, \<=0 on error

### EXI_Deselect

```c
s32 EXI_Deselect(s32 nChn);
```

Deselects the EXI channel.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to deselect |

**Returns** 1 on success, \<=0 on error

### EXI_DeselectEx

**New in libogc2**

```c
s32 EXI_DeselectEx(s32 nChn);
```

### EXI_Sync

```c
s32 EXI_Sync(s32 nChn);
```

Synchronize or finish respectively the last EXI transfer.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |

**Returns** 1 on success, \<=0 on error

### EXI_Imm

```c
s32 EXI_Imm(s32 nChn, void *pData, u32 nLen, u32 nMode, EXICallback tc_cb);
```

Initializes an immediate mode EXI transfer.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `pData` | *Written to.* pointer to a buffer to read/copy from/to data. |
| `nLen` | lenght of data to transfer \<=4. |
| `nMode` | direction of transferoperation(EXI_READ,EXI_WRITE,EXI_READWRITE) |
| `tc_cb` | pointer to a callback to call when transfer has completed. May be NULL. |

**Returns** 1 on success, \<=0 on error

### EXI_ImmEx

```c
s32 EXI_ImmEx(s32 nChn, void *pData, u32 nLen, u32 nMode);
```

Initializes an extended immediate mode EXI transfer.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `pData` | *Written to.* pointer to a buffer to read/copy from/to data. |
| `nLen` | lenght of data to transfer. |
| `nMode` | direction of transferoperation(EXI_READ,EXI_WRITE,EXI_READWRITE) |

**Returns** 1 on success, \<=0 on error

### EXI_Dma

```c
s32 EXI_Dma(s32 nChn, void *pData, u32 nLen, u32 nMode, EXICallback tc_cb);
```

Initializes a DMA mode EXI transfer.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `pData` | *Written to.* pointer to a buffer to read/copy from/to data. |
| `nLen` | lenght of data to transfer. |
| `nMode` | direction of transferoperation(EXI_READ,EXI_WRITE) |
| `tc_cb` | pointer to a callback to call when transfer has completed. May be NULL. |

**Returns** 1 on success, \<=0 on error

### EXI_DmaEx

**New in libogc2**

```c
s32 EXI_DmaEx(s32 nChn, void *pData, u32 nLen, u32 nMode);
```

Initializes an extended DMA mode EXI transfer.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `pData` | *Written to.* pointer to a buffer to read/copy from/to data. |
| `nLen` | lenght of data to transfer. |
| `nMode` | direction of transferoperation(EXI_READ,EXI_WRITE) |

**Returns** 1 on success, \<=0 on error

### EXI_GetState

```c
s32 EXI_GetState(s32 nChn);
```

Get the EXI state.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |

**Returns** EXI channels state flag.

### EXI_GetID

```c
s32 EXI_GetID(s32 nChn, s32 nDev, u32 *nId);
```

Get the ID of the connected EXI device on the given channel.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `nDev` | EXI device to select |
| `nId` | *Written to.* EXI device ID to return. |

**Returns** 1 on success, \<=0 on error

### EXI_GetIDEx

**New in libogc2**

```c
s32 EXI_GetIDEx(s32 nChn, s32 nDev, u32 *nId);
```

### EXI_GetType

**New in libogc2**

```c
s32 EXI_GetType(s32 nChn, s32 nDev, u32 *nType);
```

### EXI_GetTypeString

**New in libogc2**

```c
char *EXI_GetTypeString(u32 nType);
```

### EXI_Attach

```c
s32 EXI_Attach(s32 nChn, EXICallback ext_cb);
```

Attach the device on the given channel.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `ext_cb` | pointer to callback to call when device is physically removed. |

**Returns** 1 on success, \<=0 on error

### EXI_Detach

```c
s32 EXI_Detach(s32 nChn);
```

Detach the device on the given channel.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |

**Returns** 1 on success, \<=0 on error

### EXI_ProbeReset

```c
void EXI_ProbeReset(void);
```

Resets certain internal flags and counters and performs a probe on all 3 channels.

### EXI_RegisterEXICallback

```c
EXICallback EXI_RegisterEXICallback(s32 nChn, EXICallback exi_cb);
```

Register a callback function in the EXI driver for the EXI interrupt.

| Parameter | Meaning |
| --- | --- |
| `nChn` | EXI channel to select |
| `exi_cb` | pointer to the function which to call when EXI interrupt has triggered. |

**Returns** old callback function pointer or NULL

## Types

### EXICallback

```c
typedef s32(* EXICallback) (s32 chn, s32 dev);
```

function pointer typedef for the user's EXI callback

## Constants

### EXI tranfer types

| Name | Value | Meaning |
| --- | --- | --- |
| `EXI_READ` | `0` | EXI transfer type read |
| `EXI_WRITE` | `1` | EXI transfer type write |
| `EXI_READWRITE` | `2` | EXI transfer type read-write |

### EXI channels

| Name | Value | Meaning |
| --- | --- | --- |
| `EXI_CHANNEL_0` | `0` | EXI channel 0 (memory card slot A) |
| `EXI_CHANNEL_1` | `1` | EXI channel 1 (memory card slot B) |
| `EXI_CHANNEL_2` | `2` | EXI channel 2 (other EXI devices connected, e.g. BBA) |
| `EXI_CHANNEL_MAX` | `3` | \_Termination |

### EXI devices

| Name | Value | Meaning |
| --- | --- | --- |
| `EXI_DEVICE_0` | `0` | EXI device 0 |
| `EXI_DEVICE_1` | `1` | EXI device 1 |
| `EXI_DEVICE_2` | `2` | EXI device 2 |
| `EXI_DEVICE_MAX` | `3` | \_Termination |

### EXI device frequencies

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `EXI_SPEED1MHZ` | `0` | EXI device frequency 0.84375MHz |  |
| `EXI_SPEED2MHZ` | `1` | EXI device frequency 1.6875MHz |  |
| `EXI_SPEED4MHZ` | `2` | EXI device frequency 3.375MHz |  |
| `EXI_SPEED8MHZ` | `3` | EXI device frequency 6.75MHz |  |
| `EXI_SPEED16MHZ` | `4` | EXI device frequency 13.5MHz |  |
| `EXI_SPEED32MHZ` | `5` | EXI device frequency 27MHz |  |
| `EXI_SPEED64MHZ` | `6` | EXI device frequency 54MHz | New, Wii only |
| `EXI_SPEEDMAX` | `6` | \_Termination | New |

### EXI device operation flags

| Name | Value | Meaning |
| --- | --- | --- |
| `EXI_FLAG_DMA` | `0x0001` | EXI DMA mode transfer in progress |
| `EXI_FLAG_IMM` | `0x0002` | EXI immediate mode transfer in progress |
| `EXI_FLAG_SELECT` | `0x0004` | EXI channel and device selected |
| `EXI_FLAG_ATTACH` | `0x0008` | EXI device on selected channel and device attached |
| `EXI_FLAG_LOCKED` | `0x0010` | EXI channel and device locked for device operations |

### EXI memory card identifier

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `EXI_MEMCARD59` | `0x00000004` | Nintendo memory card: 64/ 4/ 0.5 (blocks/Mbits/MB). 3rd party vendors do have the same identification |  |
| `EXI_MEMCARD123` | `0x00000008` | Nintendo memory card: 128/ 8/ 1.0 (blocks/Mbits/MB). 3rd party vendors do have the same identification |  |
| `EXI_MEMCARD251` | `0x00000010` | Nintendo memory card: 256/ 16/ 2.0 (blocks/Mbits/MB). 3rd party vendors do have the same identification |  |
| `EXI_MEMCARD507` | `0x00000020` | Nintendo memory card: 512/ 32/ 4.0 (blocks/Mbits/MB). 3rd party vendors do have the same identification |  |
| `EXI_MEMCARD1019` | `0x00000040` | Nintendo memory card: 1024/ 64/ 8.0 (blocks/Mbits/MB). 3rd party vendors do have the same identification |  |
| `EXI_MEMCARD2043` | `0x00000080` | Nintendo memory card: 2048/128/16.0 (blocks/Mbits/MB). 3rd party vendors do have the same identification |  |
| `EXI_MEMCARDPRO` | `0x38420000` |  | New |

## Not in libogc2

These are in libogc's `ogc/exi.h`, but not in libogc2.

- `EXI_LockSync()`
- `EXI_Transfer()`
