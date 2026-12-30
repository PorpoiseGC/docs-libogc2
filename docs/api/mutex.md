<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/mutex.h . Do not edit: change the headers, or written/. -->

# ogc/mutex.h

`#include <ogc/mutex.h>`

Thread subsystem III.

**Compared with libogc:** 1 new.

## Functions

### LWP_MutexInit

```c
s32 LWP_MutexInit(mutex_t *mutex, bool use_recursive);
```

Initializes a mutex lock.

| Parameter | Meaning |
| --- | --- |
| `mutex` | *Written to.* pointer to a [`mutex_t`](#mutex_t) handle. |
| `use_recursive` | whether to allow the thread, within the same context, to enter multiple times the lock or not. |

**Returns** 0 on success, non-zero on error

### LWP_MutexDestroy

```c
s32 LWP_MutexDestroy(mutex_t mutex);
```

Close mutex lock, release all threads and handles locked on this mutex.

| Parameter | Meaning |
| --- | --- |
| `mutex` | handle to the [`mutex_t`](#mutex_t) structure. |

**Returns** 0 on success, non-zero on error

### LWP_MutexLock

```c
s32 LWP_MutexLock(mutex_t mutex);
```

Enter the mutex lock.

| Parameter | Meaning |
| --- | --- |
| `mutex` | handle to the [`mutex_t`](#mutex_t) structure. |

**Returns** 0 on success, non-zero on error

### LWP_MutexTimedLock

**New in libogc2**

```c
s32 LWP_MutexTimedLock(mutex_t mutex, const struct timespec *reltime);
```

Try to enter the mutex lock until timeout.

| Parameter | Meaning |
| --- | --- |
| `mutex` | handle to the [`mutex_t`](#mutex_t) structure. |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** 0 on success, non-zero on error

### LWP_MutexTryLock

```c
s32 LWP_MutexTryLock(mutex_t mutex);
```

Try to enter the mutex lock.

| Parameter | Meaning |
| --- | --- |
| `mutex` | handle to the [`mutex_t`](#mutex_t) structure. |

**Returns** 0 on success, non-zero on error

### LWP_MutexUnlock

```c
s32 LWP_MutexUnlock(mutex_t mutex);
```

Release the mutex lock and let other threads process further on this mutex.

| Parameter | Meaning |
| --- | --- |
| `mutex` | handle to the [`mutex_t`](#mutex_t) structure. |

**Returns** 0 on success, non-zero on error

## Types

### mutex_t

```c
typedef u32 mutex_t;
```

typedef for the mutex handle

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `LWP_MUTEX_NULL` | `0xffffffff` |
