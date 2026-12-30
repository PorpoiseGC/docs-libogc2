<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/pad.h . Do not edit: change the headers, or written/. -->

# ogc/pad.h

`#include <ogc/pad.h>`

**Compared with libogc:** 75 new, 9 changed.

## Functions

### PAD_Init

```c
u32 PAD_Init(void);
```

### PAD_Sync

```c
u32 PAD_Sync(void);
```

### PAD_Read

```c
u32 PAD_Read(PADStatus *status);
```

### PAD_Reset

```c
u32 PAD_Reset(u32 mask);
```

### PAD_Recalibrate

```c
u32 PAD_Recalibrate(u32 mask);
```

### PAD_Clamp

```c
void PAD_Clamp(PADStatus *status);
```

### PAD_ControlAllMotors

**New in libogc2**

```c
void PAD_ControlAllMotors(const u32 *cmds);
```

### PAD_ControlMotor

```c
void PAD_ControlMotor(s32 chan, u32 cmd);
```

### PAD_SetAnalogMode

**New in libogc2**

```c
void PAD_SetAnalogMode(u32 mode);
```

### PAD_SetSamplingRate

**New in libogc2**

```c
void PAD_SetSamplingRate(u32 samplingrate);
```

### PAD_SetSpec

```c
void PAD_SetSpec(u32 spec);
```

### PAD_GetOrigin

**New in libogc2**

```c
void PAD_GetOrigin(PADStatus *origin);
```

### PAD_GetAnalogMode

**New in libogc2**

```c
u32 PAD_GetAnalogMode(void);
```

### PAD_GetSpec

**New in libogc2**

```c
u32 PAD_GetSpec(void);
```

### PAD_GetType

**New in libogc2**

```c
u32 PAD_GetType(s32 chan, u32 *type);
```

### PAD_IsBarrel

**New in libogc2**

```c
u32 PAD_IsBarrel(s32 chan);
```

### PAD_ScanPads

```c
u32 PAD_ScanPads(void);
```

### PAD_ButtonsUp

**Changed from libogc**

```c
u32 PAD_ButtonsUp(s32 chan);
```

In libogc:

```c
u16 PAD_ButtonsUp(int pad);
```

### PAD_ButtonsDown

**Changed from libogc**

```c
u32 PAD_ButtonsDown(s32 chan);
```

In libogc:

```c
u16 PAD_ButtonsDown(int pad);
```

### PAD_ButtonsHeld

**Changed from libogc**

```c
u32 PAD_ButtonsHeld(s32 chan);
```

In libogc:

```c
u16 PAD_ButtonsHeld(int pad);
```

### PAD_StickDeltaX

**New in libogc2**

```c
s16 PAD_StickDeltaX(s32 chan);
```

### PAD_StickDeltaY

**New in libogc2**

```c
s16 PAD_StickDeltaY(s32 chan);
```

### PAD_SubStickDeltaX

**New in libogc2**

```c
s16 PAD_SubStickDeltaX(s32 chan);
```

### PAD_SubStickDeltaY

**New in libogc2**

```c
s16 PAD_SubStickDeltaY(s32 chan);
```

### PAD_StickX

**Changed from libogc**

```c
s8 PAD_StickX(s32 chan);
```

In libogc:

```c
s8 PAD_StickX(int pad);
```

### PAD_StickY

**Changed from libogc**

```c
s8 PAD_StickY(s32 chan);
```

In libogc:

```c
s8 PAD_StickY(int pad);
```

### PAD_SubStickX

**Changed from libogc**

```c
s8 PAD_SubStickX(s32 chan);
```

In libogc:

```c
s8 PAD_SubStickX(int pad);
```

### PAD_SubStickY

**Changed from libogc**

```c
s8 PAD_SubStickY(s32 chan);
```

In libogc:

```c
s8 PAD_SubStickY(int pad);
```

### PAD_TriggerL

**Changed from libogc**

```c
u8 PAD_TriggerL(s32 chan);
```

In libogc:

```c
u8 PAD_TriggerL(int pad);
```

### PAD_TriggerR

**Changed from libogc**

```c
u8 PAD_TriggerR(s32 chan);
```

