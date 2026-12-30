<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_threadq.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_threadq.h

`#include <ogc/lwp_threadq.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __lwp_threadqueue_firstfifo

**New in libogc2**

```c
lwp_cntrl *__lwp_threadqueue_firstfifo(lwp_thrqueue *queue);
```

### __lwp_threadqueue_firstpriority

**New in libogc2**

```c
lwp_cntrl *__lwp_threadqueue_firstpriority(lwp_thrqueue *queue);
```

### __lwp_threadqueue_enqueuefifo

**New in libogc2**

```c
void __lwp_threadqueue_enqueuefifo(
    lwp_thrqueue *queue,
    lwp_cntrl *thethread,
    s64 timeout
);
```

### __lwp_threadqueue_dequeuefifo

**New in libogc2**

```c
lwp_cntrl *__lwp_threadqueue_dequeuefifo(lwp_thrqueue *queue);
```

### __lwp_threadqueue_enqueuepriority

**New in libogc2**

```c
void __lwp_threadqueue_enqueuepriority(
    lwp_thrqueue *queue,
    lwp_cntrl *thethread,
    s64 timeout
);
```

### __lwp_threadqueue_dequeuepriority

**New in libogc2**

```c
lwp_cntrl *__lwp_threadqueue_dequeuepriority(lwp_thrqueue *queue);
```

### __lwp_threadqueue_init

**New in libogc2**

```c
void __lwp_threadqueue_init(
    lwp_thrqueue *queue,
    u32 mode,
    u32 state,
    u32 timeout_status
);
```

### __lwp_threadqueue_first

**New in libogc2**

```c
lwp_cntrl *__lwp_threadqueue_first(lwp_thrqueue *queue);
```

### __lwp_threadqueue_enqueue

**New in libogc2**

```c
void __lwp_threadqueue_enqueue(lwp_thrqueue *queue, s64 timeout);
```

### __lwp_threadqueue_dequeue

**New in libogc2**

```c
lwp_cntrl *__lwp_threadqueue_dequeue(lwp_thrqueue *queue);
```

### __lwp_threadqueue_flush

**New in libogc2**

```c
void __lwp_threadqueue_flush(lwp_thrqueue *queue, u32 status);
```

### __lwp_threadqueue_extract

**New in libogc2**

```c
void __lwp_threadqueue_extract(lwp_thrqueue *queue, lwp_cntrl *thethread);
```

### __lwp_threadqueue_extractfifo

**New in libogc2**

```c
void __lwp_threadqueue_extractfifo(
    lwp_thrqueue *queue,
    lwp_cntrl *thethread
);
```

### __lwp_threadqueue_extractpriority

**New in libogc2**

```c
void __lwp_threadqueue_extractpriority(
    lwp_thrqueue *queue,
    lwp_cntrl *thethread
);
```

### __lwp_threadqueue_extractproxy

**New in libogc2**

```c
u32 __lwp_threadqueue_extractproxy(lwp_cntrl *thethread);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_THREADQ_NOTIMEOUT` | `LWP_WD_NOTIMEOUT` | New |
