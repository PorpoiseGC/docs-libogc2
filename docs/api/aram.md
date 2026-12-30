<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/aram.h . Do not edit: change the headers, or written/. -->

# ogc/aram.h

`#include <ogc/aram.h>`

ARAM subsystem.

**Compared with libogc:** 5 new.

## Functions

### AR_RegisterCallback

```c
ARCallback AR_RegisterCallback(ARCallback callback);
```

Register the given function as a DMA callback.

Any existing callback is replaced unconditionally

| Parameter | Meaning |
| --- | --- |
| `callback` | to be invoked upon completion of DMA transaction |

**Returns** pointer to the previously registered callback and NULL respectively

### AR_GetDMAStatus

```c
u32 AR_GetDMAStatus(void);
```

Get current status of DMA.

**Returns** zero if DMA is idle, non-zero if a DMA is in progress

### AR_Init

```c
u32 AR_Init(u32 *stack_idx_array, u32 num_entries);
```

Initializes ARAM subsystem.

Following tasks are performed:

- Disables ARAM DMA
- Sets DMA callback to NULL
- Initializes ARAM controller
- Determines size of ARAM memory
- Initializes the ARAM stack based memory allocation system
  The parameter [`u32`](gctypes.md#u32) \*stack_idx_array points to an array of [`u32`](gctypes.md#u32) integers. The parameter [`u32`](gctypes.md#u32) num_entries specifies the number of entries in this array. The user application is responsible for determining how many ARAM blocks the device driver can allocate.
  As an example, consider:
  ```c
  #define MAX_NUM_BLOCKS 10
  u32 aram_blocks[MAX_NUM_BLOCKS];
  ...
  void func(void)
  {
     AR_Init(aram_blocks, MAX_NUM_BLOCKS);
  }
  ```
  Here, we are telling AR that the application will allocate, at most, 10 blocks (of arbitrary size), and that AR should store addresses for those blocks in the array aram_blocks. Note that the array is simply storage supplied by the application so that AR can track the number and size of memory blocks allocated by [`AR_Alloc()`](#ar_alloc). [`AR_Free()`](#ar_free)also uses this array to release blocks. If you do not wish to use [`AR_Alloc()`](#ar_alloc) and [`AR_Free()`](#ar_free) and would rather manage ARAM usage within your application, then call [`AR_Init()`](#ar_init) like so:
  AR_Init(NULL, 0);
  The [`AR_Init()`](#ar_init) function also calculates the total size of the ARAM aggregate. Note that this procedure is **destructive** - i.e., any data stored in ARAM will be corrupted. [`AR_Init()`](#ar_init)may be invoked multiple times. This function checks the state of an initialization flag; if asserted, this function will simply exit on subsequent calls. To perform another initialization of the ARAM driver, call [`AR_Reset()`](#ar_reset) before invoking [`AR_Init()`](#ar_init) again.

| Parameter | Meaning |
| --- | --- |
| `stack_idx_array` | pointer to an array of [`u32`](gctypes.md#u32) integer |
| `num_entries` | number of entries in the specified array |

**Returns** base address of the "user" ARAM area. As of this writing, the operating system reserves the bottom 16 KB of ARAM. Therefore, [`AR_Init()`](#ar_init) returns 0x04000 to indicate the starting location of the ARAM user area.

### AR_StartDMA

```c
void AR_StartDMA(u32 dir, u32 memaddr, u32 aramaddr, u32 len);
```

Initiates a DMA between main memory and ARAM.

This function:

- Does **not** perform boundery-checking on addresses and lengths.
- Will assert failure if a DMA is allready in progress.
- Is provided for debugging purpose. Application programmers must use the ARQ API in order to access ARAM.

| Parameter | Meaning |
| --- | --- |
| `dir` | specifies the [direction](#aram-dma-transfer-direction) of transfer. |
| `memaddr` | specifies main memory address for the transfer |
| `aramaddr` | specifies the ARAM address for the transfer. **NOTE:** Addresses are 27bits wide and refer to bytes |
| `len` | specifies the length of the block to transfer. **NOTE:** Must be in bytes and a multiple of 32 |

### AR_Alloc

```c
u32 AR_Alloc(u32 len);
```

Allocate a block of memory from ARAM having *len* bytes.

The *len* parameter **must** be a multiple of 32

| Parameter | Meaning |
| --- | --- |
| `len` | length of the specified block of memory in ARAM |

**Returns** address of the block if successful, otherwise NULL

### AR_Free

```c
u32 AR_Free(u32 *len);
```

Free a block from ARAM.

| Parameter | Meaning |
| --- | --- |
| `len` | *Written to.* pointer to receive the length of the free'd ARAM block. This is optional and can be NULL. |

**Returns** ARAM current baseaddress after free'ing the block

### AR_Clear

```c
void AR_Clear(u32 flag);
```

Clear ARAM memory.

| Parameter | Meaning |
| --- | --- |
| `flag` | specifies the region of ARAM to clear |

### AR_CheckInit

```c
BOOL AR_CheckInit(void);
```

Get the ARAM subsystem initialization flag.

**Returns** TRUE if the ARAM subsystem has been initialized(via AR_Init()) FALSE if the ARAM subsystem has not been initialized, or has been reset(via AR_Reset())

### AR_Reset

```c
void AR_Reset(void);
```

Clears the ARAM subsystem initialization flag.

Calling [`AR_Init()`](#ar_init) after this function will cause a "real" initialization of ARAM

### AR_GetSize

```c
u32 AR_GetSize(void);
```

Get the total size - in bytes - of ARAM as calculated during [`AR_Init()`](#ar_init)

**Returns** size of the specified ARAM block

### AR_GetBaseAddress

```c
u32 AR_GetBaseAddress(void);
```

Get the baseaddress of ARAM memory.

**Returns** ARAM memory baseaddress

### AR_GetInternalSize

```c
u32 AR_GetInternalSize(void);
```

Get the size of the internal ARAM memory.

**Returns** ARAM internal memory size

### AR_GetExpansionSize

**New in libogc2**

```c
u32 AR_GetExpansionSize(void);
```

Get the size of the expansion ARAM memory.

**Returns** ARAM expansion memory size

### AR_FormatDisk

**New in libogc2**

```c
void AR_FormatDisk(BOOL enable);
```

## Macros

### AR_StartDMARead

```c
#define AR_StartDMARead(maddr, araddr, tlen) AR_StartDMA(AR_ARAMTOMRAM,maddr,araddr,tlen);
```

Wraps the DMA read operation done by [`AR_StartDMA()`](#ar_startdma)

### AR_StartDMAWrite

```c
#define AR_StartDMAWrite(maddr, araddr, tlen) AR_StartDMA(AR_MRAMTOARAM,maddr,araddr,tlen);
```

Wraps the DMA write operation done by [`AR_StartDMA()`](#ar_startdma)

## Types

### ARCallback

```c
typedef void(* ARCallback) (void);
```

function pointer typedef for the user's ARAM interrupt callback

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `__io_aram` | `DISC_INTERFACE` | New |

## Constants

### ARAM DMA transfer direction

| Name | Value | Meaning |
| --- | --- | --- |
| `AR_MRAMTOARAM` | `0` | direction: MRAM -\> ARAM (write) |
| `AR_ARAMTOMRAM` | `1` | direction: ARAM -\> MRAM (read) |

### ARAM memory access modes

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `AR_ARAMINTALL` | `0` | use all the internal ARAM memory |  |
| `AR_ARAMINTUSER` | `1` | use only the internal user space of the ARAM memory |  |
| `AR_ARAMEXPANSION` | `2` | use all the expansion ARAM memory | New |

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `DEVICE_TYPE_GAMECUBE_ARAM` | `(('G'<<24)\|('C'<<16)\|('A'<<8)\|'R')` | New |
