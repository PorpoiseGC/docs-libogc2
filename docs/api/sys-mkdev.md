<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/sys/mkdev.h . Do not edit: change the headers, or written/. -->

# sys/mkdev.h

`#include <sys/mkdev.h>`

**Compared with libogc:** 1 new, 2 changed, 1 [no longer there](#not-in-libogc2).

## Macros

### major

```c
#define major(dev) ((unsigned int) ((dev) >> MINORBITS))
```

### minor

```c
#define minor(dev) ((unsigned int) ((dev) & MINORMASK))
```

### makedev

**New in libogc2**

```c
#define makedev(ma, mi) (((ma) << MINORBITS) | (mi))
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `MINORBITS` | `0` | Was `20` |
| `MINORMASK` | `((1U << MINORBITS) - 1)` | Was `((1U << MINORBITS) - 1)` |

## Not in libogc2

These are in libogc's `sys/mkdev.h`, but not in libogc2.

- `mkdev()`
