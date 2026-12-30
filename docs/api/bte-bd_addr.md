<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# bte/bd_addr.h

`#include <bte/bd_addr.h>`

**Compared with libogc:** 1 changed, 2 [no longer there](#not-in-libogc2).

## Macros

### BD_ADDR

```c
#define BD_ADDR(bdaddr, a, b, c, d, e, f)
```

### bd_addr_cmp

```c
#define bd_addr_cmp(addr1, addr2)
```

### bd_addr_set

```c
#define bd_addr_set(addr1, addr2)
```

## Structures

### bd_addr

**Changed from libogc**

```c
struct bd_addr {
    u8 addr[6];
};
```

In libogc:

```c
struct bd_addr {
    u8 addr[BD_ADDR_LEN];
};
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `BD_ADDR_LEN` | `6` |
| `BD_ADDR_ANY` | `(&(struct bd_addr){{0,0,0,0,0,0}})` |
| `BD_ADDR_LOCAL` | `(&(struct bd_addr){{0,0,0,0xff,0xff,0xff}})` |

## Not in libogc2

These are in libogc's `bte/bd_addr.h`, but not in libogc2.

- `BD_ADDR_FROM_BYTES()`
- `BYTES_FROM_BD_ADDR()`
