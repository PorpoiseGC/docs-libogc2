<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_threads.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_threads.h

`#include <ogc/lwp_threads.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __thread_dispatch

**New in libogc2**

```c
void __thread_dispatch(void);
```

### __lwp_thread_yield

**New in libogc2**

```c
void __lwp_thread_yield(void);
```

### __lwp_thread_closeall

**New in libogc2**

```c
void __lwp_thread_closeall(void);
```

### __lwp_thread_setstate

**New in libogc2**

```c
void __lwp_thread_setstate(lwp_cntrl *, u32);
```

### __lwp_thread_clearstate

**New in libogc2**

```c
void __lwp_thread_clearstate(lwp_cntrl *, u32);
```

### __lwp_thread_changepriority

**New in libogc2**

```c
void __lwp_thread_changepriority(lwp_cntrl *, u32, u32);
```

### __lwp_thread_setpriority

**New in libogc2**

```c
void __lwp_thread_setpriority(lwp_cntrl *, u32);
```

### __lwp_thread_settransient

**New in libogc2**

```c
void __lwp_thread_settransient(lwp_cntrl *);
```

### __lwp_thread_suspend

**New in libogc2**

```c
void __lwp_thread_suspend(lwp_cntrl *);
```

### __lwp_thread_resume

**New in libogc2**

```c
void __lwp_thread_resume(lwp_cntrl *, u32);
```

### __lwp_thread_loadenv

**New in libogc2**

```c
void __lwp_thread_loadenv(lwp_cntrl *);
```

### __lwp_thread_ready

**New in libogc2**

```c
void __lwp_thread_ready(lwp_cntrl *);
```

### __lwp_thread_init

**New in libogc2**

```c
u32 __lwp_thread_init(
    lwp_cntrl *,
    void *,
    u32,
    u32,
    bool,
    lwp_cpu_budget_algorithms,
    u32
);
```

### __lwp_thread_start

**New in libogc2**

```c
u32 __lwp_thread_start(lwp_cntrl *, void **)(void *, void *);
```

### __lwp_thread_exit

**New in libogc2**

```c
void __lwp_thread_exit(lwp_cntrl *, void *);
```

### __lwp_thread_close

**New in libogc2**

```c
void __lwp_thread_close(lwp_cntrl *);
```

### __lwp_thread_startmultitasking

**New in libogc2**

```c
void __lwp_thread_startmultitasking(void);
```

### __lwp_thread_stopmultitasking

**New in libogc2**

```c
void __lwp_thread_stopmultitasking(void(*)() exitfunc);
```

### __lwp_thread_getobject

**New in libogc2**

```c
lwp_obj *__lwp_thread_getobject(lwp_cntrl *);
```

### __lwp_evaluatemode

**New in libogc2**

```c
u32 __lwp_evaluatemode(void);
```

### __lwp_isr_in_progress

**New in libogc2**

```c
u32 __lwp_isr_in_progress(void);
```

### __lwp_thread_resettimeslice

**New in libogc2**

```c
void __lwp_thread_resettimeslice(void);
```

### __lwp_rotate_readyqueue

**New in libogc2**

```c
void __lwp_rotate_readyqueue(u32);
```

### __lwp_thread_delayended

**New in libogc2**

```c
void __lwp_thread_delayended(void *);
```

### __lwp_thread_tickle_timeslice

**New in libogc2**

```c
void __lwp_thread_tickle_timeslice(void *);
```

## Structures

### lwp_waitinfo

**New in libogc2**

```c
typedef struct _lwpwaitinfo {
    u32 id;
    u32 cnt;
    void *ret_arg;
    void *ret_arg_1;
    u32 option;
    u32 ret_code;
    lwp_queue block2n;
    lwp_thrqueue *queue;
} lwp_waitinfo;
```

### lwp_cntrl

**New in libogc2**

```c
typedef struct _lwpcntrl {
    lwp_obj object;
    u8 cur_prio,real_prio;
    u32 suspendcnt,res_cnt;
    u32 isr_level;
    u32 cur_state;
    u32 cpu_time_budget;
    lwp_cpu_budget_algorithms budget_algo;
    bool is_preemptible;
    lwp_waitinfo wait;
    prio_cntrl priomap;
    wd_cntrl timer;
    void* (*entry)(void *);
    void *arg;
    void *stack;
    u32 stack_size;
    u8 stack_allocated;
    lwp_queue *ready;
    lwp_detach_state detach_state;
    lwp_thrqueue join_list;
    frame_context context;
    struct _reent libc_reent;
} lwp_cntrl, *lwp_cntrl_t;
```

## Types

### lwp_cpu_budget_algorithms

**New in libogc2**

```c
enum lwp_cpu_budget_algorithms {
    LWP_CPU_BUDGET_ALGO_NONE = 0,
    LWP_CPU_BUDGET_ALGO_TIMESLICE,
};
```

### lwp_detach_state

**New in libogc2**

```c
enum lwp_detach_state {
    LWP_DETACH_STATE_DETACHED = 0,
    LWP_DETACH_STATE_JOINABLE,
};
```

### lwp_cntrl_t

**New in libogc2**

```c
typedef struct _lwpcntrl * lwp_cntrl_t;
```

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `_thr_main` | `lwp_cntrl *` | New |
| `_thr_idle` | `lwp_cntrl *` | New |
| `_thr_executing` | `lwp_cntrl *` | New |
| `_thr_heir` | `lwp_cntrl *` | New |
| `_thr_allocated_fp` | `lwp_cntrl *` | New |
| `_context_switch_want` | `vu32` | New |
| `_thread_dispatch_disable_level` | `vu32` | New |
| `_lwp_wd_timeslice` | `wd_cntrl` | New |
| `_lwp_ticks_per_timeslice` | `u32` | New |
| `_lwp_thr_ready` | `lwp_queue[]` | New |

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_TIMESLICE_TIMER_ID` | `0x00070040` | New |
