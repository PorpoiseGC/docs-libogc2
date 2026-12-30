<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/gx_struct.h . Do not edit: change the headers, or written/. -->

# ogc/gx_struct.h

`#include <ogc/gx_struct.h>`

support header

**Compared with libogc:** 1 changed.

## Structures

### GXRModeObj

**Changed from libogc**

```c
typedef struct _gx_rmodeobj {
    u32 viTVMode;
    u16 fbWidth;
    u16 efbHeight;
    u16 xfbHeight;
    u16 viXOrigin;
    u16 viYOrigin;
    u16 viWidth;
    u16 viHeight;
    u32 xfbMode;
    u8 field_rendering;
    u8 aa;
    u8 sample_pattern[12][2];
    u8 vfilter[7];
    u8 copy_interlaced;
} GXRModeObj;
```

In libogc:

```c
typedef struct _gx_rmodeobj {
    u32 viTVMode;
    u16 fbWidth;
    u16 efbHeight;
    u16 xfbHeight;
    u16 viXOrigin;
    u16 viYOrigin;
    u16 viWidth;
    u16 viHeight;
    u32 xfbMode;
    u8 field_rendering;
    u8 aa;
    u8 sample_pattern[12][2];
    u8 vfilter[7];
} GXRModeObj;
```

structure to hold the selected video and render settings

| Field | Meaning |
| --- | --- |
| `viTVMode` | mode and type of TV |
| `fbWidth` | width of external framebuffer |
| `efbHeight` | height of embedded framebuffer |
| `xfbHeight` | height of external framebuffer |
| `viXOrigin` | x starting point of first pixel to draw on VI |
| `viYOrigin` | y starting point of first pixel to draw on VI |
| `viWidth` | width of configured VI |
| `viHeight` | height of configured VI |
