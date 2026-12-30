<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/video.h . Do not edit: change the headers, or written/. -->

# ogc/video.h

`#include <ogc/video.h>`

VIDEO subsystem.

**Compared with libogc:** 13 new, 4 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### VIDEO_GetNextFramebuffer

```c
void *VIDEO_GetNextFramebuffer(void);
```

### VIDEO_GetCurrentFramebuffer

```c
void *VIDEO_GetCurrentFramebuffer(void);
```

### VIDEO_Init

```c
void VIDEO_Init(void);
```

Initializes the VIDEO subsystem. This call should be done in the early stages of your main()

### VIDEO_Flush

```c
void VIDEO_Flush(void);
```

Flush the shadow registers to the drivers video registers.

### VIDEO_SetBlack

```c
void VIDEO_SetBlack(bool black);
```

Blackout the VIDEO interface.

| Parameter | Meaning |
| --- | --- |
| `black` | Boolean flag to determine whether to blackout the VI or not. |

### VIDEO_Set3D

**New in libogc2**

```c
void VIDEO_Set3D(bool threeD);
```

### VIDEO_GetRetraceCount

**New in libogc2**

```c
u32 VIDEO_GetRetraceCount(void);
```

Get current retrace count.

**Returns** retrace count

### VIDEO_GetRetraceRate

**New in libogc2**

```c
f32 VIDEO_GetRetraceRate(void);
```

### VIDEO_GetNextField

```c
u32 VIDEO_GetNextField(void);
```

Get the next field.

**Returns** [field](video_types.md#video-field-types)

### VIDEO_GetCurrentLine

```c
u32 VIDEO_GetCurrentLine(void);
```

Get current video line.

**Returns** line number

### VIDEO_GetCurrentTvMode

```c
u32 VIDEO_GetCurrentTvMode(void);
```

Get current configured TV mode.

**Returns** [tvmode](video_types.md#video-standard-types)

### VIDEO_GetScanMode

**New in libogc2**

```c
u32 VIDEO_GetScanMode(void);
```

Get current configured scan mode.

**Returns** [scanmode](video_types.md#video-mode-types)

### VIDEO_GetAspectRatio

**New in libogc2**

```c
f32 VIDEO_GetAspectRatio(void);
```

Calculate aspect ratio using the current configuration.

**Returns** aspect ratio

### VIDEO_Configure

**Changed from libogc**

```c
void VIDEO_Configure(const GXRModeObj *rmode);
```

In libogc:

```c
void VIDEO_Configure(GXRModeObj *rmode);
```

Configure the VI with the given render mode object.

| Parameter | Meaning |
| --- | --- |
| `rmode` | pointer to the video/render mode configuration. |

### VIDEO_ConfigurePan

**New in libogc2**

```c
void VIDEO_ConfigurePan(u16 xOrg, u16 yOrg, u16 width, u16 height);
```

### VIDEO_GetFrameBufferPan

**New in libogc2**

```c
void VIDEO_GetFrameBufferPan(
    u16 *xOrg,
    u16 *yOrg,
    u16 *width,
    u16 *height,
    u16 *stride
);
```

### VIDEO_GetFrameBufferSize

**Changed from libogc**

```c
u32 VIDEO_GetFrameBufferSize(const GXRModeObj *rmode);
```

In libogc:

```c
u32 VIDEO_GetFrameBufferSize(GXRModeObj *rmode);
```

### VIDEO_ClearFrameBuffer

**Changed from libogc**

```c
void VIDEO_ClearFrameBuffer(const GXRModeObj *rmode, void *fb, u32 color);
```

In libogc:

```c
void VIDEO_ClearFrameBuffer(GXRModeObj *rmode, void *fb, u32 color);
```

Clear the given framebuffer.

| Parameter | Meaning |
| --- | --- |
| `rmode` | pointer to a [`GXRModeObj`](gx_struct.md#gxrmodeobj), specifying the mode. |
| `fb` | pointer to the startaddress of the framebuffer to clear. |
| `color` | YUYUV value to use for clearing. |

### VIDEO_WaitVSync

```c
void VIDEO_WaitVSync(void);
```

Wait until the next vertical retrace.

### VIDEO_WaitForRetrace

**New in libogc2**

```c
u32 VIDEO_WaitForRetrace(u32 count);
```

Wait until the specified retrace count.

**Returns** retrace count

### VIDEO_WaitForFlush

**New in libogc2**

```c
void VIDEO_WaitForFlush(void);
```

### VIDEO_SetNextFramebuffer

```c
void VIDEO_SetNextFramebuffer(void *fb);
```

Set the framebuffer for the next VI register update.

### VIDEO_SetNextRightFramebuffer

```c
void VIDEO_SetNextRightFramebuffer(void *fb);
```

Set the right framebuffer for the next VI register update. This is used for 3D Gloves for instance.

### VIDEO_SetPreRetraceCallback

```c
VIRetraceCallback VIDEO_SetPreRetraceCallback(VIRetraceCallback callback);
```

Set the Pre-Retrace callback function. This function is called within the video interrupt handler before the VI registers will be updated.

| Parameter | Meaning |
| --- | --- |
| `callback` | pointer to the callback function which is called at pre-retrace. |

**Returns** Old pre-retrace callback or NULL

### VIDEO_SetPostRetraceCallback

```c
VIRetraceCallback VIDEO_SetPostRetraceCallback(VIRetraceCallback callback);
```

Set the Post-Retrace callback function. This function is called within the video interrupt handler after the VI registers are updated.

| Parameter | Meaning |
| --- | --- |
| `callback` | pointer to the callback function which is called at post-retrace. |

**Returns** Old post-retrace callback or NULL

### VIDEO_HaveComponentCable

```c
u32 VIDEO_HaveComponentCable(void);
```

Check for a component cable. This function returns 1 when a Component (YPbPr) cable is connected.

**Returns** 1 if a component cable is connected, 0 otherwise

### VIDEO_GetPreferredMode

```c
GXRModeObj *VIDEO_GetPreferredMode(GXRModeObj *mode);
```

### VIDEO_SetAdjustingValues

**New in libogc2**

```c
void VIDEO_SetAdjustingValues(s16 posX, s16 posY);
```

### VIDEO_GetAdjustingValues

**New in libogc2**

```c
void VIDEO_GetAdjustingValues(s16 *posX, s16 *posY);
```

### VIDEO_EnablePositionInterrupt

**New in libogc2**

```c
void VIDEO_EnablePositionInterrupt(
    s16 posX,
    s16 posY,
    VIPositionCallback callback
);
```

### VIDEO_DisablePositionInterrupt

**New in libogc2**

```c
VIPositionCallback VIDEO_DisablePositionInterrupt(void);
```

## Types

### VIRetraceCallback

```c
typedef void(* VIRetraceCallback) (u32 retraceCount);
```

function pointer typedef for the user's retrace callback

### VIPositionCallback

**Changed from libogc**

```c
typedef void(* VIPositionCallback) (s16 posX, s16 posY);
```

In libogc:

```c
typedef void(* VIPositionCallback) (u32 posX, u32 posY);
```

## Not in libogc2

These are in libogc's `ogc/video.h`, but not in libogc2.

- `VIDEO_GetVideoScanMode()`
