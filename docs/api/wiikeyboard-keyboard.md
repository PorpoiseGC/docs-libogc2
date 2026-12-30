<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/wiikeyboard/keyboard.h . Do not edit: change the headers, or written/. -->

# wiikeyboard/keyboard.h

`#include <wiikeyboard/keyboard.h>`

**Compared with libogc:** no differences.

## Functions

### KEYBOARD_Init

```c
s32 KEYBOARD_Init(keyPressCallback keypress_cb);
```

### KEYBOARD_Deinit

```c
s32 KEYBOARD_Deinit(void);
```

### KEYBOARD_GetEvent

```c
s32 KEYBOARD_GetEvent(keyboard_event *event);
```

### KEYBOARD_FlushEvents

```c
s32 KEYBOARD_FlushEvents(void);
```

## Macros

### MOD_ONESET

```c
#define MOD_ONESET(val, mask) (((val) & (mask)) != 0)
```

### MOD_ALLSET

```c
#define MOD_ALLSET(val, mask) (((val) & (mask)) == (mask))
```

## Structures

### keyboard_event

```c
typedef struct {
    keyboard_event_type type;
    u16 modifiers;
    u8 keycode;
    u16 symbol;
} keyboard_event;
```

## Types

### keyboard_event_type

```c
enum keyboard_event_type {
    KEYBOARD_CONNECTED,
    KEYBOARD_DISCONNECTED,
    KEYBOARD_PRESSED,
    KEYBOARD_RELEASED,
};
```

### keyPressCallback

```c
typedef void(* keyPressCallback) (char symbol);
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `MOD_SHIFT_L` | `(1 << 0)` |
| `MOD_SHIFT_R` | `(1 << 1)` |
| `MOD_SHIFTLOCK` | `(1 << 2)` |
| `MOD_CAPSLOCK` | `(1 << 3)` |
| `MOD_CONTROL_L` | `(1 << 4)` |
| `MOD_CONTROL_R` | `(1 << 5)` |
| `MOD_META_L` | `(1 << 6)` |
| `MOD_META_R` | `(1 << 7)` |
| `MOD_MODESHIFT` | `(1 << 8)` |
| `MOD_NUMLOCK` | `(1 << 9)` |
| `MOD_COMPOSE` | `(1 << 10)` |
| `MOD_HOLDSCREEN` | `(1 << 11)` |
| `MOD_COMMAND` | `(1 << 12)` |
| `MOD_COMMAND1` | `(1 << 13)` |
| `MOD_COMMAND2` | `(1 << 14)` |
| `MOD_MODELOCK` | `(1 << 15)` |
| `MOD_ANYSHIFT` | `(MOD_SHIFT_L \| MOD_SHIFT_R \| MOD_SHIFTLOCK)` |
| `MOD_ANYCONTROL` | `(MOD_CONTROL_L \| MOD_CONTROL_R)` |
| `MOD_ANYMETA` | `(MOD_META_L \| MOD_META_R)` |
