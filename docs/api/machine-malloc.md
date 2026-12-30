<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/machine/malloc.h . Do not edit: change the headers, or written/. -->

# machine/malloc.h

`#include <machine/malloc.h>`

**Wii only**

**Compared with libogc:** this header is not in libogc.

## Functions

### mem1_malloc

**New in libogc2** · **Wii only**

```c
void *mem1_malloc(size_t bytes);
```

### mem1_free

**New in libogc2** · **Wii only**

```c
void mem1_free(void *mem);
```

### mem1_calloc

**New in libogc2** · **Wii only**

```c
void *mem1_calloc(size_t n_elements, size_t elem_size);
```

### mem1_realloc

**New in libogc2** · **Wii only**

```c
void *mem1_realloc(void *oldmem, size_t bytes);
```

### mem1_reallocf

**New in libogc2** · **Wii only**

```c
void *mem1_reallocf(void *oldmem, size_t bytes);
```

### mem1_realloc_in_place

**New in libogc2** · **Wii only**

```c
void *mem1_realloc_in_place(void *oldmem, size_t bytes);
```

### mem1_reallocarray

**New in libogc2** · **Wii only**

```c
void *mem1_reallocarray(void *oldmem, size_t n_elements, size_t elem_size);
```

### mem1_reallocarr

**New in libogc2** · **Wii only**

```c
int mem1_reallocarr(void *pp, size_t n_elements, size_t elem_size);
```

### mem1_memalign

**New in libogc2** · **Wii only**

```c
void *mem1_memalign(size_t alignment, size_t bytes);
```

### mem1_posix_memalign

**New in libogc2** · **Wii only**

```c
int mem1_posix_memalign(void **pp, size_t alignment, size_t bytes);
```

### mem1_aligned_alloc

**New in libogc2** · **Wii only**

```c
void *mem1_aligned_alloc(size_t alignment, size_t bytes);
```

### mem1_valloc

**New in libogc2** · **Wii only**

```c
void *mem1_valloc(size_t bytes);
```

### mem1_pvalloc

**New in libogc2** · **Wii only**

```c
void *mem1_pvalloc(size_t bytes);
```

### mem1_independent_calloc

**New in libogc2** · **Wii only**

```c
void **mem1_independent_calloc(
    size_t n_elements,
    size_t elem_size,
    void *chunks[]
);
```

### mem1_independent_comalloc

**New in libogc2** · **Wii only**

```c
void **mem1_independent_comalloc(
    size_t n_elements,
    size_t sizes[],
    void *chunks[]
);
```

### mem1_bulk_free

**New in libogc2** · **Wii only**

```c
size_t mem1_bulk_free(void *array[], size_t n_elements);
```

### mem1_malloc_inspect_all

**New in libogc2** · **Wii only**

```c
void mem1_malloc_inspect_all(void(*)(void *, void *, size_t, void *) handler, void *arg);
```

### mem1_malloc_trim

**New in libogc2** · **Wii only**

```c
int mem1_malloc_trim(size_t pad);
```

### mem1_malloc_footprint

**New in libogc2** · **Wii only**

```c
size_t mem1_malloc_footprint(void);
```

### mem1_malloc_max_footprint

**New in libogc2** · **Wii only**

```c
size_t mem1_malloc_max_footprint(void);
```

### mem1_malloc_footprint_limit

**New in libogc2** · **Wii only**

```c
size_t mem1_malloc_footprint_limit(void);
```

### mem1_malloc_set_footprint_limit

**New in libogc2** · **Wii only**

```c
size_t mem1_malloc_set_footprint_limit(size_t bytes);
```

### mem1_mallinfo

**New in libogc2** · **Wii only**

```c
struct mallinfo mem1_mallinfo(void);
```

### mem1_malloc_stats

**New in libogc2** · **Wii only**

```c
void mem1_malloc_stats(void);
```

### mem1_mallopt

**New in libogc2** · **Wii only**

```c
int mem1_mallopt(int param_number, int value);
```

