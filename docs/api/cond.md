<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/cond.h . Do not edit: change the headers, or written/. -->

# ogc/cond.h

`#include <ogc/cond.h>`

Thread subsystem V.

**Compared with libogc:** no differences.

## Functions

### LWP_CondInit

```c
s32 LWP_CondInit(cond_t *cond);
```

Initialize condition variable.

| Parameter | Meaning |
| --- | --- |
| `cond` | *Written to.* pointer to the [`cond_t`](#cond_t) handle |

**Returns** 0 on success, \<0 on error

### LWP_CondWait

```c
s32 LWP_CondWait(cond_t cond, mutex_t mutex);
```

Wait on condition variable.

| Parameter | Meaning |
| --- | --- |
| `cond` | handle to the [`cond_t`](#cond_t) structure |
| `mutex` | handle to the [`mutex_t`](mutex.md#mutex_t) structure |

**Returns** 0 on success, \<0 on error

### LWP_CondSignal

```c
s32 LWP_CondSignal(cond_t cond);
```

Signal a specific thread waiting on this condition variable to wake up.

| Parameter | Meaning |
| --- | --- |
| `cond` | handle to the [`cond_t`](#cond_t) structure |

**Returns** 0 on success, \<0 on error

### LWP_CondBroadcast

```c
s32 LWP_CondBroadcast(cond_t cond);
```

Broadcast all threads waiting on this condition variable to wake up.

| Parameter | Meaning |
| --- | --- |
| `cond` | handle to the [`cond_t`](#cond_t) structure |

**Returns** 0 on success, \<0 on error

### LWP_CondTimedWait

```c
s32 LWP_CondTimedWait(
    cond_t cond,
    mutex_t mutex,
    const struct timespec *reltime
);
```

Timed wait on a condition variable.

| Parameter | Meaning |
| --- | --- |
| `cond` | handle to the [`cond_t`](#cond_t) structure |
| `mutex` | handle to the [`mutex_t`](mutex.md#mutex_t) structure |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** 0 on success, \<0 on error

### LWP_CondDestroy

```c
s32 LWP_CondDestroy(cond_t cond);
```

Destroy condition variable, release all threads and handles blocked on that condition variable.

| Parameter | Meaning |
| --- | --- |
| `cond` | handle to the [`cond_t`](#cond_t) structure |

**Returns** 0 on success, \<0 on error

## Types

### cond_t

```c
typedef u32 cond_t;
```

typedef for the condition variable handle

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `LWP_COND_NULL` | `0xffffffff` |
