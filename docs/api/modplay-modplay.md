<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/modplay/modplay.h . Do not edit: change the headers, or written/. -->

# modplay/modplay.h

`#include <modplay/modplay.h>`

**Compared with libogc:** no differences.

## Functions

### MOD_SetMOD

```c
s32 MOD_SetMOD(MOD *, u8 *);
```

### MOD_Load

```c
s32 MOD_Load(MOD *, const char *);
```

### MOD_Free

```c
void MOD_Free(MOD *);
```

### MOD_Start

```c
void MOD_Start(MOD *);
```

### MOD_Player

```c
u32 MOD_Player(MOD *);
```

### MOD_TriggerNote

```c
s32 MOD_TriggerNote(MOD *, s32, u8, u16, u8);
```

### MOD_AllocSFXChannels

```c
s32 MOD_AllocSFXChannels(MOD *, s32);
```

### getNote

```c
u16 getNote(MOD *, s32, s32);
```

### getInstr

```c
u8 getInstr(MOD *, s32, s32);
```

### getEffect

```c
u8 getEffect(MOD *, s32, s32);
```

### getEffectOp

```c
u8 getEffectOp(MOD *, s32, s32);
```

## Structures

### MOD_INSTR

```c
typedef struct _modinstr {
    s8 name[23];
    u32 length;
    u8 finetune;
    u8 volume;
    u32 loop_start;
    u32 loop_end;
    u32 loop_length;
    BOOL looped;
    s8 *data;
} MOD_INSTR;
```

### MOD

```c
typedef struct _mod {
    BOOL loaded;
    s8 name[21];
    MOD_INSTR instrument[31];
    s32 num_patterns;
    u8 song_length;
    u8 ciaa;
    u8 song[128];
    s8 id[4];
    u8 *patterndata;
    s32 num_instr;
    s32 num_voices;
    s32 num_channels;
    u8 *mixingbuf;
    s32 mixingbuflen;
    s32 shiftval;
    BOOL channel_active[MAX_VOICES];
    s32 patterndelay;
    s32 speed;
    s32 bpm;
    s32 songpos;
    s32 patternline;
    s32 patternline_jumpto;
    s32 patternline_jumpcount;
    s32 speedcounter;
    s32 freq;
    s32 bits;
    s32 channels;
    u32 playpos[MAX_VOICES];
    u8 instnum[MAX_VOICES];
    u16 chanfreq[MAX_VOICES];
    u16 channote[MAX_VOICES];
    u8 volume[MAX_VOICES];
    u8 effect[MAX_VOICES];
    u8 effectop[MAX_VOICES];
    u8 last_effect[MAX_VOICES];
    u16 portamento_to[MAX_VOICES];
    u8 porta_speed[MAX_VOICES];
    u8 retrigger_counter[MAX_VOICES];
    u8 arp_counter;
    u8 sintabpos[MAX_VOICES];
    u8 vib_freq[MAX_VOICES];
    u8 vib_depth[MAX_VOICES];
    u16 vib_basefreq[MAX_VOICES];
    u8 trem_basevol[MAX_VOICES];
    u8 trem_freq[MAX_VOICES];
    u8 trem_depth[MAX_VOICES];
    BOOL glissando[MAX_VOICES];
    u8 trem_wave[MAX_VOICES];
    u8 vib_wave[MAX_VOICES];
    u8 nextinstr[MAX_VOICES];
    u16 nextnote[MAX_VOICES];
    u32 samplespertick;
    u32 samplescounter;
    u8 *modraw;
    u32 *bpmtab;
    u32 *inctab;
    u32 notebeats;
    void(*callback)(void *);
    u8 musicvolume;
    u8 sfxvolume;
    BOOL set;
    BOOL *notify;
} MOD;
```
