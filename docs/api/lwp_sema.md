<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_sema.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_sema.h

`#include <ogc/lwp_sema.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __lwp_sema_initialize

**New in libogc2**

```c
void __lwp_sema_initialize(
    lwp_sema *sema,
    lwp_semattr *attrs,
    u32 init_count
);
```

### __lwp_sema_surrender

**New in libogc2**

```c
u32 __lwp_sema_surrender(lwp_sema *sema, u32 id);
```

### __lwp_sema_seize

**New in libogc2**

```c
u32 __lwp_sema_seize(lwp_sema *sema, u32 id, u32 wait_status, s64 timeout);
```

### __lwp_sema_flush

**New in libogc2**

```c
void __lwp_sema_flush(lwp_sema *sema, u32 status);
```

## Structures

### lwp_semattr

**New in libogc2**

```c
typedef struct _lwpsemattr {
    u32 max_cnt;
    u32 mode;
} lwp_semattr;
```

### lwp_sema

**New in libogc2**

```c
typedef struct _lwpsema {
    lwp_thrqueue wait_queue;
    lwp_semattr attrs;
    u32 count;
} lwp_sema;
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_SEMA_MODEFIFO` | `0` | New |
| `LWP_SEMA_MODEPRIORITY` | `1` | New |
| `LWP_SEMA_SUCCESSFUL` | `0` | New |
| `LWP_SEMA_UNSATISFIED_NOWAIT` | `1` | New |
| `LWP_SEMA_DELETED` | `2` | New |
| `LWP_SEMA_TIMEOUT` | `3` | New |
| `LWP_SEMA_MAXCNT_EXCEEDED` | `4` | New |
