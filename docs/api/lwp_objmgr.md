<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_objmgr.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_objmgr.h

`#include <ogc/lwp_objmgr.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __lwp_objmgr_initinfo

**New in libogc2**

```c
void __lwp_objmgr_initinfo(lwp_objinfo *info, u32 max_nodes, u32 node_size);
```

### __lwp_objmgr_free

**New in libogc2**

```c
void __lwp_objmgr_free(lwp_objinfo *info, lwp_obj *object);
```

### __lwp_objmgr_allocate

**New in libogc2**

```c
lwp_obj *__lwp_objmgr_allocate(lwp_objinfo *info);
```

### __lwp_objmgr_get

**New in libogc2**

```c
lwp_obj *__lwp_objmgr_get(lwp_objinfo *info, u32 id);
```

### __lwp_objmgr_getisrdisable

**New in libogc2**

```c
lwp_obj *__lwp_objmgr_getisrdisable(lwp_objinfo *info, u32 id, u32 *p_level);
```

### __lwp_objmgr_getnoprotection

**New in libogc2**

```c
lwp_obj *__lwp_objmgr_getnoprotection(lwp_objinfo *info, u32 id);
```

## Macros

### LWP_OBJMASKTYPE

**New in libogc2**

```c
#define LWP_OBJMASKTYPE(type) ((type)<<16)
```

### LWP_OBJMASKID

**New in libogc2**

```c
#define LWP_OBJMASKID(id) ((id)&0xffff)
```

### LWP_OBJTYPE

**New in libogc2**

```c
#define LWP_OBJTYPE(id) ((id)>>16)
```

## Structures

### lwp_obj

**New in libogc2**

```c
typedef struct _lwp_obj {
    lwp_node node;
    s32 id;
    lwp_objinfo *information;
} lwp_obj;
```

### lwp_objinfo

**New in libogc2**

```c
struct _lwp_objinfo {
    u32 min_id;
    u32 max_id;
    u32 max_nodes;
    u32 node_size;
    lwp_obj **local_table;
    void *obj_blocks;
    lwp_queue inactives;
    u32 inactives_cnt;
};
typedef struct _lwp_objinfo lwp_objinfo;
```
