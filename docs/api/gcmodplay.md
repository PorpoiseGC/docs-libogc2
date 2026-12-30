<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/gcmodplay.h . Do not edit: change the headers, or written/. -->

# gcmodplay.h

`#include <gcmodplay.h>`

**Compared with libogc:** no differences.

## Functions

### MODPlay_Init

```c
void MODPlay_Init(MODPlay *mod);
```

### MODPlay_SetFrequency

```c
s32 MODPlay_SetFrequency(MODPlay *mod, u32 freq);
```

### MODPlay_SetStereo

```c
void MODPlay_SetStereo(MODPlay *mod, BOOL stereo);
```

### MODPlay_SetMOD

```c
s32 MODPlay_SetMOD(MODPlay *mod, const void *mem);
```

### MODPlay_Unload

```c
void MODPlay_Unload(MODPlay *mod);
```

### MODPlay_AllocSFXChannels

```c
s32 MODPlay_AllocSFXChannels(MODPlay *mod, u32 sfxchans);
```

### MODPlay_Start

```c
s32 MODPlay_Start(MODPlay *mod);
```

### MODPlay_Stop

```c
s32 MODPlay_Stop(MODPlay *mod);
```

### MODPlay_TriggerNote

```c
s32 MODPlay_TriggerNote(MODPlay *mod, u32 chan, u8 inst, u16 freq, u8 vol);
```

### MODPlay_Pause

```c
s32 MODPlay_Pause(MODPlay *mod, BOOL);
```

### MODPlay_SetVolume

```c
void MODPlay_SetVolume(MODPlay *mod, s32 musicvolume, s32 sfxvolume);
```

## Structures

### MODSNDBUF

```c
typedef struct _modsndbuf {
    u32 freq;
    u16 fmt;
    u32 chans;
    f32 samples;
    void *usr_data;
    void (*callback)(void *,u8 *,u32);
} MODSNDBUF;
```

### MODPlay

```c
typedef struct _modplay {
    MOD mod;
    BOOL playing,paused;
    BOOL bits,stereo,manual_polling;
    u32 playfreq,numSFXChans;
    MODSNDBUF soundBuf;
} MODPlay;
```
