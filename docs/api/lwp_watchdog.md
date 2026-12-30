<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_watchdog.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_watchdog.h

`#include <ogc/lwp_watchdog.h>`

**Compared with libogc:** 20 new, 1 [no longer there](#not-in-libogc2).

## Functions

### __lwp_watchdog_init

**New in libogc2**

```c
void __lwp_watchdog_init(void);
```

### __lwp_watchdog_settimer

**New in libogc2**

```c
void __lwp_watchdog_settimer(wd_cntrl *wd);
```

### __lwp_wd_insert

**New in libogc2**

```c
void __lwp_wd_insert(lwp_queue *header, wd_cntrl *wd);
```

### __lwp_wd_remove

**New in libogc2**

```c
u32 __lwp_wd_remove(lwp_queue *header, wd_cntrl *wd);
```

### __lwp_wd_tickle

**New in libogc2**

```c
void __lwp_wd_tickle(lwp_queue *queue);
```

### __lwp_wd_adjust

**New in libogc2**

```c
void __lwp_wd_adjust(lwp_queue *queue, u32 dir, s64 interval);
```

## Macros

### LWP_WD_ABS

**New in libogc2**

```c
#define LWP_WD_ABS(x) ((s64)(x)>0?(s64)(x):-((s64)(x)))
```

## Structures

### wd_cntrl

**New in libogc2**

```c
typedef struct _wdcntrl {
    lwp_node node;
    u64 start;
    u32 id;
    u32 state;
    u64 fire;
    wd_service_routine routine;
    void *usr_data;
} wd_cntrl;
```

## Types

### wd_service_routine

**New in libogc2**

```c
typedef void(* wd_service_routine) (void *);
```

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `_wd_sync_level` | `vu32` | New |
| `_wd_sync_count` | `vu32` | New |
| `_wd_ticks_since_boot` | `u32` | New |
| `_wd_ticks_queue` | `lwp_queue` | New |

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_WD_INACTIVE` | `0` | New |
| `LWP_WD_INSERTED` | `1` | New |
| `LWP_WD_ACTIVE` | `2` | New |
| `LWP_WD_REMOVE` | `3` | New |
| `LWP_WD_FORWARD` | `0` | New |
| `LWP_WD_BACKWARD` | `1` | New |
| `LWP_WD_NOTIMEOUT` | `0` | New |

## Not in libogc2

These are in libogc's `ogc/lwp_watchdog.h`, but not in libogc2.

- `timespec_to_ticks()`
