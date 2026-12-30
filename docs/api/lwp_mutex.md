<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_mutex.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_mutex.h

`#include <ogc/lwp_mutex.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __lwp_mutex_initialize

**New in libogc2**

```c
void __lwp_mutex_initialize(
    lwp_mutex *mutex,
    lwp_mutex_attr *attrs,
    u32 init_lock
);
```

### __lwp_mutex_surrender

**New in libogc2**

```c
u32 __lwp_mutex_surrender(lwp_mutex *mutex);
```

### __lwp_mutex_seize_irq_blocking

**New in libogc2**

```c
void __lwp_mutex_seize_irq_blocking(lwp_mutex *mutex, s64 timeout);
```

### __lwp_mutex_flush

**New in libogc2**

```c
void __lwp_mutex_flush(lwp_mutex *mutex, u32 status);
```

## Structures

### lwp_mutex_attr

**New in libogc2**

```c
typedef struct _lwpmutexattr {
    u32 mode;
    u32 nest_behavior;
    u8 prioceil,onlyownerrelease;
} lwp_mutex_attr;
```

### lwp_mutex

**New in libogc2**

```c
typedef struct _lwpmutex {
    lwp_thrqueue wait_queue;
    lwp_mutex_attr atrrs;
    u32 lock,nest_cnt,blocked_cnt;
    lwp_cntrl *holder;
} lwp_mutex;
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_MUTEX_LOCKED` | `0` | New |
| `LWP_MUTEX_UNLOCKED` | `1` | New |
| `LWP_MUTEX_NEST_ACQUIRE` | `0` | New |
| `LWP_MUTEX_NEST_ERROR` | `1` | New |
| `LWP_MUTEX_NEST_BLOCK` | `2` | New |
| `LWP_MUTEX_FIFO` | `0` | New |
| `LWP_MUTEX_PRIORITY` | `1` | New |
| `LWP_MUTEX_INHERITPRIO` | `2` | New |
| `LWP_MUTEX_PRIORITYCEIL` | `3` | New |
| `LWP_MUTEX_SUCCESSFUL` | `0` | New |
| `LWP_MUTEX_UNSATISFIED_NOWAIT` | `1` | New |
| `LWP_MUTEX_NEST_NOTALLOWED` | `2` | New |
| `LWP_MUTEX_NOTOWNER` | `3` | New |
| `LWP_MUTEX_DELETED` | `4` | New |
| `LWP_MUTEX_TIMEOUT` | `5` | New |
| `LWP_MUTEX_CEILINGVIOL` | `6` | New |
