<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/context.h . Do not edit: change the headers, or written/. -->

# ogc/context.h

`#include <ogc/context.h>`

**Compared with libogc:** this header is not in libogc.

## Structures

### frame_context

**New in libogc2**

```c
typedef struct _exception_frame {
    u32 nExcept;
    u32 srr0, srr1;
    u32 gpr[32];
    u32 gqr[8];
    u32 cr, lr, ctr, xer, msr, dabr;
    u16 state;
    u16 mode;
    f64 fpr[32];
    u64 fpscr;
    f64 psfpr[32];
} frame_context;
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `NUM_EXCEPTIONS` | `15` | New |
| `EX_SYS_RESET` | `0` | New |
| `EX_MACH_CHECK` | `1` | New |
| `EX_DSI` | `2` | New |
| `EX_ISI` | `3` | New |
| `EX_INT` | `4` | New |
| `EX_ALIGN` | `5` | New |
| `EX_PRG` | `6` | New |
| `EX_FP` | `7` | New |
| `EX_DEC` | `8` | New |
| `EX_SYS_CALL` | `9` | New |
| `EX_TRACE` | `10` | New |
| `EX_PERF` | `11` | New |
| `EX_IABR` | `12` | New |
| `EX_RESV` | `13` | New |
| `EX_THERM` | `14` | New |
