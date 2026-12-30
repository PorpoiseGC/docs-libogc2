<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp.h . Do not edit: change the headers, or written/. -->

# ogc/lwp.h

`#include <ogc/lwp.h>`

Thread subsystem I.

**Compared with libogc:** 11 new, 5 changed.

## Functions

### LWP_CreateThread

```c
s32 LWP_CreateThread(lwp_t *thethread, void *(*)(void *) entry, void *arg, void *stackbase, u32 stack_size, u8 prio);
```

Spawn a new thread with the given parameters.

| Parameter | Meaning |
| --- | --- |
| `thethread` | *Written to.* pointer to a [`lwp_t`](#lwp_t) handle |
| `entry` | pointer to the thread's entry function. |
| `arg` | pointer to an argument for the thread's entry function. |
| `stackbase` | pointer to the threads stackbase address. If NULL, the stack is allocated by the thread system. |
| `stack_size` | size of the provided stack. If 0, the default STACKSIZE of 8Kb is taken. |
| `prio` | priority on which the newly created thread runs. |

**Returns** 0 on success, non-zero on error

### LWP_SuspendThread

```c
s32 LWP_SuspendThread(lwp_t thethread);
```

Suspend the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread context which should be suspended. |

**Returns** 0 on success, non-zero on error

### LWP_ResumeThread

```c
s32 LWP_ResumeThread(lwp_t thethread);
```

Resume the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread context which should be resumed. |

**Returns** 0 on success, non-zero on error

### LWP_ContinueThread

**New in libogc2**

```c
s32 LWP_ContinueThread(lwp_t thethread);
```

Forcibly resume the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread context which should be forcibly resumed. |

**Returns** 0 on success, non-zero on error

### LWP_ThreadIsSuspended

```c
BOOL LWP_ThreadIsSuspended(lwp_t thethread);
```

Test whether the given thread is suspended or not.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread context which should be tested. |

**Returns** TRUE or FALSE

### LWP_GetSelf

```c
lwp_t LWP_GetSelf(void);
```

Return the handle to the current thread.

**Returns** thread context handle

### LWP_GetThreadStackSize

**New in libogc2**

```c
s32 LWP_GetThreadStackSize(lwp_t thethread);
```

Get the stack size of the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread context whose stack size should be returned. If NULL, the current thread will be taken. |

**Returns** thread stack size

### LWP_GetThreadPriority

**New in libogc2**

```c
s32 LWP_GetThreadPriority(lwp_t thethread);
```

Get the priority of the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread context whose priority should be returned. If NULL, the current thread will be taken. |

**Returns** current thread priority

### LWP_SetThreadPriority

**Changed from libogc**

```c
s32 LWP_SetThreadPriority(lwp_t thethread, u8 prio);
```

In libogc:

```c
void LWP_SetThreadPriority(lwp_t thethread, u32 prio);
```

Set the priority of the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread context whose priority should be changed. If NULL, the current thread will be taken. |
| `prio` | new thread priority to set |

**Returns** old thread priority

### LWP_YieldThread

```c
void LWP_YieldThread(void);
```

Yield the current thread to another one with higher priority or if not running at the same priority which state is runnable.

### LWP_Reschedule

**Changed from libogc**

```c
void LWP_Reschedule(u8 prio);
```

In libogc:

```c
void LWP_Reschedule(u32 prio);
```

Reschedule all threads running at the given priority.

| Parameter | Meaning |
| --- | --- |
| `prio` | priority level to reschedule |

### LWP_ExitThread

**New in libogc2**

```c
void LWP_ExitThread(void *value_ptr);
```

Exit the current thread.

| Parameter | Meaning |
| --- | --- |
| `value_ptr` | pointer to the return code of the terminating thread. |

### LWP_JoinThread

```c
s32 LWP_JoinThread(lwp_t thethread, void **value_ptr);
```

Join the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread's context which should be joined to wait on termination. |
| `value_ptr` | pointer-pointer to a variable to receive the return code of the terminated thread. |

**Returns** 0 on success, non-zero on error

### LWP_TimedJoinThread

**New in libogc2**

```c
s32 LWP_TimedJoinThread(
    lwp_t thethread,
    void **value_ptr,
    const struct timespec *reltime
);
```

Try to join the given thread until timeout.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread's context which should be tried to join on termination. |
| `value_ptr` | pointer-pointer to a variable to receive the return code of the terminated thread. |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** 0 on success, non-zero on error

### LWP_TryJoinThread

**New in libogc2**

```c
s32 LWP_TryJoinThread(lwp_t thethread, void **value_ptr);
```

Try to join the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread's context which should be tried to join on termination. |
| `value_ptr` | pointer-pointer to a variable to receive the return code of the terminated thread. |

**Returns** 0 on success, non-zero on error

### LWP_DetachThread

**New in libogc2**

```c
s32 LWP_DetachThread(lwp_t thethread);
```

Detach the given thread.

| Parameter | Meaning |
| --- | --- |
| `thethread` | handle to the thread's context which should be detached. If NULL, the current thread will be taken. |

**Returns** 0 on success, non-zero on error

### LWP_InitQueue

```c
s32 LWP_InitQueue(lwpq_t *thequeue);
```

Initialize the thread synchronization queue.

| Parameter | Meaning |
| --- | --- |
| `thequeue` | pointer to a [`lwpq_t`](#lwpq_t) handle. |

**Returns** 0 on success, non-zero on error

### LWP_CloseQueue

**Changed from libogc**

```c
s32 LWP_CloseQueue(lwpq_t thequeue);
```

In libogc:

```c
void LWP_CloseQueue(lwpq_t thequeue);
```

Close the thread synchronization queue and release the handle.

| Parameter | Meaning |
| --- | --- |
| `thequeue` | handle to the thread's synchronization queue |

**Returns** 0 on success, non-zero on error

### LWP_ThreadSleep

```c
s32 LWP_ThreadSleep(lwpq_t thequeue);
```

Pushes the current thread onto the given thread synchronization queue and sets the thread state to blocked.

| Parameter | Meaning |
| --- | --- |
| `thequeue` | handle to the thread's synchronization queue to push the thread on |

**Returns** 0 on success, non-zero on error

### LWP_ThreadTimedSleep

**New in libogc2**

```c
s32 LWP_ThreadTimedSleep(lwpq_t thequeue, const struct timespec *reltime);
```

Pushes the current thread onto the given thread synchronization queue and sets the thread state to blocked until timeout.

| Parameter | Meaning |
| --- | --- |
| `thequeue` | handle to the thread's synchronization queue to push the thread on |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** 0 on success, non-zero on error

### LWP_ThreadSignal

**Changed from libogc**

```c
s32 LWP_ThreadSignal(lwpq_t thequeue);
```

In libogc:

```c
void LWP_ThreadSignal(lwpq_t thequeue);
```

Signals one thread to be removed from the thread synchronization queue and sets it back to running state.

| Parameter | Meaning |
| --- | --- |
| `thequeue` | handle to the thread's synchronization queue to pop the blocked thread off |

**Returns** 0 on success, non-zero on error

### LWP_ThreadBroadcast

**Changed from libogc**

```c
s32 LWP_ThreadBroadcast(lwpq_t thequeue);
```

In libogc:

```c
void LWP_ThreadBroadcast(lwpq_t thequeue);
```

Removes all blocked threads from the thread synchronization queue and sets them back to running state.

| Parameter | Meaning |
| --- | --- |
| `thequeue` | handle to the thread's synchronization queue to pop the blocked threads off |

**Returns** 0 on success, non-zero on error

## Types

### lwp_t

```c
typedef u32 lwp_t;
```

typedef for the thread context handle

### lwpq_t

```c
typedef u32 lwpq_t;
```

typedef for the thread queue's context handle

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_CLOSED` | `-1` |  |
| `LWP_SUCCESSFUL` | `0` |  |
| `LWP_ALREADY_SUSPENDED` | `1` |  |
| `LWP_NOT_SUSPENDED` | `2` |  |
| `LWP_PRIO_IDLE` | `0` |  |
| `LWP_PRIO_LOWEST` | `1` | New |
| `LWP_PRIO_NORMAL` | `64` | New |
| `LWP_PRIO_HIGHEST` | `127` |  |
| `LWP_PRIO_TIME_CRITICAL` | `128` | New |
| `LWP_THREAD_NULL` | `0xffffffff` |  |
| `LWP_TQUEUE_NULL` | `0xffffffff` |  |
