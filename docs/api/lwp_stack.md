<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/lwp_stack.h . Do not edit: change the headers, or written/. -->

# ogc/lwp_stack.h

`#include <ogc/lwp_stack.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### __lwp_stack_allocate

**New in libogc2**

```c
u32 __lwp_stack_allocate(lwp_cntrl *, u32);
```

### __lwp_stack_free

**New in libogc2**

```c
void __lwp_stack_free(lwp_cntrl *);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `CPU_STACK_ALIGNMENT` | `8` | New |
| `CPU_MINIMUM_STACK_SIZE` | `1024*8` | New |
| `CPU_MINIMUM_STACK_FRAME_SIZE` | `8` | New |
| `CPU_MODES_INTERRUPT_MASK` | `0x00000001 /* interrupt level in mode */` | New |
