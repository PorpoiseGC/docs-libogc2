<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/cache.h

`#include <ogc/cache.h>`

Cache subsystem.

**Compared with libogc:** 11 new, 5 changed.

## Functions

### DCFlashInvalidate

```c
void DCFlashInvalidate(void);
```

Invalidate L1 d-cache.

An invalidate operation is issued that marks the state of each data cache block as invalid without writing back modified cache blocks to memory. Cache access is blocked during this time.Bus accesses to the cache are signaled as a miss during invalidate-all operations.

### DCEnable

```c
void DCEnable(void);
```

Enable L1 d-cache.

### DCDisable

```c
void DCDisable(void);
```

Disable L1 d-cache.

### DCFreeze

```c
void DCFreeze(void);
```

Current contents of the L1 d-cache are locked down and will not be cast out.

Hits are still serviced, but misses go straight to L2 or 60x bus. Most cache operations, such as [`DCFlushRange()`](#dcflushrange), will still execute regardless of whether the cache is frozen. **NOTE:** In PowerPC architecture jargon, this feature is referred to as "locking" the data cache. We use the word "freeze" to distinguish it from the locked cache and DMA features.

### DCUnfreeze

```c
void DCUnfreeze(void);
```

Undoes actions of [`DCFreeze()`](#dcfreeze).

Old cache blocks will now be cast out on subsequent L1 misses. **NOTE:** In PowerPC architecture jargon, this feature is referred to as "locking" the data cache. We use the word "freeze" to distinguish it from the locked cache and DMA features.

### DCTouchLoad

**New in libogc2**

```c
void DCTouchLoad(void *startaddress);
```

### DCBlockZero

**New in libogc2**

```c
void DCBlockZero(void *startaddress);
```

### DCBlockStore

**New in libogc2**

```c
void DCBlockStore(void *startaddress);
```

### DCBlockFlush

**New in libogc2**

```c
void DCBlockFlush(void *startaddress);
```

### DCBlockInvalidate

**New in libogc2**

```c
void DCBlockInvalidate(void *startaddress);
```

### DCInvalidateRange

```c
void DCInvalidateRange(void *startaddress, u32 len);
```

Invalidates a given range of the d-cache.

If any part of the range hits in the d-cache, the corresponding block will be invalidated.

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to invalidate. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of the range to invalidate. **NOTE:** Should be a multiple of 32 |

### DCFlushRange

**Changed from libogc**

```c
void DCFlushRange(void *startaddress, u32 len);
```

In libogc:

```c
MK_INLINE void DCFlushRange(void *startaddress, u32 len);
```

Flushes a given range.

If any part of the range hits in the d-cache the corresponding block will be flushed to main memory and invalidated. **NOTE:** This function invokes a "sync" after flushing the range. This means the function will stall until the CPU knows that the data has been writen to main memory

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to flush. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of range to be flushed. **NOTE:** Should be a multiple of 32 |

### DCStoreRange

**Changed from libogc**

```c
void DCStoreRange(void *startaddress, u32 len);
```

In libogc:

```c
MK_INLINE void DCStoreRange(void *startaddress, u32 len);
```

Ensures a range of memory is updated with any modified data in the cache.

**NOTE:** This function invokes a "sync" after storing the range. This means the function will stall until the CPU knows that the data has been writen to main memory

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to store. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of the range to store. **NOTE:** Should be a multiple of 32 |

### DCFlushRangeNoSync

```c
void DCFlushRangeNoSync(void *startaddress, u32 len);
```

Flushes a given range.

If any part of the range hits in the d-cache the corresponding block will be flushed to main memory and invalidated. **NOTE:** This routine does not perform a "sync" to ensure that the range has been flushed to memory. That is, the cache blocks are sent to the bus interface unit for storage to main memory, but by the time this function returns, you are not guaranteed that the blocks have been written to memory.

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to flush. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of range to be flushed. **NOTE:** Should be a multiple of 32 |

### DCStoreRangeNoSync

```c
void DCStoreRangeNoSync(void *startaddress, u32 len);
```

Ensures a range of memory is updated with any modified data in the cache.

**NOTE:** This routine does not perform a "sync" to ensure that the range has been flushed to memory. That is, the cache blocks are sent to the bus interface unit for storage to main memory, but by the time this function returns, you are not guaranteed that the blocks have been written to memory

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to store. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of the range to store. **NOTE:** Should be a multiple of 32 |

### DCZeroRange

```c
void DCZeroRange(void *startaddress, u32 len);
```

Loads a range of memory into cache and zeroes all the cache lines.

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to load/zero. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of the range to load/zero. **NOTE:** Should be a multiple of 32 |

### DCTouchRange

```c
void DCTouchRange(void *startaddress, u32 len);
```

Loads a range of memory into cache.

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to load. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of the range to load. **NOTE:** Should be a multiple of 32 |

### ICSync

**Changed from libogc**

```c
void ICSync(void);
```

In libogc:

```c
MK_INLINE void ICSync(void);
```

Performs an instruction cache synchronization.

This ensures that all instructions preceding this instruction have completed before this instruction completes.

### ICFlashInvalidate

```c
void ICFlashInvalidate(void);
```

Invalidate the L1 i-cache.

An invalidate operation is issued that marks the state of each instruction cache block as invalid without writing back modified cache blocks to memory. Cache access is blocked during this time. Bus accesses to the cache are signaled as a miss during invalidate-all operations.

### ICEnable

```c
void ICEnable(void);
```

Enable L1 i-cache.

### ICDisable

```c
void ICDisable(void);
```

Disable L1 i-cache.

### ICFreeze

```c
void ICFreeze(void);
```

Current contents of the L1 i-cache are locked down and will not be cast out.

Hits are still serviced, but misses go straight to L2 or 60x bus. **NOTE:** In PowerPC architecture jargon, this feature is referred to as "locking" the data cache. We use the word "freeze" to distinguish it from the locked cache and DMA features.

### ICUnfreeze

```c
void ICUnfreeze(void);
```

Undoes actions of [`ICFreeze()`](#icfreeze).

Old cache blocks will now be cast out on subsequent L1 misses. **NOTE:** In PowerPC architecture jargon, this feature is referred to as "locking" the data cache. We use the word "freeze" to distinguish it from the locked cache and DMA features.

### ICBlockInvalidate

**Changed from libogc**

```c
void ICBlockInvalidate(void *startaddress);
```

In libogc:

```c
MK_INLINE void ICBlockInvalidate(void *startaddress);
```

Invalidates a block in the i-cache.

If the block hits in the i-cache, the corresponding block will be invalidated.

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory block to invalidate. **NOTE:** Has to be aligned on a 32byte boundery |

### ICInvalidateRange

```c
void ICInvalidateRange(void *startaddress, u32 len);
```

Invalidate a range in the L1 i-cache.

If any part of the range hits in the i-cache, the corresponding block will be invalidated.

| Parameter | Meaning |
| --- | --- |
| `startaddress` | pointer to the startaddress of the memory range to invalidate. **NOTE:** Has to be aligned on a 32byte boundery |
| `len` | length of the range to invalidate. **NOTE:** Should be a multiple of 32 |

### L2Enhance

**Wii only**

```c
void L2Enhance(void);
```

Turn on extra L2 cache features.

Sets the following bits in the HID4 register which affect the L2 cache:

- L2FM=01 (64-byte fetch mode)
- BCO=1 (dual 64-byte castout buffers)
- L2MUM=1 (configured as 2-deep miss-under-miss cache) Since these features can't be enabled safely, any HID4 writes in the HBC stub will be removed.

### L2Enable

**New in libogc2**

```c
void L2Enable(void);
```

### L2Disable

**New in libogc2**

```c
void L2Disable(void);
```

### L2GlobalInvalidate

**New in libogc2**

```c
void L2GlobalInvalidate(void);
```

### L2SetDataOnly

**New in libogc2**

```c
void L2SetDataOnly(BOOL);
```

### L2SetWriteThrough

**New in libogc2**

```c
void L2SetWriteThrough(BOOL);
```

### LCEnable

```c
void LCEnable(void);
```

### LCDisable

```c
void LCDisable(void);
```

### LCIsEnable

**New in libogc2**

```c
BOOL LCIsEnable(void);
```

### LCLoadBlocks

```c
void LCLoadBlocks(void *, void *, u32);
```

### LCStoreBlocks

```c
void LCStoreBlocks(void *, void *, u32);
```

### LCLoadData

```c
u32 LCLoadData(void *, void *, u32);
```

### LCStoreData

```c
u32 LCStoreData(void *, void *, u32);
```

### LCQueueLength

```c
u32 LCQueueLength(void);
```

### LCQueueWait

**Changed from libogc**

```c
void LCQueueWait(u32);
```

In libogc:

```c
u32 LCQueueWait(u32);
```

### LCFlushQueue

```c
void LCFlushQueue(void);
```

### LCAlloc

```c
void LCAlloc(void *, u32);
```

### LCAllocNoInvalidate

```c
void LCAllocNoInvalidate(void *, u32);
```

### LCAllocOneTag

```c
void LCAllocOneTag(BOOL, void *);
```

### LCAllocTags

```c
void LCAllocTags(BOOL, void *, u32);
```

## Macros

### LCGetBase

```c
#define LCGetBase()
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `LC_BASEPREFIX` | `0xe000` |
| `LC_BASE` | `(LC_BASEPREFIX<<16)` |
