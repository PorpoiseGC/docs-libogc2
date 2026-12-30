<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/stm.h . Do not edit: change the headers, or written/. -->

# ogc/stm.h

`#include <ogc/stm.h>`

**Wii only**

**Compared with libogc:** no differences.

## Functions

### __STM_Init

**Wii only**

```c
s32 __STM_Init(void);
```

### __STM_Close

**Wii only**

```c
s32 __STM_Close(void);
```

### STM_ShutdownToStandby

**Wii only**

```c
s32 STM_ShutdownToStandby(void);
```

### STM_ShutdownToIdle

**Wii only**

```c
s32 STM_ShutdownToIdle(void);
```

### STM_SetLedMode

**Wii only**

```c
s32 STM_SetLedMode(u32 mode);
```

### STM_RebootSystem

**Wii only**

```c
s32 STM_RebootSystem(void);
```

### STM_RegisterEventHandler

**Wii only**

```c
stmcallback STM_RegisterEventHandler(stmcallback newhandler);
```

## Types

### stmcallback

**Wii only**

```c
typedef void(* stmcallback) (u32 event);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `STM_EVENT_RESET` | `0x00020000` | Wii only |
| `STM_EVENT_POWER` | `0x00000800` | Wii only |
| `STM_EINVAL` | `-0x2004` | Wii only |
| `STM_ENOTINIT` | `-0x2100` | Wii only |
| `STM_ENOHANDLER` | `-0x2101` | Wii only |
