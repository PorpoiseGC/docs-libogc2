<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/lwp_priority.h

`#include <ogc/lwp_priority.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __lwp_priority_init

**New in libogc2**

```c
void __lwp_priority_init(void);
```

## Structures

### prio_cntrl

**New in libogc2**

```c
typedef struct _priocntrl {
    u32 *minor;
    u32 ready_minor;
    u32 ready_major;
    u32 block_minor;
    u32 block_major;
} prio_cntrl;
```

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `_prio_major_bitmap` | `vu32` | New |
| `_prio_bitmap` | `u32[]` | New |

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_PRIO_MIN` | `0` | New |
| `LWP_PRIO_MAX` | `255` | New |
