<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_heap.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_heap.h

`#include <ogc/lwp_heap.h>`

**Compared with libogc:** no differences.

## Functions

### __lwp_heap_init

```c
u32 __lwp_heap_init(
    heap_cntrl *theheap,
    void *start_addr,
    u32 size,
    u32 pg_size
);
```

### __lwp_heap_allocate

```c
void *__lwp_heap_allocate(heap_cntrl *theheap, u32 size);
```

### __lwp_heap_free

```c
BOOL __lwp_heap_free(heap_cntrl *theheap, void *ptr);
```

### __lwp_heap_getinfo

```c
u32 __lwp_heap_getinfo(heap_cntrl *theheap, heap_iblock *theinfo);
```

## Structures

### heap_block

```c
struct _heap_block_st {
    u32 back_flag;
    u32 front_flag;
    heap_block *next;
    heap_block *prev;
};
typedef struct _heap_block_st heap_block;
```

### heap_iblock

```c
typedef struct _heap_iblock_st {
    u32 free_blocks;
    u32 free_size;
    u32 used_blocks;
    u32 used_size;
} heap_iblock;
```

### heap_cntrl

```c
typedef struct _heap_cntrl_st {
    heap_block *start;
    heap_block *final;
    heap_block *first;
    heap_block *perm_null;
    heap_block *last;
    u32 pg_size;
    u32 reserved;
} heap_cntrl;
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `HEAP_BLOCK_USED` | `1` |
| `HEAP_BLOCK_FREE` | `0` |
| `HEAP_DUMMY_FLAG` | `(0+HEAP_BLOCK_USED)` |
| `HEAP_OVERHEAD` | `(sizeof(u32)*2)` |
| `HEAP_BLOCK_USED_OVERHEAD` | `(sizeof(void*)*2)` |
| `HEAP_MIN_SIZE` | `(HEAP_OVERHEAD+sizeof(heap_block))` |
