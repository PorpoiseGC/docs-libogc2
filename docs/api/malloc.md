<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/malloc.h . Do not edit: change the headers, or written/. -->

# malloc.h

`#include <malloc.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### dlmalloc

**New in libogc2**

```c
void *dlmalloc(size_t);
```

### dlfree

**New in libogc2**

```c
void dlfree(void *);
```

### dlcalloc

**New in libogc2**

```c
void *dlcalloc(size_t, size_t);
```

### cfree

**New in libogc2**

```c
void cfree(void *);
```

### dlrealloc

**New in libogc2**

```c
void *dlrealloc(void *, size_t);
```

### reallocf

**New in libogc2**

```c
void *reallocf(void *, size_t);
```

### dlrealloc_in_place

**New in libogc2**

```c
void *dlrealloc_in_place(void *, size_t);
```

### reallocarray

**New in libogc2**

```c
void *reallocarray(void *, size_t, size_t);
```

### reallocarr

**New in libogc2**

```c
int reallocarr(void *, size_t, size_t);
```

### dlmemalign

**New in libogc2**

```c
void *dlmemalign(size_t, size_t);
```

### dlposix_memalign

**New in libogc2**

```c
int dlposix_memalign(void **, size_t, size_t);
```

### aligned_alloc

**New in libogc2**

```c
void *aligned_alloc(size_t, size_t);
```

### dlvalloc

**New in libogc2**

```c
void *dlvalloc(size_t);
```

### dlmallopt

**New in libogc2**

```c
int dlmallopt(int, int);
```

### dlmalloc_set_footprint_limit

**New in libogc2**

```c
size_t dlmalloc_set_footprint_limit(size_t bytes);
```

### dlmalloc_inspect_all

**New in libogc2**

```c
void dlmalloc_inspect_all(void(*)(void *, void *, size_t, void *) handler, void *arg);
```

### dlindependent_calloc

**New in libogc2**

```c
void **dlindependent_calloc(size_t, size_t, void **);
```

### dlindependent_comalloc

**New in libogc2**

```c
void **dlindependent_comalloc(size_t, size_t *, void **);
```

### dlbulk_free

**New in libogc2**

```c
size_t dlbulk_free(void **, size_t);
```

### dlpvalloc

**New in libogc2**

```c
void *dlpvalloc(size_t);
```

### dlmalloc_trim

**New in libogc2**

```c
int dlmalloc_trim(size_t);
```

### dlmalloc_usable_size

**New in libogc2**

```c
size_t dlmalloc_usable_size(void *);
```

### create_mspace

**New in libogc2**

```c
mspace create_mspace(size_t capacity, int locked);
```

### destroy_mspace

**New in libogc2**

```c
size_t destroy_mspace(mspace msp);
```

### create_mspace_with_base

**New in libogc2**

```c
mspace create_mspace_with_base(void *base, size_t capacity, int locked);
```

### mspace_track_large_chunks

**New in libogc2**

```c
int mspace_track_large_chunks(mspace msp, int enable);
```

### mspace_mallinfo

**New in libogc2**

```c
struct mallinfo mspace_mallinfo(mspace msp);
```

### mspace_mallopt

**New in libogc2**

```c
int mspace_mallopt(int, int);
```

### mspace_malloc

**New in libogc2**

```c
void *mspace_malloc(mspace msp, size_t bytes);
```

### mspace_free

**New in libogc2**

```c
void mspace_free(mspace msp, void *mem);
```

### mspace_calloc

**New in libogc2**

```c
void *mspace_calloc(mspace msp, size_t n_elements, size_t elem_size);
```

### mspace_realloc

**New in libogc2**

```c
void *mspace_realloc(mspace msp, void *mem, size_t newsize);
```

### mspace_reallocf

**New in libogc2**

```c
void *mspace_reallocf(mspace msp, void *mem, size_t newsize);
```

### mspace_realloc_in_place

**New in libogc2**

```c
void *mspace_realloc_in_place(mspace msp, void *mem, size_t newsize);
```

### mspace_reallocarray

**New in libogc2**

```c
void *mspace_reallocarray(
    mspace msp,
    void *mem,
    size_t n_elements,
    size_t elem_size
);
```

### mspace_reallocarr

**New in libogc2**

```c
int mspace_reallocarr(
    mspace msp,
    void *,
    size_t n_elements,
    size_t elem_size
);
```

### mspace_memalign

**New in libogc2**

```c
void *mspace_memalign(mspace msp, size_t alignment, size_t bytes);
```

### mspace_posix_memalign

**New in libogc2**

```c
int mspace_posix_memalign(
    mspace msp,
    void **,
    size_t alignment,
    size_t bytes
);
```

### mspace_aligned_alloc

**New in libogc2**

```c
void *mspace_aligned_alloc(mspace msp, size_t alignment, size_t bytes);
```

### mspace_valloc

**New in libogc2**

```c
void *mspace_valloc(mspace msp, size_t bytes);
```

### mspace_pvalloc

**New in libogc2**

```c
void *mspace_pvalloc(mspace msp, size_t bytes);
```

### mspace_independent_calloc

**New in libogc2**

```c
void **mspace_independent_calloc(
    mspace msp,
    size_t n_elements,
    size_t elem_size,
    void *chunks[]
);
```

### mspace_independent_comalloc

**New in libogc2**

```c
void **mspace_independent_comalloc(
    mspace msp,
    size_t n_elements,
    size_t sizes[],
    void *chunks[]
);
```

### mspace_bulk_free

**New in libogc2**

```c
size_t mspace_bulk_free(mspace msp, void **, size_t n_elements);
```

### mspace_usable_size

**New in libogc2**

```c
size_t mspace_usable_size(const void *mem);
```

### mspace_malloc_stats

**New in libogc2**

```c
void mspace_malloc_stats(mspace msp);
```

### mspace_trim

**New in libogc2**

```c
int mspace_trim(mspace msp, size_t pad);
```

### mspace_footprint

**New in libogc2**

```c
size_t mspace_footprint(mspace msp);
```

### mspace_max_footprint

**New in libogc2**

```c
size_t mspace_max_footprint(mspace msp);
```

### mspace_footprint_limit

**New in libogc2**

```c
size_t mspace_footprint_limit(mspace msp);
```

### mspace_set_footprint_limit

**New in libogc2**

```c
size_t mspace_set_footprint_limit(mspace msp, size_t bytes);
```

### mspace_inspect_all

**New in libogc2**

```c
void mspace_inspect_all(mspace msp, void(*)(void *, void *, size_t, void *) handler, void *arg);
```

## Structures

### mallinfo

**New in libogc2**

```c
struct mallinfo {
  size_t arena;
  size_t ordblks;
  size_t smblks;
  size_t hblks;
  size_t hblkhd;
  size_t usmblks;
  size_t fsmblks;
  size_t uordblks;
  size_t fordblks;
  size_t keepcost;
};
```

## Types

### mspace

**New in libogc2**

```c
typedef void* mspace;
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `dlcalloc` | `calloc` | New |
| `dlfree` | `free` | New |
| `dlmalloc` | `malloc` | New |
| `dlmemalign` | `memalign` | New |
| `dlposix_memalign` | `posix_memalign` | New |
| `dlrealloc` | `realloc` | New |
| `dlrealloc_in_place` | `realloc_in_place` | New |
| `dlvalloc` | `valloc` | New |
| `dlpvalloc` | `pvalloc` | New |
| `dlmallinfo` | `mallinfo` | New |
| `dlmallopt` | `mallopt` | New |
| `dlmalloc_trim` | `malloc_trim` | New |
| `dlmalloc_stats` | `malloc_stats` | New |
| `dlmalloc_usable_size` | `malloc_usable_size` | New |
| `dlmalloc_footprint` | `malloc_footprint` | New |
| `dlmalloc_max_footprint` | `malloc_max_footprint` | New |
| `dlmalloc_footprint_limit` | `malloc_footprint_limit` | New |
| `dlmalloc_set_footprint_limit` | `malloc_set_footprint_limit` | New |
| `dlmalloc_inspect_all` | `malloc_inspect_all` | New |
| `dlindependent_calloc` | `independent_calloc` | New |
| `dlindependent_comalloc` | `independent_comalloc` | New |
| `dlbulk_free` | `bulk_free` | New |
| `M_TRIM_THRESHOLD` | `(-1)` | New |
| `M_GRANULARITY` | `(-2)` | New |
| `M_MMAP_THRESHOLD` | `(-3)` | New |
