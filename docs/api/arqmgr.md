<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/arqmgr.h . Do not edit: change the headers, or written/. -->

# ogc/arqmgr.h

`#include <ogc/arqmgr.h>`

ARAM queue management subsystem.

**Compared with libogc:** no differences.

## Functions

### ARQM_Init

```c
void ARQM_Init(u32 arambase, s32 len);
```

Initialize the ARAM queue management system.

| Parameter | Meaning |
| --- | --- |
| `arambase` | ARAM startaddress to take for the queue stack |
| `len` | maximum amount of memory to be reserved from the ARAM for the queue management |

### ARQM_PushData

```c
u32 ARQM_PushData(void *buffer, s32 len);
```

Push the data onto the ARAM queue.

| Parameter | Meaning |
| --- | --- |
| `buffer` | starting address of a buffer to be pushed onto the queue. **NOTE:** Must be 32 byte aligned. |
| `len` | length of data to be pushed onto the queue. |

**Returns** The ARAM starting address for the pushed data.

### ARQM_Pop

```c
void ARQM_Pop(void);
```

### ARQM_GetZeroBuffer

```c
u32 ARQM_GetZeroBuffer(void);
```

Returns ARAM address of 'zero buffer'.

**Returns** See description

### ARQM_GetStackPointer

```c
u32 ARQM_GetStackPointer(void);
```

Return the ARAM address of the next free stack pointer.

**Returns** See description

### ARQM_GetFreeSize

```c
u32 ARQM_GetFreeSize(void);
```

Return Returns remaining number of bytes on stack.

**Returns** See description

## Types

### ARQMCallback

```c
typedef void(* ARQMCallback) (s32 result);
```

function pointer typedef for the user's callback when an ARAM operation has completed
