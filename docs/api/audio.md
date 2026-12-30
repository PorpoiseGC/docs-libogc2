<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/audio.h . Do not edit: change the headers, or written/. -->

# ogc/audio.h

`#include <ogc/audio.h>`

AUDIO subsystem.

**Compared with libogc:** 1 new, 1 changed.

## Functions

### AUDIO_RegisterStreamCallback

```c
AISCallback AUDIO_RegisterStreamCallback(AISCallback callback);
```

Register a user callback function for the AUDIO streaming interface.

| Parameter | Meaning |
| --- | --- |
| `callback` | pointer to the function which to call when AIS interrupt has triggered. |

**Returns** pointer to old callback function or NULL respectively.

### AUDIO_Init

```c
void AUDIO_Init(u8 *stack);
```

Initialize the AUDIO subsystem.

| Parameter | Meaning |
| --- | --- |
| `stack` | pointer to a memory area to work as stack when calling the callbacks. May be NULL |

### AUDIO_SetStreamVolLeft

```c
void AUDIO_SetStreamVolLeft(u8 vol);
```

Set streaming volume on the left channel.

| Parameter | Meaning |
| --- | --- |
| `vol` | level of volume 0\<= vol \<=255 |

### AUDIO_GetStreamVolLeft

```c
u8 AUDIO_GetStreamVolLeft(void);
```

Get streaming volume of the left channel.

**Returns** level of volume.

### AUDIO_SetStreamVolRight

```c
void AUDIO_SetStreamVolRight(u8 vol);
```

set streaming volume of the right channel.

| Parameter | Meaning |
| --- | --- |
| `vol` | level of volume 0\<= vol \<=255 |

### AUDIO_GetStreamVolRight

```c
u8 AUDIO_GetStreamVolRight(void);
```

Get streaming volume of the right channel.

**Returns** level of volume.

### AUDIO_SetStreamSampleRate

```c
void AUDIO_SetStreamSampleRate(u32 rate);
```

Set streaming sample rate.

| Parameter | Meaning |
| --- | --- |
| `rate` | streaming [sample rate](#ai-sampling-rates) |

### AUDIO_GetStreamSampleRate

```c
u32 AUDIO_GetStreamSampleRate(void);
```

Get streaming sample rate.

**Returns** [sample rate](#ai-sampling-rates)

### AUDIO_RegisterDMACallback

```c
AIDCallback AUDIO_RegisterDMACallback(AIDCallback callback);
```

Register a user callback function for the audio DMA interface.

This callback will be called whenever the audio DMA requests new data. Internally the DMA buffers are double buffered.

| Parameter | Meaning |
| --- | --- |
| `callback` | pointer to the function which to call when AID interrupt has triggered. |

**Returns** pointer to old callback function or NULL respectively.

### AUDIO_InitDMA

```c
void AUDIO_InitDMA(u32 startaddr, u32 len);
```

Initialize an audio DMA transfer.

| Parameter | Meaning |
| --- | --- |
| `startaddr` | start address of the memory region to load into the audio DMA. **NOTE:** Has to be aligned on a 32byte boundery! |
| `len` | lenght of data to load into the audio DMA. **NOTE:** Should be a multiple of 32 |

### AUDIO_GetDMAEnableFlag

```c
u16 AUDIO_GetDMAEnableFlag(void);
```

Get the audio DMA flag.

**Returns** state of the current DMA operation.

### AUDIO_StartDMA

```c
void AUDIO_StartDMA(void);
```

Start the audio DMA operation.

Starts to transfer the data from main memory to the audio interface thru DMA. This call should follow the call to [`AUDIO_InitDMA()`](#audio_initdma) which is used to initialize DMA transfers.

### AUDIO_StopDMA

```c
void AUDIO_StopDMA(void);
```

Stop the previously started audio DMA operation.

### AUDIO_GetDMABytesLeft

```c
u32 AUDIO_GetDMABytesLeft(void);
```

Get the count of bytes, left to play, from the audio DMA interface.

**Returns** count of bytes left to play.

### AUDIO_GetDMALength

```c
u32 AUDIO_GetDMALength(void);
```

Get the DMA transfer length configured in the audio DMA interface.

**Returns** length of data loaded into the audio DMA interface.

### AUDIO_GetDMAStartAddr

```c
u32 AUDIO_GetDMAStartAddr(void);
```

Get the main memory address for the DMA operation.

**Returns** start address of mainmemory loaded into the audio DMA interface.

### AUDIO_SetStreamTrigger

```c
void AUDIO_SetStreamTrigger(u32 cnt);
```

Set the sample count for the stream trigger.

| Parameter | Meaning |
| --- | --- |
| `cnt` | count of samples when to trigger the audio stream. |

### AUDIO_ResetStreamSampleCnt

```c
void AUDIO_ResetStreamSampleCnt(void);
```

Reset the stream sample count register.

### AUDIO_SetDSPSampleRate

**Changed from libogc**

```c
void AUDIO_SetDSPSampleRate(u32 rate);
```

In libogc:

```c
void AUDIO_SetDSPSampleRate(u8 rate);
```

Set the sampling rate for the DSP interface.

| Parameter | Meaning |
| --- | --- |
| `rate` | sampling rate to set for the DSP (AI_SAMPLERATE_32KHZ,AI_SAMPLERATE_48KHZ,AI_SAMPLERATE_96KHZ) |

### AUDIO_GetDSPSampleRate

```c
u32 AUDIO_GetDSPSampleRate(void);
```

Get the sampling rate for the DSP interface.

**Returns** DSP sampling rate (AI_SAMPLERATE_32KHZ,AI_SAMPLERATE_48KHZ,AI_SAMPLERATE_96KHZ)

### AUDIO_SetStreamPlayState

```c
void AUDIO_SetStreamPlayState(u32 state);
```

Set the play state for the streaming audio interface.

| Parameter | Meaning |
| --- | --- |
| `state` | playstate of the streaming audio interface (AI_STREAM_STOP,AI_STREAM_START) |

### AUDIO_GetStreamPlayState

```c
u32 AUDIO_GetStreamPlayState(void);
```

Get the play state from the streaming audio interface.

**Returns** playstate (AI_STREAM_STOP,AI_STREAM_START)

## Types

### AIDCallback

```c
typedef void(* AIDCallback) (void);
```

function pointer typedef for the user's Audio DMA interrupt callback

### AISCallback

```c
typedef void(* AISCallback) (u32 smp_cnt);
```

function pointer typedef for the user's Audio Streaming interrupt callback

## Constants

### AI streaming modes

| Name | Value | Meaning |
| --- | --- | --- |
| `AI_STREAM_STOP` | `0x00000000` | Stop streaming audio playback |
| `AI_STREAM_START` | `0x00000001` | Start streaming audio playback |

### AI sampling rates

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `AI_SAMPLERATE_32KHZ` | `0x00000000` | AI sampling rate at 32kHz |  |
| `AI_SAMPLERATE_48KHZ` | `0x00000001` | AI sampling rate at 48kHz |  |
| `AI_SAMPLERATE_96KHZ` | `0x00000003` | AI sampling rate at 96kHz | New, GameCube only |
