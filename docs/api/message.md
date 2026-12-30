<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/message.h . Do not edit: change the headers, or written/. -->

# ogc/message.h

`#include <ogc/message.h>`

Thread subsystem II.

**Compared with libogc:** 3 new, 1 changed, 2 [no longer there](#not-in-libogc2).

## Functions

### MQ_Init

```c
s32 MQ_Init(mqbox_t *mqbox, u32 count);
```

Initializes a message queue.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | *Written to.* pointer to the [`mqbox_t`](#mqbox_t) handle. |
| `count` | maximum number of messages the queue can hold |

**Returns** 0 on success, non-zero on error

### MQ_Close

**Changed from libogc**

```c
s32 MQ_Close(mqbox_t mqbox);
```

In libogc:

```c
void MQ_Close(mqbox_t mqbox);
```

Closes the message queue and releases all memory.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | handle to the [`mqbox_t`](#mqbox_t) structure. |

**Returns** 0 on success, non-zero on error

### MQ_Send

```c
BOOL MQ_Send(mqbox_t mqbox, mqmsg_t msg, u32 flags);
```

Sends a message to the given message queue.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | [`mqbox_t`](#mqbox_t) handle to the message queue |
| `msg` | message to send |
| `flags` | message flags (MQ_MSG_BLOCK, MQ_MSG_NOBLOCK) |

**Returns** bool result

### MQ_TimedSend

**New in libogc2**

```c
BOOL MQ_TimedSend(
    mqbox_t mqbox,
    mqmsg_t msg,
    const struct timespec *reltime
);
```

Sends a message to the given message queue, blocking until timeout.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | [`mqbox_t`](#mqbox_t) handle to the message queue |
| `msg` | message to send |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** bool result

### MQ_Jam

```c
BOOL MQ_Jam(mqbox_t mqbox, mqmsg_t msg, u32 flags);
```

Sends a message to the given message queue and jams it in front of the queue.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | [`mqbox_t`](#mqbox_t) handle to the message queue |
| `msg` | message to send |
| `flags` | message flags (MQ_MSG_BLOCK, MQ_MSG_NOBLOCK) |

**Returns** bool result

### MQ_TimedJam

**New in libogc2**

```c
BOOL MQ_TimedJam(mqbox_t mqbox, mqmsg_t msg, const struct timespec *reltime);
```

Sends a message to the given message queue and jams it in front of the queue, blocking until timeout.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | [`mqbox_t`](#mqbox_t) handle to the message queue |
| `msg` | message to send |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** bool result

### MQ_Receive

```c
BOOL MQ_Receive(mqbox_t mqbox, mqmsg_t *msg, u32 flags);
```

Receives a message from the given message queue.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | [`mqbox_t`](#mqbox_t) handle to the message queue |
| `msg` | pointer to a mqmsg_t-type message to receive. |
| `flags` | message flags (MQ_MSG_BLOCK, MQ_MSG_NOBLOCK) |

**Returns** bool result

### MQ_TimedReceive

**New in libogc2**

```c
BOOL MQ_TimedReceive(
    mqbox_t mqbox,
    mqmsg_t *msg,
    const struct timespec *reltime
);
```

Receives a message from the given message queue, blocking until timeout.

| Parameter | Meaning |
| --- | --- |
| `mqbox` | [`mqbox_t`](#mqbox_t) handle to the message queue |
| `msg` | pointer to a mqmsg_t-type message to receive. |
| `reltime` | pointer to a timespec structure holding the relative time for the timeout. |

**Returns** bool result

## Types

### mqbox_t

```c
typedef u32 mqbox_t;
```

typedef for the message queue handle

### mqmsg_t

```c
typedef void* mqmsg_t;
```

typedef for the message pointer

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `MQ_BOX_NULL` | `0xffffffff` |
| `MQ_MSG_BLOCK` | `0` |
| `MQ_MSG_NOBLOCK` | `1` |

## Not in libogc2

These are in libogc's `ogc/message.h`, but not in libogc2.

- `MQ_ERROR_SUCCESSFUL`
- `MQ_ERROR_TOOMANY`
