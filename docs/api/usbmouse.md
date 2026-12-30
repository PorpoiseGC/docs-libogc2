<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/usbmouse.h . Do not edit: change the headers, or written/. -->

# ogc/usbmouse.h

`#include <ogc/usbmouse.h>`

**Wii only**

**Compared with libogc:** no differences.

## Functions

### MOUSE_Init

**Wii only**

```c
s32 MOUSE_Init(void);
```

### MOUSE_Deinit

**Wii only**

```c
s32 MOUSE_Deinit(void);
```

### MOUSE_GetEvent

**Wii only**

```c
s32 MOUSE_GetEvent(mouse_event *event);
```

### MOUSE_FlushEvents

**Wii only**

```c
s32 MOUSE_FlushEvents(void);
```

### MOUSE_IsConnected

**Wii only**

```c
bool MOUSE_IsConnected(void);
```

## Structures

### mouse_event

**Wii only**

```c
typedef struct {
    u8 button;
    int rx;
    int ry;
    int rz;
} mouse_event;
```
