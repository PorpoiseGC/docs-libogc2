<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/si_steering.h . Do not edit: change the headers, or written/. -->

# ogc/si_steering.h

`#include <ogc/si_steering.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### SI_InitSteering

**New in libogc2**

```c
void SI_InitSteering(void);
```

### SI_ResetSteering

**New in libogc2**

```c
s32 SI_ResetSteering(s32 chan);
```

### SI_ResetSteeringAsync

**New in libogc2**

```c
s32 SI_ResetSteeringAsync(s32 chan, SISteeringCallback callback);
```

### SI_ReadSteering

**New in libogc2**

```c
s32 SI_ReadSteering(s32 chan, SISteeringStatus *status);
```

### SI_SetSteeringSamplingCallback

**New in libogc2**

```c
SISteeringSamplingCallback SI_SetSteeringSamplingCallback(
    SISteeringSamplingCallback callback
);
```

### SI_ControlSteering

**New in libogc2**

```c
void SI_ControlSteering(s32 chan, u32 control, s32 steering);
```

## Structures

### SISteeringStatus

**New in libogc2**

```c
typedef struct SISteeringStatus {
    u16 button;
    u8 status;
    s8 steering;
    u8 gas;
    u8 brake;
    u8 left;
    u8 right;
    s8 err;
} SISteeringStatus;
```

## Types

### SISteeringCallback

**New in libogc2**

```c
typedef void(* SISteeringCallback) (s32 chan, s32 result);
```

### SISteeringSamplingCallback

**New in libogc2**

```c
typedef void(* SISteeringSamplingCallback) (void);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `SI_STEERING_ERR_READY` | `0` | New |
| `SI_STEERING_ERR_NO_CONTROLLER` | `-1` | New |
| `SI_STEERING_ERR_BUSY` | `-2` | New |
| `SI_STEERING_ERR_TRANSFER` | `-3` | New |
| `SI_STEERING_BUTTON_LEFT` | `0x0001` | New |
| `SI_STEERING_BUTTON_RIGHT` | `0x0002` | New |
| `SI_STEERING_BUTTON_DOWN` | `0x0004` | New |
| `SI_STEERING_BUTTON_UP` | `0x0008` | New |
| `SI_STEERING_BUTTON_Z` | `0x0010` | New |
| `SI_STEERING_BUTTON_R` | `0x0020` | New |
| `SI_STEERING_BUTTON_L` | `0x0040` | New |
| `SI_STEERING_BUTTON_A` | `0x0100` | New |
| `SI_STEERING_BUTTON_B` | `0x0200` | New |
| `SI_STEERING_BUTTON_X` | `0x0400` | New |
| `SI_STEERING_BUTTON_Y` | `0x0800` | New |
| `SI_STEERING_BUTTON_START` | `0x1000` | New |
| `SI_STEERING_BUTTON_ALL` | `0x1F7F` | New |
| `SI_STEERING_TRIGGER_Z` | `SI_STEERING_BUTTON_Z` | New |
| `SI_STEERING_TRIGGER_R` | `SI_STEERING_BUTTON_R` | New |
| `SI_STEERING_TRIGGER_L` | `SI_STEERING_BUTTON_L` | New |
| `SI_STEERING_STATUS_MTR_EN` | `0x01` | New |
| `SI_STEERING_STATUS_MTR_BK` | `0x02` | New |
| `SI_STEERING_STATUS_POWER` | `0x04` | New |
| `SI_STEERING_STATUS_PEDAL` | `0x08` | New |
| `SI_STEERING_CONTROL_BRAKE` | `0x000` | New |
| `SI_STEERING_CONTROL_STANDBY` | `0x400` | New |
| `SI_STEERING_CONTROL_DRIVE` | `0x600` | New |
| `SI_STEERING_CONTROL_MASK` | `0x600` | New |
