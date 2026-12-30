<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/asndlib.h . Do not edit: change the headers, or written/. -->

# asndlib.h

`#include <asndlib.h>`

ASND library.

**Compared with libogc:** 2 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### ANote2Freq

```c
int ANote2Freq(int note, int freq_base, int note_base);
```

Initializes the SND lib and fixes the hardware sample rate.

| Parameter | Meaning |
| --- | --- |
| `note` | [Note codification](#note_do-and-others) to play. for example: [NOTE(C,4)](#note) for note C and octave 4. |
| `freq_base` | Frequency base of the sample. For example 8000Hz. |
| `note_base` | [Note codification](#note_do-and-others) of the sample. For example: [NOTE(L, 3)](#note) for note L and octave 3 (LA 3). |

**Returns** Frequency, in Hz.

### ASND_Init

```c
void ASND_Init(void);
```

Initializes the ASND lib and fixes the hardware sample rate to 48000.

### ASND_End

```c
void ASND_End(void);
```

De-initializes the ASND lib.

### ASND_Pause

```c
void ASND_Pause(s32 paused);
```

Used to pause (or unpause) the sound.

> [!NOTE]
> The sound starts paused when [`ASND_Init()`](#asnd_init) is called.

| Parameter | Meaning |
| --- | --- |
| `paused` | If 1, sound is paused; sound can be unpaused with 0. |

### ASND_Is_Paused

```c
s32 ASND_Is_Paused(void);
```

Returns sound paused status.

**Returns** 1 if paused, 0 if unpaused.

### ASND_GetTime

```c
u32 ASND_GetTime(void);
```

Returns the global time.

The time is updated from the IRQ.

**Returns** The current time, in milliseconds.

### ASND_GetSampleCounter

```c
u32 ASND_GetSampleCounter(void);
```

Retrieves the global sample counter.

This counter is updated from the IRQ in steps of [`ASND_GetSamplesPerTick()`](#asnd_getsamplespertick).

> [!NOTE]
> You can use this to implement one timer with high precision.

**Returns** Current sample.

### ASND_GetSamplesPerTick

```c
u32 ASND_GetSamplesPerTick(void);
```

Retrieves the samples sent from the IRQ in one tick.

**Returns** Samples per tick.

### ASND_SetTime

```c
void ASND_SetTime(u32 time);
```

Set the global time.

This time is updated from the IRQ.

| Parameter | Meaning |
| --- | --- |
| `time` | Fix the current time, in milliseconds. |

### ASND_SetCallback

```c
void ASND_SetCallback(void(*)(void) callback);
```

Sets a global callback for general purposes.

This callback is called from the IRQ.

| Parameter | Meaning |
| --- | --- |
| `callback` | Callback function to assign. |

### ASND_GetAudioRate

```c
s32 ASND_GetAudioRate(void);
```

Returns the current audio rate.

> [!NOTE]
> This function is implemented for compatibility with SNDLIB.

**Returns** Audio rate (48000).

### ASND_SetVoice

```c
s32 ASND_SetVoice(
    s32 voice,
    s32 format,
    s32 pitch,
    s32 delay,
    void *snd,
    s32 size_snd,
    s32 volume_l,
    s32 volume_r,
    ASNDVoiceCallback callback
);
```

Sets a PCM voice to play.

This function stops one previous voice. Use [`ASND_StatusVoice()`](#asnd_statusvoice) to test the status condition.

> [!NOTE]
> The voices are played in 16-bit stereo, regardless of the source format.

> [!NOTE]
> *callback* is used to implement a double buffer. When the second buffer is empty, the callback function is called with the voice number as an argument. You can use void *callback* ([`s32`](gctypes.md#s32) voice) to call [`ASND_AddVoice()`](#asnd_addvoice) and add one voice to the second buffer. When the callback is non-NULL the, the voice never stops and returns SND_WAITING if successful on timeout condition.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice slot to use for this sound; valid values are 0 to (MAX_VOICES-1). |
| `format` | [Voice format](#voice-format) to use for this sound. |
| `pitch` | Frequency to use, in Hz. |
| `delay` | Delay to wait before playing this voice; value is in milliseconds. |
| `snd` | Buffer containing samples to play back; the buffer **must** be aligned and padded to 32 bytes! |
| `size_snd` | Size of the buffer samples, in bytes. |
| `volume_l` | [Voice volume](#voice-volume) of the left channel; value can be 0 - 256 inclusive. |
| `volume_r` | [Voice volume](#voice-volume) of the right channel; value can be 0 - 256 inclusive. |
| `callback` | Optional callback function to use; set to NULL for no callback. See the note above for details. |

**Returns** SND_OK or SND_INVALID.

### ASND_SetInfiniteVoice

```c
s32 ASND_SetInfiniteVoice(
    s32 voice,
    s32 format,
    s32 pitch,
    s32 delay,
    void *snd,
    s32 size_snd,
    s32 volume_l,
    s32 volume_r
);
```

Sets a PCM voice to play infinitely.

> [!NOTE]
> See [`ASND_SetVoice()`](#asnd_setvoice) for a detailed description, as it is largely identical.

### ASND_AddVoice

```c
s32 ASND_AddVoice(s32 voice, void *snd, s32 size_snd);
```

Adds a PCM voice to play from the second buffer.

> [!NOTE]
> This function requires a call to [`ASND_SetVoice()`](#asnd_setvoice) and its subsequent return value to be a status other than SND_UNUSED prior to calling this one.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice slot to attach this buffer to; value must be 0 to (MAX_VOICES-1). |
| `snd` | Buffer containing the samples; it **must** be aligned and padded to 32 bytes AND have the same sample format as the first buffer. |
| `size_snd` | Size of the buffer samples, in bytes. |

**Returns** SND_OK or SND_INVALID; it may also return SND_BUSY if the second buffer is not empty and the voice cannot be added.

### ASND_StopVoice

```c
s32 ASND_StopVoice(s32 voice);
```

Stops the selected voice.

If the voice is used in song mode, you need to assign the samples with ASND_SetSongSampleVoice() again. In this case, use ANS_PauseSongVoice() to stop the voice without loss of samples.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to stop, from 0 to (MAX_VOICES-1). |

**Returns** SND_OK or SND_INVALID.

### ASND_PauseVoice

```c
s32 ASND_PauseVoice(s32 voice, s32 pause);
```

Pauses the selected voice.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to pause, from 0 to (MAX_VOICES-1). |

**Returns** SND_OK or SND_INVALID.

### ASND_StatusVoice

```c
s32 ASND_StatusVoice(s32 voice);
```

Returns the status of the selected voice.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice slot to get the status from, from 0 to (MAX_VOICES-1). |

**Returns** SND_INVALID if invalid, else a value from [SND_IsActiveVoice additional return values](#snd_isactivevoice-additional-return-values).

### ASND_GetFirstUnusedVoice

```c
s32 ASND_GetFirstUnusedVoice(void);
```

Returns the first unused voice.

> [!NOTE]
> Voice 0 is the last possible voice that can be returned. The idea is that this voice is reserved for a MOD/OGG/MP3/etc. player. With this in mind, you can use this function to determine that the rest of the voices are working if the return value is \< 1.

**Returns** SND_INVALID or the first free voice from 0 to (MAX_VOICES-1).

### ASND_ChangePitchVoice

```c
s32 ASND_ChangePitchVoice(s32 voice, s32 pitch);
```

Changes the voice pitch in real-time.

This function can be used to create audio effects such as Doppler effect emulation.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to change the pitch of, from 0 to (MAX_VOICES-1). |

**Returns** SND_OK or SND_INVALID.

### ASND_ChangeVolumeVoice

```c
s32 ASND_ChangeVolumeVoice(s32 voice, s32 volume_l, s32 volume_r);
```

Changes the voice volume in real-time.

This function can be used to create audio effects like distance attenuation.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to change the volume of, from 0 to (MAX_VOICES-1). |
| `volume_l` | [Voice volume](#voice-volume) to set the left channel to, from 0 to 256. |
| `volume_r` | [Voice volume](#voice-volume) to set the right channel to, from 0 to 256. |

**Returns** SND_OK or SND_INVALID.

### ASND_GetTickCounterVoice

```c
u32 ASND_GetTickCounterVoice(s32 voice);
```

Returns the voice tick counter.

This value represents the number of ticks since this voice started to play, sans delay time. It uses the same resolution as the internal sound buffer. For example, if the lib is initialized with INIT_RATE_48000, a return value of 24000 is equal to 0.5 seconds. This value can be used, for example, to synchronize audio and video.

> [!NOTE]
> This function does not return error codes.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to retrieve the counter value from, from 0 to (MAX_VOICES-1). |

**Returns** Number of ticks since this voice started playing.

### ASND_GetTimerVoice

```c
u32 ASND_GetTimerVoice(s32 voice);
```

Returns the voice playback time.

This value represents the time, in milliseconds, since this voice started playing, sans delay time. This value can be used, for example, to synchronize audio and video.

> [!NOTE]
> This function does not return error codes.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to retrieve the time value from, from 0 to (MAX_VOICES-1). |

**Returns** Amount of time since this voice has started playing.

### ASND_TestPointer

```c
s32 ASND_TestPointer(s32 voice, void *pointer);
```

Tests if *pointer* is in use by *voice* as a buffer.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to test, from 0 to (MAX_VOICES-1). |
| `pointer` | Address to test. This must be the same pointer sent to [`ASND_AddVoice()`](#asnd_addvoice) or [`ASND_SetVoice()`](#asnd_setvoice). |

**Returns** SND_INVALID if invalid. SND_OK if the pointer is unused. SND_BUSY if the pointer is used as a buffer.

### ASND_TestVoiceBufferReady

```c
s32 ASND_TestVoiceBufferReady(s32 voice);
```

Tests to determine if the *voice* is ready to receive a new buffer sample with [`ASND_AddVoice()`](#asnd_addvoice).

You can use this function to block a reader when double buffering is used. It works similarly to [`ASND_TestPointer()`](#asnd_testpointer) without needing to pass a pointer.

| Parameter | Meaning |
| --- | --- |
| `voice` | Voice to test, from 0 to (MAX_VOICES-1). |

**Returns** SND_INVALID if invalid. SND_OK if voice is ready to receive a new buffer with [`ASND_AddVoice()`](#asnd_addvoice). SND_BUSY if voice is NOT ready to receive a new buffer.

### ASND_GetDSP_PercentUse

```c
u32 ASND_GetDSP_PercentUse(void);
```

Returns the DSP usage.

The value is a percentage of DSP usage.

**Returns** DSP usage, in percent.

### ASND_GetDSP_ProcessTime

```c
u32 ASND_GetDSP_ProcessTime(void);
```

## Macros

### NOTE

```c
#define NOTE(note, octave) (note+(octave<<3)+(octave<<2))
```

Final note codification. Used in [`Note2Freq()`](#sndlib-compatibility-macros).

## Types

### NOTE_DO and others

```c
enum {
    NOTE_DO = 0,
    NOTE_DOs,
    NOTE_REb = NOTE_DOs,
    NOTE_RE,
    NOTE_REs,
    NOTE_MIb = NOTE_REs,
    NOTE_MI,
    NOTE_FA,
    NOTE_FAs,
    NOTE_SOLb = NOTE_FAs,
    NOTE_SOL,
    NOTE_SOLs,
    NOTE_LAb = NOTE_SOLs,
    NOTE_LA,
    NOTE_LAs,
    NOTE_SIb = NOTE_LAs,
    NOTE_SI,
};
```

### NOTE_C and others

```c
enum {
    NOTE_C = 0,
    NOTE_Cs,
    NOTE_Db = NOTE_Cs,
    NOTE_D,
    NOTE_Ds,
    NOTE_Eb = NOTE_Ds,
    NOTE_E,
    NOTE_F,
    NOTE_Fs,
    NOTE_Gb = NOTE_Fs,
    NOTE_G,
    NOTE_Gs,
    NOTE_Ab = NOTE_Gs,
    NOTE_A,
    NOTE_As,
    NOTE_Bb = NOTE_As,
    NOTE_B,
};
```

### ASNDVoiceCallback

```c
typedef void(* ASNDVoiceCallback) (s32 voice);
```

Callback type for [`ASND_SetVoice()`](#asnd_setvoice).

## Constants

### SND return values

| Name | Value |
| --- | --- |
| `SND_OK` | `0` |
| `SND_INVALID` | `-1` |
| `SND_ISNOTASONGVOICE` | `-2` |
| `SND_BUSY` | `1` |

### SND_IsActiveVoice additional return values

| Name | Value | Meaning |
| --- | --- | --- |
| `SND_UNUSED` | `0` | This voice is available for use. |
| `SND_WORKING` | `1` | This voice is currently in progress. |
| `SND_WAITING` | `2` | This voice is currently in progress and waiting to one [`SND_AddVoice()`](#sndlib-compatibility-macros) function (the voice handler is called continuously) |

### Voice format

| Name | Value |
| --- | --- |
| `VOICE_MONO_8BIT` | `0` |
| `VOICE_MONO_16BIT` | `1` |
| `VOICE_MONO_16BIT_BE` | `1` |
| `VOICE_STEREO_8BIT` | `2` |
| `VOICE_STEREO_16BIT` | `3` |
| `VOICE_STEREO_16BIT_BE` | `3` |
| `VOICE_MONO_8BIT_U` | `4` |
| `VOICE_MONO_16BIT_LE` | `5` |
| `VOICE_STEREO_8BIT_U` | `6` |
| `VOICE_STEREO_16BIT_LE` | `7` |

### Voice volume

| Name | Value | Compared |
| --- | --- | --- |
| `MIN_VOLUME` | `0` |  |
| `MID_VOLUME` | `128` | Was `127` |
| `MAX_VOLUME` | `256` | Was `255` |

### Pitch Range

| Name | Value | Meaning |
| --- | --- | --- |
| `MIN_PITCH` | `1` | 1Hz |
| `F44100HZ_PITCH` | `44100` | 44100Hz |
| `MAX_PITCH` | `144000` | 144000Hz (more process time for pitch\>48000) |

### SNDLIB compatibility macros

These defines are for compatability with SNDLIB functions.

| Name | Value |
| --- | --- |
| `Note2Freq` | `ANote2Freq` |
| `SND_Init` | `ASND_Init` |
| `SND_End` | `ASND_End` |
| `SND_Pause` | `ASND_Pause` |
| `SND_Is_Paused` | `ASND_Is_Paused` |
| `SND_GetTime` | `ASND_GetTime` |
| `SND_GetSampleCounter` | `ASND_GetSampleCounter` |
| `SND_GetSamplesPerTick` | `ASND_GetSamplesPerTick` |
| `SND_SetTime` | `ASND_SetTime` |
| `SND_SetCallback` | `ASND_SetCallback` |
| `SND_GetAudioRate` | `ASND_GetAudioRate` |
| `SND_SetVoice` | `ASND_SetVoice` |
| `SND_AddVoice` | `ASND_AddVoice` |
| `SND_StopVoice` | `ASND_StopVoice` |
| `SND_PauseVoice` | `ASND_PauseVoice` |
| `SND_StatusVoice` | `ASND_StatusVoice` |
| `SND_GetFirstUnusedVoice` | `ASND_GetFirstUnusedVoice` |
| `SND_ChangePitchVoice` | `ASND_ChangePitchVoice` |
| `SND_ChangeVolumeVoice` | `ASND_ChangeVolumeVoice` |
| `SND_GetTickCounterVoice` | `ASND_GetTickCounterVoice` |
| `SND_GetTimerVoice` | `ASND_GetTimerVoice` |
| `SND_TestPointer` | `ASND_TestPointer` |

### Other constants

| Name | Value |
| --- | --- |
| `ASND_LIB` | `0x100` |
| `SND_LIB` | `(ASND_LIB+2)` |

## Not in libogc2

These are in libogc's `asndlib.h`, but not in libogc2.

- `MAX_SND_VOICES`
