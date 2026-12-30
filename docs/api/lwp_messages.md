<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_messages.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_messages.h

`#include <ogc/lwp_messages.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __lwpmq_initialize

**New in libogc2**

```c
u32 __lwpmq_initialize(
    mq_cntrl *mqueue,
    mq_attr *attrs,
    u32 max_pendingmsgs,
    u32 max_msgsize
);
```

### __lwpmq_close

**New in libogc2**

```c
void __lwpmq_close(mq_cntrl *mqueue, u32 status);
```

### __lwpmq_seize

**New in libogc2**

```c
u32 __lwpmq_seize(
    mq_cntrl *mqueue,
    u32 id,
    void *buffer,
    u32 *size,
    u32 wait_status,
    s64 timeout
);
```

### __lwpmq_submit

**New in libogc2**

```c
u32 __lwpmq_submit(
    mq_cntrl *mqueue,
    u32 id,
    void *buffer,
    u32 size,
    u32 type,
    u32 wait_status,
    s64 timeout
);
```

### __lwpmq_broadcast

**New in libogc2**

```c
u32 __lwpmq_broadcast(
    mq_cntrl *mqueue,
    void *buffer,
    u32 size,
    u32 id,
    u32 *count
);
```

### __lwpmq_msg_insert

**New in libogc2**

```c
void __lwpmq_msg_insert(mq_cntrl *mqueue, mq_buffercntrl *msg, u32 type);
```

### __lwpmq_flush

**New in libogc2**

```c
u32 __lwpmq_flush(mq_cntrl *mqueue);
```

### __lwpmq_flush_support

**New in libogc2**

```c
u32 __lwpmq_flush_support(mq_cntrl *mqueue);
```

### __lwpmq_flush_waitthreads

**New in libogc2**

```c
void __lwpmq_flush_waitthreads(mq_cntrl *mqueue);
```

## Structures

### mq_buffer

**New in libogc2**

```c
typedef struct _mqbuffer {
    u32 size;
    u32 buffer[1];
} mq_buffer;
```

### mq_buffercntrl

**New in libogc2**

```c
typedef struct _mqbuffercntrl {
    lwp_node node;
    u32 prio;
    mq_buffer contents;
} mq_buffercntrl;
```

### mq_attr

**New in libogc2**

```c
typedef struct _mqattr {
    u32 mode;
} mq_attr;
```

### mq_cntrl

**New in libogc2**

```c
typedef struct _mqcntrl {
    lwp_thrqueue wait_queue;
    mq_attr attr;
    u32 max_pendingmsgs;
    u32 num_pendingmsgs;
    u32 max_msgsize;
    lwp_queue pending_msgs;
    mq_buffer *msq_buffers;
    mq_notifyhandler notify_handler;
    void *notify_arg;
    lwp_queue inactive_msgs;
} mq_cntrl;
```

## Types

### mq_notifyhandler

**New in libogc2**

```c
typedef void(* mq_notifyhandler) (void *);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `LWP_MQ_FIFO` | `0` | New |
| `LWP_MQ_PRIORITY` | `1` | New |
| `LWP_MQ_STATUS_SUCCESSFUL` | `0` | New |
| `LWP_MQ_STATUS_INVALID_SIZE` | `1` | New |
| `LWP_MQ_STATUS_TOO_MANY` | `2` | New |
| `LWP_MQ_STATUS_UNSATISFIED` | `3` | New |
| `LWP_MQ_STATUS_UNSATISFIED_NOWAIT` | `4` | New |
| `LWP_MQ_STATUS_DELETED` | `5` | New |
| `LWP_MQ_STATUS_TIMEOUT` | `6` | New |
| `LWP_MQ_STATUS_UNSATISFIED_WAIT` | `7` | New |
| `LWP_MQ_SEND_REQUEST` | `INT_MAX` | New |
| `LWP_MQ_SEND_URGENT` | `INT_MIN` | New |