### mem1_malloc_usable_size

**New in libogc2** · **Wii only**

```c
size_t mem1_malloc_usable_size(const void *mem);
```

### mem2_malloc

**New in libogc2** · **Wii only**

```c
void *mem2_malloc(size_t bytes);
```

### mem2_free

**New in libogc2** · **Wii only**

```c
void mem2_free(void *mem);
```

### mem2_calloc

**New in libogc2** · **Wii only**

```c
void *mem2_calloc(size_t n_elements, size_t elem_size);
```

### mem2_realloc

**New in libogc2** · **Wii only**

```c
void *mem2_realloc(void *oldmem, size_t bytes);
```

### mem2_reallocf

**New in libogc2** · **Wii only**

```c
void *mem2_reallocf(void *oldmem, size_t bytes);
```

### mem2_realloc_in_place

**New in libogc2** · **Wii only**

```c
void *mem2_realloc_in_place(void *oldmem, size_t bytes);
```

### mem2_reallocarray

**New in libogc2** · **Wii only**

```c
void *mem2_reallocarray(void *oldmem, size_t n_elements, size_t elem_size);
```

### mem2_reallocarr

**New in libogc2** · **Wii only**

```c
int mem2_reallocarr(void *pp, size_t n_elements, size_t elem_size);
```

### mem2_memalign

**New in libogc2** · **Wii only**

```c
void *mem2_memalign(size_t alignment, size_t bytes);
```

### mem2_posix_memalign

**New in libogc2** · **Wii only**

```c
int mem2_posix_memalign(void **pp, size_t alignment, size_t bytes);
```

### mem2_aligned_alloc

**New in libogc2** · **Wii only**

```c
void *mem2_aligned_alloc(size_t alignment, size_t bytes);
```

### mem2_valloc

**New in libogc2** · **Wii only**

```c
void *mem2_valloc(size_t bytes);
```

### mem2_pvalloc

**New in libogc2** · **Wii only**

```c
void *mem2_pvalloc(size_t bytes);
```

### mem2_independent_calloc

**New in libogc2** · **Wii only**

```c
void **mem2_independent_calloc(
    size_t n_elements,
    size_t elem_size,
    void *chunks[]
);
```

### mem2_independent_comalloc

**New in libogc2** · **Wii only**

```c
void **mem2_independent_comalloc(
    size_t n_elements,
    size_t sizes[],
    void *chunks[]
);
```

### mem2_bulk_free

**New in libogc2** · **Wii only**

```c
size_t mem2_bulk_free(void *array[], size_t n_elements);
```

### mem2_malloc_inspect_all

**New in libogc2** · **Wii only**

```c
void mem2_malloc_inspect_all(void(*)(void *, void *, size_t, void *) handler, void *arg);
```

### mem2_malloc_trim

**New in libogc2** · **Wii only**

```c
int mem2_malloc_trim(size_t pad);
```

### mem2_malloc_footprint

**New in libogc2** · **Wii only**

```c
size_t mem2_malloc_footprint(void);
```

### mem2_malloc_max_footprint

**New in libogc2** · **Wii only**

```c
size_t mem2_malloc_max_footprint(void);
```

### mem2_malloc_footprint_limit

**New in libogc2** · **Wii only**

```c
size_t mem2_malloc_footprint_limit(void);
```

### mem2_malloc_set_footprint_limit

**New in libogc2** · **Wii only**

```c
size_t mem2_malloc_set_footprint_limit(size_t bytes);
```

### mem2_mallinfo

**New in libogc2** · **Wii only**

```c
struct mallinfo mem2_mallinfo(void);
```

### mem2_malloc_stats

**New in libogc2** · **Wii only**

```c
void mem2_malloc_stats(void);
```

### mem2_mallopt

**New in libogc2** · **Wii only**

```c
int mem2_mallopt(int param_number, int value);
```

### mem2_malloc_usable_size

**New in libogc2** · **Wii only**

```c
size_t mem2_malloc_usable_size(const void *mem);
```
