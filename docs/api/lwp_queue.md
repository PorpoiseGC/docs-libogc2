<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_queue.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_queue.h

`#include <ogc/lwp_queue.h>`

**Compared with libogc:** no differences.

## Functions

### __lwp_queue_initialize

```c
void __lwp_queue_initialize(lwp_queue *, void *, u32, u32);
```

### __lwp_queue_get

```c
lwp_node *__lwp_queue_get(lwp_queue *);
```

### __lwp_queue_append

```c
void __lwp_queue_append(lwp_queue *, lwp_node *);
```

### __lwp_queue_extract

```c
void __lwp_queue_extract(lwp_node *);
```

### __lwp_queue_insert

```c
void __lwp_queue_insert(lwp_node *, lwp_node *);
```

## Structures

### lwp_node

```c
typedef struct _lwpnode {
    struct _lwpnode *next;
    struct _lwpnode *prev;
} lwp_node;
```

### lwp_queue

```c
typedef struct _lwpqueue {
    lwp_node *first;
    lwp_node *perm_null;
    lwp_node *last;
} lwp_queue;
```