In libogc:

```c
u8 PAD_TriggerR(int pad);
```

### PAD_AnalogA

**New in libogc2**

```c
u8 PAD_AnalogA(s32 chan);
```

### PAD_AnalogB

**New in libogc2**

```c
u8 PAD_AnalogB(s32 chan);
```

### PAD_BarrelMic

**New in libogc2**

```c
s16 PAD_BarrelMic(s32 chan);
```

### PAD_SetSamplingCallback

```c
sampling_callback PAD_SetSamplingCallback(sampling_callback cb);
```

## Macros

### PAD_CHAN_BIT

**New in libogc2**

```c
#define PAD_CHAN_BIT(chan) (PAD_CHAN0_BIT>>(chan))
```

## Structures

### PADStatus

```c
typedef struct _padstatus {
    u16 button;
    s8 stickX;
    s8 stickY;
    s8 substickX;
    s8 substickY;
    u8 triggerL;
    u8 triggerR;
    u8 analogA;
    u8 analogB;
    s8 err;
} PADStatus;
```

## Types

### sampling_callback

```c
typedef void(* sampling_callback) (void);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `PAD_CHAN0` | `0` |  |
| `PAD_CHAN1` | `1` |  |
| `PAD_CHAN2` | `2` |  |
| `PAD_CHAN3` | `3` |  |
| `PAD_CHANMAX` | `4` |  |
| `PAD_CHAN0_BIT` | `0x80000000` |  |
| `PAD_CHAN1_BIT` | `0x40000000` |  |
| `PAD_CHAN2_BIT` | `0x20000000` |  |
| `PAD_CHAN3_BIT` | `0x10000000` |  |
| `PAD_MOTOR_STOP` | `0` |  |
| `PAD_MOTOR_RUMBLE` | `1` |  |
| `PAD_MOTOR_STOP_HARD` | `2` |  |
| `PAD_ERR_NONE` | `0` |  |
| `PAD_ERR_NO_CONTROLLER` | `-1` |  |
| `PAD_ERR_NOT_READY` | `-2` |  |
| `PAD_ERR_TRANSFER` | `-3` |  |
| `PAD_BUTTON_LEFT` | `0x0001` |  |
| `PAD_BUTTON_RIGHT` | `0x0002` |  |
| `PAD_BUTTON_DOWN` | `0x0004` |  |
| `PAD_BUTTON_UP` | `0x0008` |  |
| `PAD_BUTTON_Z` | `0x0010` | New |
| `PAD_BUTTON_R` | `0x0020` | New |
| `PAD_BUTTON_L` | `0x0040` | New |
| `PAD_BUTTON_A` | `0x0100` |  |
| `PAD_BUTTON_B` | `0x0200` |  |
| `PAD_BUTTON_X` | `0x0400` |  |
| `PAD_BUTTON_Y` | `0x0800` |  |
| `PAD_BUTTON_MENU` | `0x1000` |  |
| `PAD_BUTTON_START` | `0x1000` |  |
| `PAD_BUTTON_ALL` | `0x1F7F` | New |
| `PAD_TRIGGER_Z` | `PAD_BUTTON_Z` |  |
| `PAD_TRIGGER_R` | `PAD_BUTTON_R` |  |
| `PAD_TRIGGER_L` | `PAD_BUTTON_L` |  |
| `PAD_BUTTON_BLUE_MINUS` | `0x0001` | New |
| `PAD_BUTTON_BLUE_DOWN` | `0x0002` | New |
| `PAD_BUTTON_BLUE_SQUARE` | `0x0004` | New |
| `PAD_BUTTON_BLUE_LEFT` | `0x0008` | New |
| `PAD_BUTTON_ORANGE_DOWN` | `0x0010` | New |
| `PAD_BUTTON_ORANGE_SQUARE` | `0x0100` | New |
| `PAD_BUTTON_ORANGE_UP` | `0x0200` | New |
| `PAD_BUTTON_ORANGE_PLUS` | `0x0400` | New |
| `PAD_BUTTON_ORANGE_RIGHT` | `0x0800` | New |
| `PAD_BUTTON_BLUE_UP` | `0x1000` | New |
| `PADEX_STICK_LEFT` | `(0x0001<<16)` | New |
| `PADEX_STICK_RIGHT` | `(0x0002<<16)` | New |
| `PADEX_STICK_DOWN` | `(0x0004<<16)` | New |
| `PADEX_STICK_UP` | `(0x0008<<16)` | New |
| `PADEX_SUBSTICK_LEFT` | `(0x0010<<16)` | New |
| `PADEX_SUBSTICK_RIGHT` | `(0x0020<<16)` | New |
| `PADEX_SUBSTICK_DOWN` | `(0x0040<<16)` | New |
| `PADEX_SUBSTICK_UP` | `(0x0080<<16)` | New |
| `PADEX_BUTTON_C_LEFT` | `(0x0100<<16)` | New |
| `PADEX_BUTTON_C_RIGHT` | `(0x0200<<16)` | New |
| `PADEX_BUTTON_C_DOWN` | `(0x0400<<16)` | New |
| `PADEX_BUTTON_C_UP` | `(0x0800<<16)` | New |
| `PADEX_TRIGGER_R` | `(0x1000<<16)` | New |
| `PADEX_TRIGGER_L` | `(0x2000<<16)` | New |
| `PADEX_ANALOG_A` | `(0x4000<<16)` | New |
| `PADEX_ANALOG_B` | `(0x8000<<16)` | New |
| `PADEX_BUTTON_BLUE_LEFT` | `PAD_BUTTON_LEFT` | New |
| `PADEX_BUTTON_BLUE_SQUARE` | `PAD_BUTTON_RIGHT` | New |
| `PADEX_BUTTON_BLUE_DOWN` | `PAD_BUTTON_DOWN` | New |
| `PADEX_BUTTON_BLUE_UP` | `PAD_BUTTON_UP` | New |
| `PADEX_BUTTON_BLUE_MINUS` | `PAD_BUTTON_Z` | New |
| `PADEX_BUTTON_ORANGE_PLUS` | `PAD_BUTTON_START` | New |
| `PADEX_BUTTON_ORANGE_SQUARE` | `PADEX_BUTTON_C_LEFT` | New |
| `PADEX_BUTTON_ORANGE_RIGHT` | `PADEX_BUTTON_C_RIGHT` | New |
| `PADEX_BUTTON_ORANGE_DOWN` | `PADEX_BUTTON_C_DOWN` | New |
| `PADEX_BUTTON_ORANGE_UP` | `PADEX_BUTTON_C_UP` | New |
| `PADEX_BARREL_LEFT` | `PADEX_ANALOG_B` | New |
| `PADEX_BARREL_RIGHT` | `PADEX_ANALOG_A` | New |
| `PADEX_BARREL_MIC` | `0x0080` | New |
| `PADEX_MOUSE_LEFT` | `PAD_BUTTON_A` | New |
| `PADEX_MOUSE_RIGHT` | `PAD_BUTTON_B` | New |
| `PADEX_STEERING_LEFT` | `PADEX_STICK_LEFT` | New |
| `PADEX_STEERING_RIGHT` | `PADEX_STICK_RIGHT` | New |
| `PADEX_PEDAL_GAS` | `PADEX_ANALOG_A` | New |
| `PADEX_PEDAL_BRAKE` | `PADEX_ANALOG_B` | New |
| `PADEX_PADDLE_LEFT` | `PADEX_TRIGGER_L` | New |
| `PADEX_PADDLE_RIGHT` | `PADEX_TRIGGER_R` | New |
| `PAD_MouseX` | `PAD_StickDeltaX` | New |
| `PAD_MouseY` | `PAD_StickDeltaY` | New |
| `PAD_SteeringDelta` | `PAD_StickDeltaX` | New |
| `PAD_Steering` | `PAD_StickX` | New |
| `PAD_PedalGas` | `PAD_AnalogA` | New |
| `PAD_PedalBrake` | `PAD_AnalogB` | New |
| `PAD_PaddleLeft` | `PAD_TriggerL` | New |
| `PAD_PaddleRight` | `PAD_TriggerR` | New |
