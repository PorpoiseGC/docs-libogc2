<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/conf.h

`#include <ogc/conf.h>`

**Wii only**

**Compared with libogc:** 8 [no longer there](#not-in-libogc2).

## Functions

### CONF_Init

**Wii only**

```c
s32 CONF_Init(void);
```

### CONF_GetLength

**Wii only**

```c
s32 CONF_GetLength(const char *name);
```

### CONF_GetType

**Wii only**

```c
s32 CONF_GetType(const char *name);
```

### CONF_Get

**Wii only**

```c
s32 CONF_Get(const char *name, void *buffer, u32 length);
```

### CONF_GetShutdownMode

**Wii only**

```c
s32 CONF_GetShutdownMode(void);
```

### CONF_GetIdleLedMode

**Wii only**

```c
s32 CONF_GetIdleLedMode(void);
```

### CONF_GetProgressiveScan

**Wii only**

```c
s32 CONF_GetProgressiveScan(void);
```

### CONF_GetEuRGB60

**Wii only**

```c
s32 CONF_GetEuRGB60(void);
```

### CONF_GetIRSensitivity

**Wii only**

```c
s32 CONF_GetIRSensitivity(void);
```

### CONF_GetSensorBarPosition

**Wii only**

```c
s32 CONF_GetSensorBarPosition(void);
```

### CONF_GetPadSpeakerVolume

**Wii only**

```c
s32 CONF_GetPadSpeakerVolume(void);
```

### CONF_GetPadMotorMode

**Wii only**

```c
s32 CONF_GetPadMotorMode(void);
```

### CONF_GetSoundMode

**Wii only**

```c
s32 CONF_GetSoundMode(void);
```

### CONF_GetLanguage

**Wii only**

```c
s32 CONF_GetLanguage(void);
```

### CONF_GetCounterBias

**Wii only**

```c
s32 CONF_GetCounterBias(u32 *bias);
```

### CONF_GetScreenSaverMode

**Wii only**

```c
s32 CONF_GetScreenSaverMode(void);
```

### CONF_GetDisplayOffsetH

**Wii only**

```c
s32 CONF_GetDisplayOffsetH(s8 *offset);
```

### CONF_GetPadDevices

**Wii only**

```c
s32 CONF_GetPadDevices(conf_pads *pads);
```

### CONF_GetNickName

**Wii only**

```c
s32 CONF_GetNickName(u8 *nickname);
```

### CONF_GetAspectRatio

**Wii only**

```c
s32 CONF_GetAspectRatio(void);
```

### CONF_GetEULA

**Wii only**

```c
s32 CONF_GetEULA(void);
```

### CONF_GetParentalPassword

**Wii only**

```c
s32 CONF_GetParentalPassword(s8 *password);
```

### CONF_GetParentalAnswer

**Wii only**

```c
s32 CONF_GetParentalAnswer(s8 *answer);
```

### CONF_GetWiiConnect24

**Wii only**

```c
s32 CONF_GetWiiConnect24(void);
```

### CONF_GetRegion

**Wii only**

```c
s32 CONF_GetRegion(void);
```

### CONF_GetArea

**Wii only**

```c
s32 CONF_GetArea(void);
```

### CONF_GetVideo

**Wii only**

```c
s32 CONF_GetVideo(void);
```

## Structures

### conf_pad_device

**Wii only**

```c
typedef struct _conf_pad_device {
    u8 bdaddr[6];
    char name[0x40];
} conf_pad_device;
```

### conf_pads

**Wii only**

```c
typedef struct _conf_pads {
    u8 num_registered;
    conf_pad_device registered[CONF_PAD_MAX_REGISTERED];
    conf_pad_device active[CONF_PAD_MAX_ACTIVE];
    conf_pad_device balance_board;
    conf_pad_device unknown;
} conf_pads;
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `CONF_EBADFILE` | `-0x6001` | Wii only |
| `CONF_ENOENT` | `-0x6002` | Wii only |
| `CONF_ETOOBIG` | `-0x6003` | Wii only |
| `CONF_ENOTINIT` | `-0x6004` | Wii only |
| `CONF_ENOTIMPL` | `-0x6005` | Wii only |
| `CONF_EBADVALUE` | `-0x6006` | Wii only |
| `CONF_ENOMEM` | `-0x6007` | Wii only |
| `CONF_ERR_OK` | `0` | Wii only |
| `CONF_PAD_MAX_REGISTERED` | `10` | Wii only |
| `CONF_PAD_MAX_ACTIVE` | `4` | Wii only |

## Not in libogc2

These are in libogc's `ogc/conf.h`, but not in libogc2.

- `CONF_PAD_ACTIVE_AND_OTHER`
- `CONF_PAD_TOTAL`
- `conf_pad_guest_device`
- `conf_pad_guests`
- `CONF_SaveChanges()`
- `CONF_SetPadDevices()`
- `CONF_GetPadGuestDevices()`
- `CONF_SetPadGuestDevices()`
