<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/semaphore.h . Do not edit: change the headers, or written/. -->

# ogc/semaphore.h

`#include <ogc/semaphore.h>`

Thread subsystem IV.

**Compared with libogc:** 2 new.

## Functions

### LWP_SemInit

```c
s32 LWP_SemInit(sem_t *sem, u32 start, u32 max);
```

Initializes a semaphore.

| Parameter | Meaning |
| --- | --- |
| `sem` | *Written to.* pointer to a [`sem_t`](#sem_t) handle. |
| `start` | start count of the semaphore |
| `max` | maximum count of the semaphore |

**Returns** 0 on success, non-zero on error

### LWP_SemDestroy

```c
s32 LWP_SemDestroy(sem_t sem);
```

Close and destroy a semaphore, release all threads and handles locked on this semaphore.

| Parameter | Meaning |
| --- | --- |
| `sem` | handle to the [`sem_t`](#sem_t) structure. |

**Returns** 0 on success, non-zero on error

### LWP_SemWait

```c
s32 LWP_SemWait(sem_t sem);
```

Count down semaphore counter and enter lock if counter \<=0.

| Parameter | Meaning |
| --- | --- |
| `sem` | handle to the [`sem_t`](#sem_t) structure. |

**Returns** 0 on success, non-zero on error

### LWP_SemTimedWait

**New in libogc2**

```c
s32 LWP_SemTimedWait(sem_t sem, const struct timespec *reltime);
```

Count down semaphore counter and try to enter lock if counter \<=0 until timeout.

| Parameter | Meaning |
| --- | --- |
| `sem` | handle to the [`sem_t`](#sem_t) structure. |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** 0 on success, non-zero on error

### LWP_SemTryWait

**New in libogc2**

```c
s32 LWP_SemTryWait(sem_t sem);
```

Count down semaphore counter and try to enter lock if counter \<=0.

| Parameter | Meaning |
| --- | --- |
| `sem` | handle to the [`sem_t`](#sem_t) structure. |

**Returns** 0 on success, non-zero on error

### LWP_SemPost

```c
s32 LWP_SemPost(sem_t sem);
```

Count up semaphore counter and release lock if counter \>0.

| Parameter | Meaning |
| --- | --- |
| `sem` | handle to the [`sem_t`](#sem_t) structure. |

**Returns** 0 on success, non-zero on error

### LWP_SemGetValue

```c
s32 LWP_SemGetValue(sem_t sem, u32 *value);
```

Get the semaphore counter.

| Parameter | Meaning |
| --- | --- |
| `sem` | handle to the [`sem_t`](#sem_t) structure. |
| `value` | *Written to.* pointer to receive the current count of the semaphore |

**Returns** 0 on success, non-zero on error

## Types

### sem_t

```c
typedef u32 sem_t;
```

typedef for the semaphore handle

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `LWP_SEM_NULL` | `0xffffffff` |
