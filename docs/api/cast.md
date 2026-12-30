<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/cast.h . Do not edit: change the headers, or written/. -->

# ogc/cast.h

`#include <ogc/cast.h>`

**Compared with libogc:** 14 changed, 9 [no longer there](#not-in-libogc2).

## Functions

### CAST_SetGQR2

**Changed from libogc**

```c
void CAST_SetGQR2(u8 type, u8 scale);
```

In libogc:

```c
void CAST_SetGQR2(u32 type, s32 scale);
```

### CAST_SetGQR3

**Changed from libogc**

```c
void CAST_SetGQR3(u8 type, u8 scale);
```

In libogc:

```c
void CAST_SetGQR3(u32 type, s32 scale);
```

### CAST_SetGQR4

**Changed from libogc**

```c
void CAST_SetGQR4(u8 type, u8 scale);
```

In libogc:

```c
void CAST_SetGQR4(u32 type, s32 scale);
```

### CAST_SetGQR5

**Changed from libogc**

```c
void CAST_SetGQR5(u8 type, u8 scale);
```

In libogc:

```c
void CAST_SetGQR5(u32 type, s32 scale);
```

### CAST_SetGQR6

**Changed from libogc**

```c
void CAST_SetGQR6(u8 type, u8 scale);
```

In libogc:

```c
void CAST_SetGQR6(u32 type, s32 scale);
```

### CAST_SetGQR7

**Changed from libogc**

```c
void CAST_SetGQR7(u8 type, u8 scale);
```

In libogc:

```c
void CAST_SetGQR7(u32 type, s32 scale);
```

### CAST_Init

```c
void CAST_Init(void);
```

### castu8f32

**Changed from libogc**

```c
void castu8f32(const u8 *in, f32 *out);
```

In libogc:

```c
void castu8f32(u8 *in, volatile f32 *out);
```

### castu16f32

**Changed from libogc**

```c
void castu16f32(const u16 *in, f32 *out);
```

In libogc:

```c
void castu16f32(u16 *in, volatile f32 *out);
```

### casts8f32

**Changed from libogc**

```c
void casts8f32(const s8 *in, f32 *out);
```

In libogc:

```c
void casts8f32(s8 *in, volatile f32 *out);
```

### casts16f32

**Changed from libogc**

```c
void casts16f32(const s16 *in, f32 *out);
```

In libogc:

```c
void casts16f32(s16 *in, volatile f32 *out);
```

### castf32u8

**Changed from libogc**

```c
void castf32u8(const f32 *in, u8 *out);
```

In libogc:

```c
void castf32u8(f32 *in, vu8 *out);
```

### castf32u16

**Changed from libogc**

```c
void castf32u16(const f32 *in, u16 *out);
```

In libogc:

```c
void castf32u16(f32 *in, vu16 *out);
```

### castf32s8

**Changed from libogc**

```c
void castf32s8(const f32 *in, s8 *out);
```

In libogc:

```c
void castf32s8(f32 *in, vs8 *out);
```

### castf32s16

**Changed from libogc**

```c
void castf32s16(const f32 *in, s16 *out);
```

In libogc:

```c
void castf32s16(f32 *in, vs16 *out);
```

## Macros

### __set_gqr

```c
#define __set_gqr(_reg, _val) __asm__ __volatile__("mtgqr %0,%1" : : "i"(_reg), "r"(_val))
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `GQR_TYPE_F32` | `0` |
| `GQR_TYPE_U8` | `4` |
| `GQR_TYPE_U16` | `5` |
| `GQR_TYPE_S8` | `6` |
| `GQR_TYPE_S16` | `7` |
| `GQR_CAST_U8` | `2` |
| `GQR_CAST_U16` | `3` |
| `GQR_CAST_S8` | `4` |
| `GQR_CAST_S16` | `5` |

## Not in libogc2

These are in libogc's `ogc/cast.h`, but not in libogc2.

- `GQR_SCALE_MASK`
- `__castu8f32()`
- `__castu16f32()`
- `__casts8f32()`
- `__casts16f32()`
- `__castf32u8()`
- `__castf32u16()`
- `__castf32s8()`
- `__castf32s16()`
