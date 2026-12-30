<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/arqueue.h . Do not edit: change the headers, or written/. -->

# ogc/arqueue.h

`#include <ogc/arqueue.h>`

**Compared with libogc:** 1 new.

## Functions

### ARQ_Init

```c
void ARQ_Init(void);
```

### ARQ_CheckInit

**New in libogc2**

```c
BOOL ARQ_CheckInit(void);
```

### ARQ_Reset

```c
void ARQ_Reset(void);
```

### ARQ_PostRequest

```c
void ARQ_PostRequest(
    ARQRequest *req,
    u32 owner,
    u32 dir,
    u32 prio,
    u32 aram_addr,
    u32 mram_addr,
    u32 len
);
```

Enqueue a ARAM DMA transfer request.

| Parameter | Meaning |
| --- | --- |
| `req` | structure to hold ARAM DMA request informations. |
| `owner` | unique owner id. |
| `dir` | direction of ARAM DMA transfer. |
| `prio` | priority of request. |
| `aram_addr` | startaddress of buffer to be pushed onto the queue. **NOTE:** Must be 32-bytealigned. |
| `mram_addr` | length of data to be pushed onto the queue. |
| `len` | startaddress of buffer to be pushed onto the queue. **NOTE:** Must be 32-bytealigned. |
| `cb` | length of data to be pushed onto the queue. |

### ARQ_PostRequestAsync

```c
void ARQ_PostRequestAsync(
    ARQRequest *req,
    u32 owner,
    u32 dir,
    u32 prio,
    u32 aram_addr,
    u32 mram_addr,
    u32 len,
    ARQCallback cb
);
```

Enqueue a ARAM DMA transfer request.

| Parameter | Meaning |
| --- | --- |
| `req` | structure to hold ARAM DMA request informations. |
| `owner` | unique owner id. |
| `dir` | direction of ARAM DMA transfer. |
| `prio` | priority of request. |
| `aram_addr` | startaddress of buffer to be pushed onto the queue. **NOTE:** Must be 32-bytealigned. |
| `mram_addr` | length of data to be pushed onto the queue. |
| `len` | startaddress of buffer to be pushed onto the queue. **NOTE:** Must be 32-bytealigned. |
| `cb` | length of data to be pushed onto the queue. |

### ARQ_RemoveRequest

```c
void ARQ_RemoveRequest(ARQRequest *req);
```

### ARQ_SetChunkSize

```c
void ARQ_SetChunkSize(u32 size);
```

### ARQ_GetChunkSize

```c
u32 ARQ_GetChunkSize(void);
```

### ARQ_FlushQueue

```c
void ARQ_FlushQueue(void);
```

### ARQ_RemoveOwnerRequest

```c
u32 ARQ_RemoveOwnerRequest(u32 owner);
```

## Structures

### ARQRequest

```c
struct _arq_request {
    lwp_node node;
    u32 owner,dir,prio,state;
    u32 aram_addr,mram_addr,len;
    ARQCallback callback;
};
typedef struct _arq_request ARQRequest;
```

## Types

### ARQ_TASK_READY and others

```c
enum {
    ARQ_TASK_READY = 0,
    ARQ_TASK_RUNNING,
    ARQ_TASK_FINISHED,
};
```

### ARQCallback

```c
typedef void(* ARQCallback) (ARQRequest *);
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `ARQ_MRAMTOARAM` | `AR_MRAMTOARAM` |
| `ARQ_ARAMTOMRAM` | `AR_ARAMTOMRAM` |
| `ARQ_DEF_CHUNK_SIZE` | `4096` |
| `ARQ_PRIO_LO` | `0` |
| `ARQ_PRIO_HI` | `1` |
