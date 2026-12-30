<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/wiikeyboard/usbkeyboard.h . Do not edit: change the headers, or written/. -->

# wiikeyboard/usbkeyboard.h

`#include <wiikeyboard/usbkeyboard.h>`

**Compared with libogc:** no differences.

## Functions

### USBKeyboard_Initialize

```c
s32 USBKeyboard_Initialize(void);
```

### USBKeyboard_Deinitialize

```c
s32 USBKeyboard_Deinitialize(void);
```

### USBKeyboard_Open

```c
s32 USBKeyboard_Open(const eventcallback cb);
```

### USBKeyboard_Close

```c
void USBKeyboard_Close(void);
```

### USBKeyboard_IsConnected

```c
bool USBKeyboard_IsConnected(void);
```

### USBKeyboard_Scan

```c
s32 USBKeyboard_Scan(void);
```

### USBKeyboard_SetLed

```c
s32 USBKeyboard_SetLed(const USBKeyboard_led led, bool on);
```

### USBKeyboard_ToggleLed

```c
s32 USBKeyboard_ToggleLed(const USBKeyboard_led led);
```

## Structures

### USBKeyboard_event

```c
struct USBKeyboard_event {
    USBKeyboard_eventType type;
    u8 keyCode;
};
```

## Types

### USBKeyboard_eventType

```c
enum USBKeyboard_eventType {
    USBKEYBOARD_PRESSED = 0,
    USBKEYBOARD_RELEASED,
    USBKEYBOARD_DISCONNECTED,
};
```

### USBKeyboard_led

```c
enum USBKeyboard_led {
    USBKEYBOARD_LEDNUM = 0,
    USBKEYBOARD_LEDCAPS,
    USBKEYBOARD_LEDSCROLL,
};
```

### eventcallback

```c
typedef void(* eventcallback) (USBKeyboard_event event);
```
