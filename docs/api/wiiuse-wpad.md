<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/wiiuse/wpad.h . Do not edit: change the headers, or written/. -->

# wiiuse/wpad.h

`#include <wiiuse/wpad.h>`

**Compared with libogc:** 6 new, 37 changed, 22 [no longer there](#not-in-libogc2).

## Functions

### WPAD_Init

```c
s32 WPAD_Init(void);
```

### WPAD_ControlLed

**New in libogc2**

```c
s32 WPAD_ControlLed(s32 chan, s32 leds);
```

### WPAD_ControlSpeaker

```c
s32 WPAD_ControlSpeaker(s32 chan, s32 enable);
```

### WPAD_ReadEvent

```c
s32 WPAD_ReadEvent(s32 chan, WPADData *data);
```

### WPAD_DroppedEvents

```c
s32 WPAD_DroppedEvents(s32 chan);
```

### WPAD_Flush

```c
s32 WPAD_Flush(s32 chan);
```

### WPAD_ReadPending

```c
s32 WPAD_ReadPending(s32 chan, WPADDataCallback datacb);
```

### WPAD_SetDataFormat

```c
s32 WPAD_SetDataFormat(s32 chan, s32 fmt);
```

### WPAD_SetMotionPlus

```c
s32 WPAD_SetMotionPlus(s32 chan, u8 enable);
```

### WPAD_SetVRes

```c
s32 WPAD_SetVRes(s32 chan, u32 xres, u32 yres);
```

### WPAD_GetStatus

```c
s32 WPAD_GetStatus(void);
```

### WPAD_Probe

```c
s32 WPAD_Probe(s32 chan, u32 *type);
```

### WPAD_SetEventBufs

```c
s32 WPAD_SetEventBufs(s32 chan, WPADData *bufs, u32 cnt);
```

### WPAD_Disconnect

```c
s32 WPAD_Disconnect(s32 chan);
```

### WPAD_IsSpeakerEnabled

```c
s32 WPAD_IsSpeakerEnabled(s32 chan);
```

### WPAD_SendStreamData

```c
s32 WPAD_SendStreamData(s32 chan, void *buf, u32 len);
```

### WPAD_Shutdown

**Changed from libogc**

```c
void WPAD_Shutdown(void);
```

In libogc:

```c
s32 WPAD_Shutdown(void);
```

### WPAD_SetIdleTimeout

```c
void WPAD_SetIdleTimeout(u32 seconds);
```

### WPAD_SetPowerButtonCallback

```c
void WPAD_SetPowerButtonCallback(WPADShutdownCallback cb);
```

### WPAD_SetBatteryDeadCallback

```c
void WPAD_SetBatteryDeadCallback(WPADShutdownCallback cb);
```

### WPAD_ScanPads

```c
s32 WPAD_ScanPads(void);
```

### WPAD_Rumble

```c
s32 WPAD_Rumble(s32 chan, int status);
```

### WPAD_SetIdleThresholds

```c
s32 WPAD_SetIdleThresholds(
    s32 chan,
    s32 btns,
    s32 ir,
    s32 accel,
    s32 js,
    s32 wb,
    s32 mp
);
```

### WPAD_EncodeData

```c
void WPAD_EncodeData(
    WPADEncStatus *info,
    u32 flag,
    const s16 *pcmSamples,
    s32 numSamples,
    u8 *encData
);
```

### WPAD_Data

```c
WPADData *WPAD_Data(int chan);
```

### WPAD_BatteryLevel

```c
u8 WPAD_BatteryLevel(int chan);
```

### WPAD_ButtonsUp

```c
u32 WPAD_ButtonsUp(int chan);
```

### WPAD_ButtonsDown

```c
u32 WPAD_ButtonsDown(int chan);
```

### WPAD_ButtonsHeld

```c
u32 WPAD_ButtonsHeld(int chan);
```

### WPAD_IR

```c
void WPAD_IR(int chan, struct ir_t *ir);
```

### WPAD_Orientation

```c
void WPAD_Orientation(int chan, struct orient_t *orient);
```

### WPAD_GForce

```c
void WPAD_GForce(int chan, struct gforce_t *gforce);
```

### WPAD_Accel

```c
void WPAD_Accel(int chan, struct vec3w_t *accel);
```

### WPAD_Expansion

```c
void WPAD_Expansion(int chan, struct expansion_t *exp);
```

## Structures

### WPADData

```c
typedef struct _wpad_data {
    s16 err;
    u32 data_present;
    u8 battery_level;
    u32 btns_h;
    u32 btns_l;
    u32 btns_d;
    u32 btns_u;
    struct ir_t ir;
    struct vec3w_t accel;
    struct orient_t orient;
    struct gforce_t gforce;
    struct expansion_t exp;
} WPADData;
```

### WPADEncStatus

```c
typedef struct _wpad_encstatus {
    u8 data[32];
} WPADEncStatus;
```

## Types

### WPAD_CHAN_ALL and others

**Changed from libogc**

```c
enum {
    WPAD_CHAN_ALL = -1,
    WPAD_CHAN_0,
    WPAD_CHAN_1,
    WPAD_CHAN_2,
    WPAD_CHAN_3,
    WPAD_BALANCE_BOARD,
    WPAD_MAX_WIIMOTES,
};
```

In libogc:

```c
enum {
    WPAD_CHAN_ALL = -1,
    WPAD_CHAN_0,
    WPAD_CHAN_1,
    WPAD_CHAN_2,
    WPAD_CHAN_3,
    WPAD_BALANCE_BOARD,
    WPAD_CHAN_UNKNOWN,
    WPAD_MAX_DEVICES,
};
```

### WPAD_EXP_NONE and others

```c
enum {
    WPAD_EXP_NONE = 0,
    WPAD_EXP_NUNCHUK,
    WPAD_EXP_CLASSIC,
    WPAD_EXP_GUITARHERO3,
    WPAD_EXP_WIIBOARD,
    WPAD_EXP_UNKNOWN = 255,
};
```

### WPAD_FMT_BTNS and others

```c
enum {
    WPAD_FMT_BTNS = 0,
    WPAD_FMT_BTNS_ACC,
    WPAD_FMT_BTNS_ACC_IR,
};
```

### WPAD_STATE_DISABLED and others

```c
enum {
    WPAD_STATE_DISABLED,
    WPAD_STATE_ENABLING,
    WPAD_STATE_ENABLED,
};
```

### WPADDataCallback

```c
typedef void(* WPADDataCallback) (s32 chan, const WPADData *data);
```

### WPADShutdownCallback

```c
typedef void(* WPADShutdownCallback) (s32 chan);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `WPAD_MAX_IR_DOTS` | `4` |  |
| `WPAD_LED_NONE` | `0x00` | New |
| `WPAD_LED_1` | `0x01` | New |
| `WPAD_LED_2` | `0x02` | New |
| `WPAD_LED_3` | `0x04` | New |
| `WPAD_LED_4` | `0x08` | New |
| `WPAD_BUTTON_LEFT` | `0x0001` | Was `0x0100` |
| `WPAD_BUTTON_RIGHT` | `0x0002` | Was `0x0200` |
| `WPAD_BUTTON_DOWN` | `0x0004` | Was `0x0400` |
| `WPAD_BUTTON_UP` | `0x0008` | Was `0x0800` |
| `WPAD_BUTTON_PLUS` | `0x0010` | Was `0x1000` |
| `WPAD_BUTTON_2` | `0x0100` | Was `0x0001` |
| `WPAD_BUTTON_1` | `0x0200` | Was `0x0002` |
| `WPAD_BUTTON_B` | `0x0400` | Was `0x0004` |
| `WPAD_BUTTON_A` | `0x0800` | Was `0x0008` |
| `WPAD_BUTTON_MINUS` | `0x1000` | Was `0x0010` |
| `WPAD_BUTTON_HOME` | `0x8000` | Was `0x0080` |
| `WPAD_NUNCHUK_BUTTON_Z` | `(0x0001u<<16)` |  |
| `WPAD_NUNCHUK_BUTTON_C` | `(0x0002u<<16)` |  |
| `WPAD_CLASSIC_BUTTON_FULL_R` | `(0x0002u<<16)` | Was `(0x0200u<<16)` |
| `WPAD_CLASSIC_BUTTON_PLUS` | `(0x0004u<<16)` | Was `(0x0400u<<16)` |
| `WPAD_CLASSIC_BUTTON_HOME` | `(0x0008u<<16)` | Was `(0x0800u<<16)` |
| `WPAD_CLASSIC_BUTTON_MINUS` | `(0x0010u<<16)` | Was `(0x1000u<<16)` |
| `WPAD_CLASSIC_BUTTON_FULL_L` | `(0x0020u<<16)` | Was `(0x2000u<<16)` |
| `WPAD_CLASSIC_BUTTON_DOWN` | `(0x0040u<<16)` | Was `(0x4000u<<16)` |
| `WPAD_CLASSIC_BUTTON_RIGHT` | `(0x0080u<<16)` | Was `(0x8000u<<16)` |
| `WPAD_CLASSIC_BUTTON_UP` | `(0x0100u<<16)` | Was `(0x0001u<<16)` |
| `WPAD_CLASSIC_BUTTON_LEFT` | `(0x0200u<<16)` | Was `(0x0002u<<16)` |
| `WPAD_CLASSIC_BUTTON_ZR` | `(0x0400u<<16)` | Was `(0x0004u<<16)` |
| `WPAD_CLASSIC_BUTTON_X` | `(0x0800u<<16)` | Was `(0x0008u<<16)` |
| `WPAD_CLASSIC_BUTTON_A` | `(0x1000u<<16)` | Was `(0x0010u<<16)` |
| `WPAD_CLASSIC_BUTTON_Y` | `(0x2000u<<16)` | Was `(0x0020u<<16)` |
| `WPAD_CLASSIC_BUTTON_B` | `(0x4000u<<16)` | Was `(0x0040u<<16)` |
| `WPAD_CLASSIC_BUTTON_ZL` | `(0x8000u<<16)` | Was `(0x0080u<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_PLUS` | `(0x0004u<<16)` | Was `(0x0400<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_MINUS` | `(0x0010u<<16)` | Was `(0x1000<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_STRUM_DOWN` | `(0x0040u<<16)` | Was `(0x4000<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_STRUM_UP` | `(0x0100u<<16)` | Was `(0x0001<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_YELLOW` | `(0x0800u<<16)` | Was `(0x0008<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_GREEN` | `(0x1000u<<16)` | Was `(0x0010<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_BLUE` | `(0x2000u<<16)` | Was `(0x0020<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_RED` | `(0x4000u<<16)` | Was `(0x0040<<16)` |
| `WPAD_GUITAR_HERO_3_BUTTON_ORANGE` | `(0x8000u<<16)` | Was `(0x0080<<16)` |
| `WPAD_ERR_NONE` | `0` |  |
| `WPAD_ERR_NO_CONTROLLER` | `-1` |  |
| `WPAD_ERR_NOT_READY` | `-2` |  |
| `WPAD_ERR_TRANSFER` | `-3` |  |
| `WPAD_ERR_NONEREGISTERED` | `-4` |  |
| `WPAD_ERR_UNKNOWN` | `-5` |  |
| `WPAD_ERR_BAD_CHANNEL` | `-6` |  |
| `WPAD_ERR_QUEUE_EMPTY` | `-7` |  |
| `WPAD_ERR_BADVALUE` | `-8` |  |
| `WPAD_ERR_BADCONF` | `-9` |  |
| `WPAD_DATA_BUTTONS` | `0x01` |  |
| `WPAD_DATA_ACCEL` | `0x02` |  |
| `WPAD_DATA_EXPANSION` | `0x04` |  |
| `WPAD_DATA_IR` | `0x08` |  |
| `WPAD_ENC_FIRST` | `0x00` |  |
| `WPAD_ENC_CONT` | `0x01` |  |
| `WPAD_THRESH_IGNORE` | `-1` |  |
| `WPAD_THRESH_ANY` | `0` |  |
| `WPAD_THRESH_DEFAULT_BUTTONS` | `0` |  |
| `WPAD_THRESH_DEFAULT_IR` | `WPAD_THRESH_IGNORE` |  |
| `WPAD_THRESH_DEFAULT_ACCEL` | `20` |  |
| `WPAD_THRESH_DEFAULT_JOYSTICK` | `2` |  |
| `WPAD_THRESH_DEFAULT_BALANCEBOARD` | `60` |  |
| `WPAD_THRESH_DEFAULT_MOTION_PLUS` | `100` |  |

## Not in libogc2

These are in libogc's `wiiuse/wpad.h`, but not in libogc2.

- `WPAD_MAX_WIIMOTES`
- `WPAD_WII_U_PRO_BUTTON_RSTICK`
- `WPAD_WII_U_PRO_BUTTON_LSTICK`
- `WPAD_DISCON_AUTH_FAILURE`
- `WPAD_DISCON_TIMEOUT`
- `WPAD_DISCON_SYNC_PRESSED`
- `WPAD_DISCON_BATTERY_DIED`
- `WPAD_DISCON_POWER_OFF`
- `WPAD_DISCON_IDLE_TIMEOUT`
- `WPAD_DISCON_REPEATED_ATTEMPTS`
- `WPADDisconnectCallback`
- `WPADStatusCallback`
- `WPADHostSyncBtnCallback`
- `WPAD_Search()`
- `WPAD_StopSearch()`
- `WPAD_StartPairing()`
- `WPAD_WipeSavedControllers()`
- `WPAD_SetDisconnectCallback()`
- `WPAD_SetHostSyncButtonCallback()`
- `WPAD_SetStatusCallback()`
- `WPAD_PadStatus()`
- `WPAD_IsBatteryCritical()`
