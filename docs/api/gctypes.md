<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/gctypes.h . Do not edit: change the headers, or written/. -->

# gctypes.h

`#include <gctypes.h>`

Data type definitions.

**Compared with libogc:** 2 new.

## Structures

### __argv

```c
struct __argv {
    int argvMagic;
    char *commandLine;
    int length;
    int argc;
    char **argv;
    char **endARGV;
};
```

argv structure

structure used to set up argc/argv/envp

| Field | Meaning |
| --- | --- |
| `argvMagic` | argv magic number, set to 0x5f617267 ('\_arg') if valid |
| `commandLine` | base address of command line, set of null terminated strings |
| `length` | total length of command line |

## Types

### u8

```c
typedef uint8_t u8;
```

8bit unsigned integer

### u16

```c
typedef uint16_t u16;
```

16bit unsigned integer

### u32

```c
typedef uint32_t u32;
```

32bit unsigned integer

### u64

```c
typedef uint64_t u64;
```

64bit unsigned integer

### s8

```c
typedef int8_t s8;
```

8bit signed integer

### s16

```c
typedef int16_t s16;
```

16bit signed integer

### s32

```c
typedef int32_t s32;
```

32bit signed integer

### s64

```c
typedef int64_t s64;
```

64bit signed integer

### vu8

```c
typedef volatile u8 vu8;
```

8bit unsigned volatile integer

### vu16

```c
typedef volatile u16 vu16;
```

16bit unsigned volatile integer

### vu32

```c
typedef volatile u32 vu32;
```

32bit unsigned volatile integer

### vu64

```c
typedef volatile u64 vu64;
```

64bit unsigned volatile integer

### vs8

```c
typedef volatile s8 vs8;
```

8bit signed volatile integer

### vs16

```c
typedef volatile s16 vs16;
```

16bit signed volatile integer

### vs32

```c
typedef volatile s32 vs32;
```

32bit signed volatile integer

### vs64

```c
typedef volatile s64 vs64;
```

64bit signed volatile integer

### sfp16

```c
typedef s16 sfp16;
```

signed 8:8 fixed point

### sfp32

```c
typedef s32 sfp32;
```

signed 20:8 fixed point

### ufp16

```c
typedef u16 ufp16;
```

unsigned 8:8 fixed point

### ufp32

```c
typedef u32 ufp32;
```

unsigned 24:8 fixed point

### f32

```c
typedef float f32;
```

### f64

```c
typedef double f64;
```

### vf32

```c
typedef volatile float vf32;
```

### vf64

```c
typedef volatile double vf64;
```

### BOOL

```c
typedef unsigned int BOOL;
```

## Variables

| Name | Type | Meaning | Compared |
| --- | --- | --- | --- |
| `__system_argv` | `struct __argv *` | Default location for the system argv/envp structures. |  |
| `__system_envp` | `struct __argv *` |  | New |

## Constants

### Other constants

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `FIXED` | `s32` | Alias type for [`sfp32`](#sfp32). |  |
| `LITTLE_ENDIAN` | `3412` |  |  |
| `BIG_ENDIAN` | `1234` |  |  |
| `BYTE_ORDER` | `BIG_ENDIAN` |  |  |
| `ARGV_MAGIC` | `0x5f617267` |  |  |
| `ENVP_MAGIC` | `0x5f656e76` |  | New |
