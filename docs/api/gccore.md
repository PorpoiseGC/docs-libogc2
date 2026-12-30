<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/gccore.h . Do not edit: change the headers, or written/. -->

# gccore.h

`#include <gccore.h>`

Core header which includes all subsequent subsystem headers.

**Compared with libogc:** no differences.

## Functions

### depackrnc1_ulen

```c
s32 depackrnc1_ulen(void *packed);
```

### depackrnc1

```c
s32 depackrnc1(void *packed, void *unpacked);
```

### depackrnc2

```c
void depackrnc2(void *packed, void *unpacked);
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `RNC_FILE_IS_NOT_RNC` | `-1` |
| `RNC_HUF_DECODE_ERROR` | `-2` |
| `RNC_FILE_SIZE_MISMATCH` | `-3` |
| `RNC_PACKED_CRC_ERROR` | `-4` |
| `RNC_UNPACKED_CRC_ERROR` | `-5` |
