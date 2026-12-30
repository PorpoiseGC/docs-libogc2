<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# sys/mkdev.h

`#include <sys/mkdev.h>`

**Compared with libogc:** 1 new, 1 changed, 1 [no longer there](#not-in-libogc2).

## Macros

### major

```c
#define major(dev)
```

### minor

```c
#define minor(dev)
```

### makedev

**New in libogc2**

```c
#define makedev(ma, mi)
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `MINORBITS` | `0` | Was `20` |
| `MINORMASK` | `((1U << MINORBITS) - 1)` |  |

## Not in libogc2

These are in libogc's `sys/mkdev.h`, but not in libogc2.

- `mkdev()`
