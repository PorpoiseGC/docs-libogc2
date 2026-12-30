<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_tqdata.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_tqdata.h

`#include <ogc/lwp_tqdata.h>`

**Compared with libogc:** this header is not in libogc.

## Structures

### lwp_thrqueue

**New in libogc2**

```c
typedef struct _lwpthrqueue {
    union {
        lwp_queue fifo;
        lwp_queue priority[LWP_THREADQ_NUM_PRIOHEADERS];
    } queues;
    u32 sync_state;
    u32 mode;
    u32 state;
    u32 timeout_status;
} lwp_thrqueue;
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_THREADQ_NUM_PRIOHEADERS` | `4` | New |
| `LWP_THREADQ_PRIOPERHEADER` | `64` | New |
| `LWP_THREADQ_REVERSESEARCHMASK` | `0x20` | New |
| `LWP_THREADQ_SYNCHRONIZED` | `0` | New |
| `LWP_THREADQ_NOTHINGHAPPEND` | `1` | New |
| `LWP_THREADQ_TIMEOUT` | `2` | New |
| `LWP_THREADQ_SATISFIED` | `3` | New |
| `LWP_THREADQ_MODEFIFO` | `0` | New |
| `LWP_THREADQ_MODEPRIORITY` | `1` | New |
