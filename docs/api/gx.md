<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/gx.h . Do not edit: change the headers, or written/. -->

# ogc/gx.h

`#include <ogc/gx.h>`

GX subsystem.

**Compared with libogc:** 47 new, 22 changed, 2 [no longer there](#not-in-libogc2).

The constants are on [their own page](gx-constants.md).

## Functions

### GX_Init

```c
GXFifoObj *GX_Init(void *base, u32 size);
```

Initializes the graphics processor to its initial state.

This function sets the default state of the graphics processor and should be called before any other GX functions. This function sets up an immediate-mode method of communicating graphics commands from the CPU to the Graphics Processor (GP). This function will initialize a FIFO and attach it to both the CPU and GP. The CPU will write commands to the FIFO and the GP will read the commands. This function returns a pointer to the initialized FIFO. The application must allocate the memory for the FIFO. The parameter *base* is a pointer to the allocated main memory and must be aligned to 32B. *size* is the size of the FIFO in bytes and must be a multiple of 32B. Refer to additional notes in [`GX_InitFifoBase()`](#gx_initfifobase) concerning the FIFO memory.

> [!NOTE]
> It is also possible to override the default immediate-mode style and instead buffer the graphics for frame *n+1* while the GP is reading the graphics for frame *n*. See [`GX_SetCPUFifo()`](#gx_setcpufifo) and [`GX_SetGPFifo()`](#gx_setgpfifo) for further information.

> [!NOTE]
> This function also designates the calling thread as the default GX thread; i.e., it assumes the calling thread is the one responsible for generating graphics data. This thread will be the thread to be suspended when the FIFO gets too full. The current GX thread can be changed by calling [`GX_SetCurrentGXThread()`](#gx_setcurrentgxthread).

| Parameter | Meaning |
| --- | --- |
| `base` | pointer to the GX FIFO buffer base address. Must be aligned on a 32 Byte boundery. |
| `size` | size of buffer. Must be a multiple of 32. |

**Returns** pointer to the intialized [`GXFifoObj`](#gxfifoobj) object.

### GX_InitFifoBase

```c
void GX_InitFifoBase(GXFifoObj *fifo, void *base, u32 size);
```

Describes the area of main memory that will be used for this *fifo*.

The Graphics FIFO is the mechanism used to communicate graphics commands from the CPU to the Graphics Processor (GP). The FIFO base pointer should be 32-byte aligned. memalign() can return 32-byte aligned pointers. The size should also be a multiple of 32B.

The CPU's write-gather pipe is used to write data to the FIFO. Therefore, the FIFO memory area must be forced out of the CPU cache prior to being used. [`DCInvalidateRange()`](cache.md#dcinvalidaterange) may be used for this purpose. Due to the mechanics of flushing the write-gather pipe, the FIFO memory area should be at least 32 bytes larger than the maximum expected amount of data stored. Up to 32 NOPs may be written at the end during flushing.

> [!NOTE]
> [`GX_Init()`](#gx_init) also takes the arguments *base* and *size* and initializes a FIFO using these values and attaches the FIFO to both the CPU and GP. The application must allocate the memory for the graphics FIFO before calling [`GX_Init()`](#gx_init). Therefore, it is not necessary to call this function unless you want to resize the default FIFO sometime after [`GX_Init()`](#gx_init) has been called or you are creating a new FIFO. The minimum size is 64kB defined by `GX_FIFO_MINSIZE`.

> [!NOTE]
> This function will also set the read and write pointers for the FIFO to the base address, so ordinarily it is not necessary to call [`GX_InitFifoPtrs()`](#gx_initfifoptrs) when initializing the FIFO. In addition, This function sets the FIFO's high water mark to (size-16kB) and the low water mark to (size/2), so it is also not necessary to call [`GX_InitFifoLimits()`](#gx_initfifolimits).

| Parameter | Meaning |
| --- | --- |
| `fifo` | the fifo struct to use |
| `base` | ptr to the base of allocation; must be 32-byte aligned |
| `size` | size of the FIFO in bytes; must be multiple of 32; size must be `GX_FIFO_MINSIZE` or larger |

### GX_InitFifoLimits

```c
void GX_InitFifoLimits(GXFifoObj *fifo, u32 hiwatermark, u32 lowatermark);
```

Sets the high and low water mark for the *fifo*.

The high and low water marks are used in *immediate-mode*, i.e. when the *fifo* is attached to both the CPU and Graphics Processor (GP) (see [`GX_SetCPUFifo()`](#gx_setcpufifo) and [`GX_SetGPFifo()`](#gx_setgpfifo)).

The hardware keeps track of the number of bytes between the read and write pointers. This number represents how full the FIFO is, and when it is greater than or equal to the *hiwatermark*, the hardware issues an interrupt. The GX API will suspend sending graphics to the Graphics FIFO until it has emptied to a certain point. The *lowatermark* is used to set the point at which the FIFO is empty enough to resume sending graphics commands to the FIFO. Both *hiwatermark* and *lowatermark* should be in multiples of 32B. The count for *lowatermark* should be less than *hiwatermark*. Of course, *hiwatermark* and *lowatermark* must be less than the size of the FIFO.

> [!NOTE]
> When the FIFO is only attached to the CPU or only attached to the GP, the high and low water mark interrupts are disabled.

| Parameter | Meaning |
| --- | --- |
| `fifo` | the fifo struct to use |
| `hiwatermark` | number of bytes to be queued before libogc stops writing commands to the FIFO |
| `lowatermark` | number of bytes to be queued before libogc resumes writing commands to the FIFO |

### GX_InitFifoPtrs

```c
void GX_InitFifoPtrs(GXFifoObj *fifo, void *rd_ptr, void *wt_ptr);
```

Sets the *fifo* read and write pointers.

> [!NOTE]
> This is normally done only during initialization of the FIFO. After that, the graphics hardware manages the FIFO pointers.

| Parameter | Meaning |
| --- | --- |
| `fifo` | the fifo struct to use |
| `rd_ptr` | the pointer to use for the FIFO read pointer; must be 32-byte aligned |
| `wt_ptr` | the pointer to use for the FIFO write pointer; must be 32-byte aligned |

### GX_GetFifoPtrs

```c
void GX_GetFifoPtrs(const GXFifoObj *fifo, void **rd_ptr, void **wt_ptr);
```

Returns the current value of the Graphics FIFO read and write pointers.

> [!NOTE]
> See [`GX_EnableBreakPt()`](#gx_enablebreakpt) for an example of why you would do this.

| Parameter | Meaning |
| --- | --- |
| `fifo` | pointer to a FIFO struct |
| `rd_ptr` | *Written to.* address of the FIFO read pointer |
| `wt_ptr` | *Written to.* address of the FIFO write pointer |

### GX_SetCPUFifo

**Changed from libogc**

```c
void GX_SetCPUFifo(const GXFifoObj *fifo);
```

In libogc:

```c
void GX_SetCPUFifo(GXFifoObj *fifo);
```

Attaches a FIFO to the CPU.

> [!NOTE]
> If the FIFO being attached is one already attached to the GP, the FIFO can be considered to be in immediate mode. If not, the CPU can write commands, and the GP will execute them when the GP attaches to this FIFO (multi-buffered mode).

| Parameter | Meaning |
| --- | --- |
| `fifo` | fifo struct containing info on the FIFO to attach |

### GX_SetGPFifo

**Changed from libogc**

```c
void GX_SetGPFifo(const GXFifoObj *fifo);
```

In libogc:

```c
void GX_SetGPFifo(GXFifoObj *fifo);
```

Attaches *fifo* to the GP.

> [!NOTE]
> If the FIFO is also attached to the CPU, the system is in immediate-mode, and the fifo acts like a true FIFO. In immediate-mode, graphics commands are fed directly from the CPU to the GP. In immediate-mode the FIFO's high and low water marks are active. The high and low water marks implement the flow-control mechanism between the CPU and GP. When the FIFO becomes more full than the high water mark, the CPU will stop writing graphics commands into the FIFO. When the FIFO empties to a point lower than the low water mark, the CPU will resume writing graphics commands into the FIFO. The high and low water marks are set when intializing the FIFO using [`GX_InitFifoLimits()`](#gx_initfifolimits).

> [!NOTE]
> If the FIFO is only attached to the GP, the FIFO acts like a buffer. In this case, high and low water marks are disabled, and the GP reads the FIFO until it is empty. Before attaching a new FIFO to the GP, you should make sure the previous FIFO is empty, using the *cmdIdle* status returned by [`GX_GetGPStatus()`](#gx_getgpstatus).

> [!NOTE]
> The break point mechanism can be used to force the FIFO to stop reading commands at a certain point; see [`GX_EnableBreakPt()`](#gx_enablebreakpt).

| Parameter | Meaning |
| --- | --- |
| `fifo` | struct containing info on the FIFO to attach |

### GX_GetCPUFifo

```c
void GX_GetCPUFifo(GXFifoObj *fifo);
```

Copies the information from the currently attached CPU FIFO into *fifo*.

| Parameter | Meaning |
| --- | --- |
| `fifo` | *Written to.* the object to copy the current CPU FIFO object data into |

### GX_GetGPFifo

```c
void GX_GetGPFifo(GXFifoObj *fifo);
```

Copies the information from the currently attached GP FIFO info *fifo*.

| Parameter | Meaning |
| --- | --- |
| `fifo` | *Written to.* the object to copy the current GP FIFO object data into |

### GX_GetFifoBase

```c
void *GX_GetFifoBase(const GXFifoObj *fifo);
```

Get the base address for a given *fifo*.

| Parameter | Meaning |
| --- | --- |
| `fifo` | the object to get the address from |

**Returns** pointer to the base address of the FIFO in main memory.

### GX_GetFifoCount

```c
u32 GX_GetFifoCount(const GXFifoObj *fifo);
```

Returns number of cache lines in the FIFO.

> [!NOTE]
> The count is incorrect if an overflow has occurred (i.e. you have written more data than the size of the fifo), as the hardware cannot detect an overflow in general.

| Parameter | Meaning |
| --- | --- |
| `fifo` | the FIFO to get the count from |

**Returns** number of cache lines in the FIFO

### GX_GetFifoSize

```c
u32 GX_GetFifoSize(const GXFifoObj *fifo);
```

Get the size of a given *fifo*.

| Parameter | Meaning |
| --- | --- |
| `fifo` | the object to get the size from |

**Returns** size of the FIFO, in bytes

### GX_GetFifoWrap

```c
u8 GX_GetFifoWrap(const GXFifoObj *fifo);
```

Returns a non-zero value if the write pointer has passed the TOP of the FIFO.

Returns true only if the FIFO is attached to the CPU and the FIFO write pointer has passed the top of the FIFO. Use the return value to detect whether or not an overflow has occured by initializing the FIFO's write pointer to the base of the FIFO before sending any commands to the FIFO.

> [!NOTE]
> If the FIFO write pointer is not explicitly set to the base of the FIFO, you cannot rely on this function to detect overflows.

| Parameter | Meaning |
| --- | --- |
| `fifo` | the object to get the wrap status from |

**Returns** wrap value

### GX_SetDrawDoneCallback

```c
GXDrawDoneCallback GX_SetDrawDoneCallback(GXDrawDoneCallback cb);
```

Installs a callback that is invoked whenever a DrawDone command is encountered by the GP.

The DrawDone command is sent by [`GX_SetDrawDone()`](#gx_setdrawdone).

> [!NOTE]
> By the time the callback is invoked, the GP will already have resumed reading from the FIFO, if there are any commands in it.

| Parameter | Meaning |
| --- | --- |
| `cb` | callback to be invoked when DrawDone is encountered |

**Returns** pointer to the previous callback

### GX_SetBreakPtCallback

```c
GXBreakPtCallback GX_SetBreakPtCallback(GXBreakPtCallback cb);
```

Registers *cb* as a function to be invoked when a break point is encountered.

> [!WARNING]
> The callback will run with interrupts disabled, so it should terminate as quickly as possible.

| Parameter | Meaning |
| --- | --- |
| `cb` | function to be invoked when the breakpoint is encountered; NULL means no function will run |

**Returns** pointer to the previous callback function

### GX_AbortFrame

```c
void GX_AbortFrame(void);
```

Aborts the current frame.

This command will reset the entire graphics pipeline, including any commands in the graphics FIFO.

> [!NOTE]
> Texture memory will not be reset, so currently loaded textures will still be valid; however, when loading texture using [`GX_PreloadEntireTexture()`](#gx_preloadentiretexture) or TLUTs using [`GX_LoadTlut()`](#gx_loadtlut), you must make sure the command completed. You can use the draw sync mechanism to do this; see [`GX_SetDrawSync()`](#gx_setdrawsync) and [`GX_GetDrawSync()`](#gx_getdrawsync).

### GX_Flush

```c
void GX_Flush(void);
```

Flushes all commands to the GP.

Specifically, it flushes the write-gather FIFO in the CPU to make sure that all commands are sent to the GP.

### GX_SetMisc

```c
void GX_SetMisc(u32 token, u32 value);
```

Sets miscellanous settings in the GP.

| Parameter | Meaning |
| --- | --- |
| `token` | setting to change |
| `value` | value to change the setting to |

### GX_SetDrawDone

```c
void GX_SetDrawDone(void);
```

Sends a DrawDone command to the GP.

When all previous commands have been processed and the pipeline is empty, a *DrawDone* status bit will be set, and an interrupt will occur. You can receive notification of this event by installing a callback on the interrupt with [`GX_SetDrawDoneCallback()`](#gx_setdrawdonecallback), or you can poll the status bit with [`GX_WaitDrawDone()`](#gx_waitdrawdone). This function also flushes the write-gather FIFO in the CPU to make sure that all commands are sent to the graphics processor.

> [!NOTE]
> This function is normally used in multibuffer mode (see [`GX_SetCPUFifo()`](#gx_setcpufifo)). In immediate mode, the [`GX_DrawDone()`](#gx_drawdone) command can be used, which both sends the command and stalls until the DrawDone status is true.

### GX_WaitDrawDone

```c
void GX_WaitDrawDone(void);
```

Stalls until *DrawDone* is encountered by the GP.

It means all graphics commands sent before this DrawDone command have executed and the last pixel has been written to the frame buffer. You may want to execute some non-graphics operations between executing [`GX_SetDrawDone()`](#gx_setdrawdone) and this function, but if you simply want to wait and have nothing to execute, you can use [`GX_DrawDone()`](#gx_drawdone).

> [!NOTE]
> This function is normally used in immediate mode (see [`GX_SetCPUFifo()`](#gx_setcpufifo)). In multibuffer mode, sending the '*done*' command is separated from polling the '*done*' status (see [`GX_SetDrawDone()`](#gx_setdrawdone) and [`GX_WaitDrawDone()`](#gx_waitdrawdone)).

### GX_GetDrawSync

```c
u16 GX_GetDrawSync(void);
```

Returns the value of the token register, which is written using the [`GX_SetDrawSync()`](#gx_setdrawsync) function.

**Returns** the value of the token register.

### GX_SetDrawSync

```c
void GX_SetDrawSync(u16 token);
```

This function sends a token into the command stream.

When the token register is set, an interrupt will also be received by the CPU. You can install a callback on this interrupt with [`GX_SetDrawSyncCallback()`](#gx_setdrawsynccallback). Draw syncs can be used to notify the CPU that the graphics processor is finished using a shared resource (a vertex array for instance).

| Parameter | Meaning |
| --- | --- |
| `token` | 16-bit value to write to the token register. |

### GX_SetDrawSyncCallback

```c
GXDrawSyncCallback GX_SetDrawSyncCallback(GXDrawSyncCallback cb);
```

Installs a callback that is invoked whenever a DrawSync token is encountered by the graphics pipeline.

The callback's argument is the value of the token most recently encountered. Since it is possible to miss tokens (graphics processing does not stop while the callback is running), your code should be capable of deducing if any tokens have been missed.

| Parameter | Meaning |
| --- | --- |
| `cb` | callback to be invoked when the DrawSync tokens are encountered in the graphics pipeline. |

**Returns** pointer to the previously set callback function.

### GX_DisableBreakPt

```c
void GX_DisableBreakPt(void);
```

Allows reads from the FIFO currently attached to the Graphics Processor (GP) to resume.

See [`GX_EnableBreakPt()`](#gx_enablebreakpt) for an explanation of the FIFO break point feature.

> [!NOTE]
> The breakpoint applies to the FIFO currently attached to the Graphics Processor (GP) (see [`GX_SetGPFifo()`](#gx_setgpfifo)).

### GX_EnableBreakPt

```c
void GX_EnableBreakPt(void *break_pt);
```

Sets a breakpoint that causes the GP to halt when encountered.

> [!NOTE]
> The break point feature allows the application to have two frames of graphics in the FIFO at the same time, overlapping one frame's processing by the graphics processor with another frame's processing by the CPU. For example, suppose you finish writing the graphics commands for one frame and are ready to start on the next. First, execute a [`GX_Flush()`](#gx_flush) command to make sure all the data in the CPU write gatherer is flushed into the FIFO. This will also align the FIFO write pointer to a 32B boundary. Next, read the value of the current write pointer using [`GX_GetFifoPtrs()`](#gx_getfifoptrs). Write the value of the write pointer as the break point address using [`GX_EnableBreakPt()`](#gx_enablebreakpt). When the FIFO read pointer reaches the break point address the hardware will disable reads from the FIFO. The status *brkpt*, returned by [`GX_GetGPStatus()`](#gx_getgpstatus), can be polled to detect when the break point is reached. The application can then decide when to disable the break point, using [`GX_DisableBreakPt()`](#gx_disablebreakpt), which will allow the FIFO to resume reading graphics commands.

> [!NOTE]
> FIFO reads will stall when the GP FIFO read pointer is equal to the break point address *break_pt*. To re-enable reads of the GP FIFO, use [`GX_DisableBreakPt()`](#gx_disablebreakpt).

> [!NOTE]
> Use [`GX_SetBreakPtCallback()`](#gx_setbreakptcallback) to set what function runs when the breakpoint is encountered.

| Parameter | Meaning |
| --- | --- |
| `break_pt` | address for GP to break on when read. |

### GX_DrawDone

```c
void GX_DrawDone(void);
```

Sends a DrawDone command to the GP and stalls until its subsequent execution.

> [!NOTE]
> This function is equivalent to calling [`GX_SetDrawDone()`](#gx_setdrawdone) then [`GX_WaitDrawDone()`](#gx_waitdrawdone).

### GX_TexModeSync

```c
void GX_TexModeSync(void);
```

Inserts a synchronization command into the graphics FIFO. When the Graphics Processor sees this command, it will allow the texture pipeline to flush before continuing.

This command is necessary when changing the usage of regions of texture memory from preloaded or TLUT to cached areas. It makes sure that the texture pipeline is finished with that area of the texture memory prior to changing its usage. This function should be called prior to drawing any primitives that uses the texture memory region in its new mode. It is not necessary to call this command when changing texture memory regions from cached to preloaded (or TLUT), since the commands to load the regions with data will cause the necessary synchronization to happen automatically.

### GX_InvVtxCache

```c
void GX_InvVtxCache(void);
```

Invalidates the vertex cache.

Specifically, this functions invalidates the vertex cache tags. This function should be used whenever you relocate or modify data that is read by, or may be cached by, the vertex cache. The invalidate is very fast, taking only two Graphics Processor (GP) clock cycles to complete.

> [!NOTE]
> The vertex cache is used to cache indexed attribute data. Any attribute that is set to `GX_INDEX8` or `GX_INDEX16` in the current vertex descriptor (see [`GX_SetVtxDesc()`](#gx_setvtxdesc)) is indexed. Direct data bypasses the vertex cache. Direct data is any attribute that is set to `GX_DIRECT` in the current vertex descriptor.

### GX_ClearVtxDesc

```c
void GX_ClearVtxDesc(void);
```

Clears all vertex attributes of the current vertex descriptor to GX_NONE.

> [!NOTE]
> The same functionality can be obtained using [`GX_SetVtxDescv()`](#gx_setvtxdescv), however using [`GX_ClearVtxDesc()`](#gx_clearvtxdesc) is much more efficient.

### GX_LoadProjectionMtx

**Changed from libogc**

```c
void GX_LoadProjectionMtx(const Mtx44 mt, u8 type);
```

In libogc:

```c
void GX_LoadProjectionMtx(Mtx44 mt, u8 type);
```

Sets the projection matrix.

> [!NOTE]
> Only two types of projection matrices are supported: `GX_PERSPECTIVE` or `GX_ORTHOGRAPHIC`.

| Parameter | Meaning |
| --- | --- |
| `mt` | matrix to use for the perspective |
| `type` | which perspective type to use |

### GX_SetViewport

```c
void GX_SetViewport(
    f32 xOrig,
    f32 yOrig,
    f32 wd,
    f32 ht,
    f32 nearZ,
    f32 farZ
);
```

Sets the viewport rectangle in screen coordinates.

The screen origin (*xOrig* = 0.0f, *yOrig* = 0.0f) is at the top left corner of the display. Floating point arguments allow the viewport to be adjusted by 1/2 line for interlaced field rendering modes; see [`GX_SetViewportJitter()`](#gx_setviewportjitter). The viewport depth parameters are normalized coordinates from 0.0f - 1.0f. The GX API will convert the depth range values to proper scale values depending on the type and format of the Z-buffer.

> [!NOTE]
> You should avoid using negative values for *xOrig* or *yOrig*. While this may work, it may cause problems with points and lines being clipped incorrectly. If you need to shift the viewport up or left, consider using [`GX_SetScissorBoxOffset()`](#gx_setscissorboxoffset) instead.

| Parameter | Meaning |
| --- | --- |
| `xOrig` | left-most X coordinate on the screen |
| `yOrig` | top-most Y coordinate on the screen |
| `wd` | width of the viewport |
| `ht` | height of the viewport |
| `nearZ` | value to use for near depth scale |
| `farZ` | value to use for far depth scale |

### GX_SetViewportJitter

```c
void GX_SetViewportJitter(
    f32 xOrig,
    f32 yOrig,
    f32 wd,
    f32 ht,
    f32 nearZ,
    f32 farZ,
    u32 field
);
```

Sets the viewport and adjusts the viewport's line offset for interlaced field rendering.

Depending on whether the viewport starts on an even or odd line, and whether the next *field* to be rendered is even or odd, the viewport may be adjusted by half a line. This has the same effect as slightly tilting the camera down and is necessary for interlaced rendering. No other camera adjustment (i.e. don't change the projection matrix) is needed for interlaced field rendering.

> [!NOTE]
> To set a viewport *without* jitter, use [`GX_SetViewport()`](#gx_setviewport).

| Parameter | Meaning |
| --- | --- |
| `xOrig` | left-most X coordinate on the screen |
| `yOrig` | top-most Y coordinate on the screen |
| `wd` | width of the viewport |
| `ht` | height of the viewport |
| `nearZ` | value to use for near depth scale |
| `farZ` | value to use for far depth scale |
| `field` | whether the next field is even (0) or odd (1) |

### GX_SetChanCtrl

```c
void GX_SetChanCtrl(
    s32 channel,
    u8 enable,
    u8 ambsrc,
    u8 matsrc,
    u8 litmask,
    u8 diff_fn,
    u8 attn_fn
);
```

Sets the lighting controls for a particular color channel.

The color channel can have one or more (up to 8) lights associated with it, set using *litmask*. The *diff_fn* and *attn_fn* parameters control the lighting equation for all lights associated with this channel; the *ambsrc* and *matsrc* can be used to select whether the input source colors come from register colors or vertex colors. When the channel *enable* is set to `GX_FALSE`, the material color source (set by *matsrc*) is passed through as the channel's output color. When the channel *enable* is `GX_TRUE`, the output color depends on the settings of the other controls (i.e., the lighting equation). [`GX_Init()`](#gx_init) sets the *enable* for all channels to `GX_FALSE`. This function only configures the lighting channel; to output the result of the channel computation, use [`GX_SetNumChans()`](#gx_setnumchans).

> [!NOTE]
> Even though channels `GX_COLOR0` and `GX_ALPHA0` are controlled separately for lighting, they are rasterized together as one RGBA color, effectively `GX_COLOR0A0`. The same is true for `GX_COLOR1` and `GX_ALPHA1`– effectively, they are rasterized as `GX_COLOR1A1`. Since there is only one rasterizer for color in the graphics hardware, you must choose which color to rasterize for each stage in the Texture Environment (TEV) unit. This is accomplished using [`GX_SetTevOrder()`](#gx_settevorder).

> [!NOTE]
> In order to use a vertex color in channel `GX_COLOR1A1`, two colors per vertex must be supplied, i.e. both `GX_VA_CLR0` and `GX_VA_CLR1` must be enabled in the current vertex descriptor. If only `GX_VA_CLR0` **or** `GX_VA_CLR1` is enabled in the current vertex descriptor, the vertex color is directed to the channel `GX_VA_COLOR0A0`.

> [!NOTE]
> When *ambsrc* is set to `GX_SRC_REG`, the color set by [`GX_SetChanAmbColor()`](#gx_setchanambcolor) is used as the ambient color. When *matsrc* is `GX_SRC_REG`, the color set by [`GX_SetChanMatColor()`](#gx_setchanmatcolor) is used as the material color.

| Parameter | Meaning |
| --- | --- |
| `channel` | color channel to use |
| `enable` | whether or not to enable lighting for this channel |
| `ambsrc` | source for the ambient color |
| `matsrc` | source for the material color |
| `litmask` | [Light ID](gx-constants.md#light-id) or IDs to associate with this channel |
| `diff_fn` | [Diffuse function](gx-constants.md#diffuse-function) to use |
| `attn_fn` | [Attenuation function](gx-constants.md#attenuation-function) to use |

### GX_SetChanAmbColor

```c
void GX_SetChanAmbColor(s32 channel, GXColor color);
```

Sets the ambient color register for color channel *chan*.

This color will be used by the channel as the ambient color if the ambient source, set by [`GX_SetChanCtrl()`](#gx_setchanctrl), is `GX_SRC_REG`.

| Parameter | Meaning |
| --- | --- |
| `channel` | channel to set |
| `color` | color to set it to |

### GX_SetChanMatColor

```c
void GX_SetChanMatColor(s32 channel, GXColor color);
```

Sets the material color register for color channel *chan*.

This color will be used by the channel as the material color if the material source, set by [`GX_SetChanCtrl()`](#gx_setchanctrl), is `GX_SRC_REG`.

| Parameter | Meaning |
| --- | --- |
| `channel` | channel to set |
| `color` | color to set it to |

### GX_SetArray

**Changed from libogc**

```c
void GX_SetArray(u32 attr, const void *ptr, u8 stride);
```

In libogc:

```c
void GX_SetArray(u32 attr, void *ptr, u8 stride);
```

Sets the array base pointer and stride for a single attribute.

The array base and stride are used to compute the address of indexed attribute data using the equation:

*attr_addr* = *ptr* + *attr_idx* \* *stride*

When drawing a graphics primitive that has been enabled to use indexed attributes (see [`GX_SetVtxDesc()`](#gx_setvtxdesc)), *attr_idx* is supplied in the vertex data. The format and size of the data in the array must also be described using [`GX_SetVtxAttrFmt()`](#gx_setvtxattrfmt). You can also index other data, such as matrices (see [`GX_LoadPosMtxIdx()`](#gx_loadposmtxidx), [`GX_LoadNrmMtxIdx3x3()`](#gx_loadnrmmtxidx3x3), and [`GX_LoadTexMtxIdx()`](#gx_loadtexmtxidx)), and light objects (see [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx)). In the case of matrices and light objects, the size and format of the data to be loaded is implied by the function call.

There is a base pointer, *ptr*, for each type of attribute as well as for light data and matrices. Each attribute can be stored in its own array for maximum data compression (i.e., removal of redundant attribute data). The *stride* is in byte units and is the distance between attributes in the array.

> [!NOTE]
> Indexed data is loaded into a vertex cache in the graphics processor. The vertex cache fetches 32B of data for each cache miss; therefore, there is a small performance benefit to aligning attribute arrays to 32B, and possibly for arranging vertex data so that it doesn't span 32B boundaries. Conveniently enough, memalign() returns 32-byte aligned pointers. For static data arrays, you can use the [`ATTRIBUTE_ALIGN(32)`](machine-processor.md#attribute_align) attribute macro to align the *ptr* to 32B.

| Parameter | Meaning |
| --- | --- |
| `attr` | [Vertex attribute array type](gx-constants.md#vertex-attribute-array-type) that the array is storing |
| `ptr` | pointer to the array itself |
| `stride` | stride (in bytes) between each element in the array |

### GX_SetVtxAttrFmt

```c
void GX_SetVtxAttrFmt(
    u8 vtxfmt,
    u32 vtxattr,
    u32 comptype,
    u32 compsize,
    u32 frac
);
```

Sets the attribute format (*vtxattr*) for a single attribute in the Vertex Attribute Table (VAT).

Each attribute format describes the data type (comptype), number of elements (compsize), and fixed point format (frac), if required. The are eight vertex formats available in the VAT. The vertex format describes the format of all attributes in a vertex. The application can pre-program all eight vertex formats and then select one of them during the actual drawing of geometry (See [`GX_Begin()`](#gx_begin)). Note that all vertices used to draw a particular graphics primitive will have the same format. The vertex format set using this function, along with the current vertex descriptor set using [`GX_SetVtxDesc()`](#gx_setvtxdesc), completely define the vertex data format.

> [!NOTE]
> The vertex format allows data to be sent to the graphics processor in its most *quantized* format. The graphics hardware will *inverse-quantize* the data (into floating point format) before it is used. The vertex attribute format is used to communicate the data quantization format to the hardware.

> [!NOTE]
> `GX_VA_NRM` and `GX_VA_NBT` attributes share the same type. Also, the frac for these attributes is fixed according to the type. The component count (compsize) for `GX_VA_NRM` must be set to `GX_NRM_XYZ`. The component count for `GX_VA_NBT` must be set to `GX_NRM_NBT` or `GX_NRM_NBT3`.

| Parameter | Meaning |
| --- | --- |
| `vtxfmt` | [Vertex format index](gx-constants.md#vertex-format-index) |
| `vtxattr` | [Vertex attribute array type](gx-constants.md#vertex-attribute-array-type) |
| `comptype` | [Attribute component type](gx-constants.md#attribute-component-type) |
| `compsize` | [Number of components in an attribute](gx-constants.md#number-of-components-in-an-attribute) |
| `frac` | number of fractional bits in a fixed-point number |

### GX_SetVtxAttrFmtv

**Changed from libogc**

```c
void GX_SetVtxAttrFmtv(u8 vtxfmt, const GXVtxAttrFmt *attr_list);
```

In libogc:

```c
void GX_SetVtxAttrFmtv(u8 vtxfmt, GXVtxAttrFmt *attr_list);
```

Sets multiple attribute formats within a single vertex format.

This is useful when you need to set all the attributes in a vertex format at once (e.g., during graphics initialization).

> [!NOTE]
> The constant `GX_MAX_VTXATTRFMT_LISTSIZE` should be used to allocate the list. You can get a current vertex format using GX_GetVtxAttrFmtv().

| Parameter | Meaning |
| --- | --- |
| `vtxfmt` | [Vertex format index](gx-constants.md#vertex-format-index) |
| `attr_list` | pointer to array of [`GXVtxAttrFmt`](#gxvtxattrfmt) structs to draw from |

### GX_SetVtxDesc

```c
void GX_SetVtxDesc(u8 attr, u8 type);
```

Sets the *type* of a single attribute (*attr*) in the current vertex descriptor.

The current vertex descriptor defines which attributes are present in a vertex and how each attribute is referenced. The current vertex descriptor is used by the Graphics Processor (GP) to interpret the graphics command stream produced by the GX API. In particular, the current vertex descriptor is used to parse the vertex data that is present in the command stream.

| Parameter | Meaning |
| --- | --- |
| `attr` | [Vertex attribute array type](gx-constants.md#vertex-attribute-array-type) |
| `type` | [Vertex data input type](gx-constants.md#vertex-data-input-type) |

### GX_SetVtxDescv

**Changed from libogc**

```c
void GX_SetVtxDescv(const GXVtxDesc *attr_list);
```

In libogc:

```c
void GX_SetVtxDescv(GXVtxDesc *attr_list);
```

Sets the type of multiple attributes.

This function is used when more than one attribute needs to be set (e.g., during initialization of geometry).

> [!NOTE]
> The constant `GX_MAX_VTXATTRFMT_LISTSIZE` can be used to allocate memory for *attr_list*

| Parameter | Meaning |
| --- | --- |
| `attr_list` | array of pointers to [`GXVtxDesc`](#gxvtxdesc) structs; last element of the array should be `GX_VA_NULL` |

### GX_GetVtxDescv

```c
void GX_GetVtxDescv(GXVtxDesc *attr_list);
```

Gets the type of multiple attributes.

This function saves the attributes that are current set. This is usually used in conjunction with GX_SetVtxDescv

> [!NOTE]
> The constant `GX_MAX_VTXATTRFMT_LISTSIZE` must be used to allocate memory for *attr_list*

| Parameter | Meaning |
| --- | --- |
| `attr_list` | array of pointers to [`GXVtxDesc`](#gxvtxdesc) structs |

### GX_EndDispList

```c
u32 GX_EndDispList(void);
```

Ends a display list and resumes writing graphics commands to the CPU FIFO.

This function returns the size of the display list written to the display list buffer since [`GX_BeginDispList()`](#gx_begindisplist) was called. If the display list size exceeds the size of the buffer allocated, a zero length size will be returned. The display list size is a multiple of 32B and any unsed commands in the last 32B will be padded with `GX_NOP`. The size returned should be passed to [`GX_CallDispList()`](#gx_calldisplist) when the display list needs to be executed.

> [!NOTE]
> Due to the mechanics of flushing the write-gather pipe (which is used to create the display list), the display buffer should be at least 32 bytes larger than the maximum expected amount of data stored. This function calls [`GX_Flush()`](#gx_flush), and thus it is not necessary to call [`GX_Flush()`](#gx_flush) explicitly after creating the display list.

> [!NOTE]
> A display list cannot be nested; i.e., no display list functions ([`GX_BeginDispList()`](#gx_begindisplist), [`GX_EndDispList()`](#gx_enddisplist) and [`GX_CallDispList()`](#gx_calldisplist)) can be called between a [`GX_BeginDispList()`](#gx_begindisplist) and [`GX_EndDispList()`](#gx_enddisplist) pair.

> [!NOTE]
> To execute a display list, use [`GX_CallDispList()`](#gx_calldisplist).

> [!WARNING]
> Bug: Specifying a display list buffer size for [`GX_BeginDispList()`](#gx_begindisplist) the exact size that the display list will be (after padding) will cause this function to return a very large (and very incorrect) value.

**Returns** 0 if display list size exceeds buffer, otherwise gives list size in bytes

### GX_Begin

```c
void GX_Begin(u8 primitve, u8 vtxfmt, u16 vtxcnt);
```

Begins drawing of a graphics primitive.

To draw a graphics primitive, a stream of vertex data matching the description of both [`GX_SetVtxDesc()`](#gx_setvtxdesc) and [`GX_SetVtxAttrFmt()`](#gx_setvtxattrfmt) is enclosed between [`GX_Begin()`](#gx_begin)/GX_End() pairs. The number of vertices between [`GX_Begin()`](#gx_begin) and [`GX_End()`](#gx_end) must match that specified by the *vtxcnt* parameter. The type of the primitive will determine the minimum number of vertices required. For example, a `GX_TRIANGLES` primitive must have at least 3 vertices.

> [!NOTE]
> Primitives in which the vertex order is clockwise to the viewer are considered front-facing (for culling purposes).

| Parameter | Meaning |
| --- | --- |
| `primitve` | [Primitive type](gx-constants.md#primitive-type) to draw |
| `vtxfmt` | [Vertex format index](gx-constants.md#vertex-format-index) to use |
| `vtxcnt` | number of vertices being drawn; maximum is 65535 |

### GX_BeginDispList

```c
void GX_BeginDispList(void *list, u32 size);
```

Begins a display list and disables writes to the FIFO currently attached to the CPU.

After this function is called, GX API functions that normally send command or data into the CPU FIFO will send them to the display list buffer instead of the FIFO until [`GX_EndDispList()`](#gx_enddisplist) is called. Writes to the CPU FIFO will be re-enabled when the function [`GX_EndDispList()`](#gx_enddisplist) executes.

Basically you can put most of GX API commands into a display list. However, since the use of display list can bypass all state coherences controlled by GX API in run-time, sometimes it brings some state collisions or incoherences that may lead to unexpected behavior or even graphics pipeline hang. The most recommended safe way is putting only primitives (regions enclosed by [`GX_Begin()`](#gx_begin) and [`GX_End()`](#gx_end)) that don't cause any state collisions.

> [!NOTE]
> The application is expected to allocate the memory for the display list buffer. If the display list exceeds the maximum size of the buffer, [`GX_EndDispList()`](#gx_enddisplist) will return 0. The address of the buffer must be 32-byte aligned; memalign() can return 32-byte-aligned pointers. You can use the macro [`ATTRIBUTE_ALIGN(32)`](machine-processor.md#attribute_align) to align statically allocated buffers.

> [!NOTE]
> The CPU's write-gather pipe is used to write graphics commands to the display list. Therefore, the display list buffer must be forced out of the CPU cache prior to being filled. [`DCInvalidateRange()`](cache.md#dcinvalidaterange) may be used for this purpose. In addition, due to the mechanics of flushing the write-gather pipe, the display list buffer should be at least 63 bytes larger than the maximum expected amount of data stored.

> [!NOTE]
> A display list cannot be nested; i.e., no display list functions ([`GX_BeginDispList()`](#gx_begindisplist), [`GX_EndDispList()`](#gx_enddisplist) and [`GX_CallDispList()`](#gx_calldisplist)) can be called between a [`GX_BeginDispList()`](#gx_begindisplist) and [`GX_EndDispList()`](#gx_enddisplist) pair.

> [!NOTE]
> To execute a display list, use [`GX_CallDispList()`](#gx_calldisplist).

| Parameter | Meaning |
| --- | --- |
| `list` | 32-byte aligned buffer to hold the list |
| `size` | size of the buffer, multiple of 32 |

### GX_CallDispList

**Changed from libogc**

```c
void GX_CallDispList(const void *list, u32 nbytes);
```

In libogc:

```c
void GX_CallDispList(void *list, u32 nbytes);
```

Causes the GP to execute graphics commands from the display *list* instead of from the GP FIFO.

When the number of bytes specified by *nbytes* have been read, the graphics processor will resume executing commands from the graphics FIFO. Graphics commands from a display list are prefetched into a separate 4KB FIFO. This prevents any data prefetched for the main graphics command stream from being lost during the display list call.

> [!NOTE]
> A display list cannot call another display list.

> [!NOTE]
> The display list must be padded to a length of 32B. All the data in the display list is interpreted by the graphics processor, so any unused memory at the end of a display list should be set to GX_NOP. If you create the display list using [`GX_BeginDispList()`](#gx_begindisplist)/GX_EndDispList(), this padding will be inserted automatically.

| Parameter | Meaning |
| --- | --- |
| `list` | 32-byte aligned pointer to the display list buffer |
| `nbytes` | number of bytes in the display list. Use the return value of [`GX_EndDispList()`](#gx_enddisplist) here. |

### GX_FastCallDispList

**New in libogc2**

```c
void GX_FastCallDispList(const void *list, u32 nbytes);
```

### GX_End

```c
void GX_End(void);
```

Used to end the drawing of a graphics primitive. This does nothing in libogc.

### GX_FastBegin

**New in libogc2**

```c
void GX_FastBegin(u8 primitve, u8 vtxfmt, u16 vtxcnt);
```

### GX_Position3f32

```c
void GX_Position3f32(f32 x, f32 y, f32 z);
```

### GX_Position3u16

```c
void GX_Position3u16(u16 x, u16 y, u16 z);
```

### GX_Position3s16

```c
void GX_Position3s16(s16 x, s16 y, s16 z);
```

### GX_Position3u8

```c
void GX_Position3u8(u8 x, u8 y, u8 z);
```

### GX_Position3s8

```c
void GX_Position3s8(s8 x, s8 y, s8 z);
```

### GX_Position2f32

```c
void GX_Position2f32(f32 x, f32 y);
```

### GX_Position2u16

```c
void GX_Position2u16(u16 x, u16 y);
```

### GX_Position2s16

```c
void GX_Position2s16(s16 x, s16 y);
```

### GX_Position2u8

```c
void GX_Position2u8(u8 x, u8 y);
```

### GX_Position2s8

```c
void GX_Position2s8(s8 x, s8 y);
```

### GX_Position1x8

```c
void GX_Position1x8(u8 index);
```

### GX_Position1x16

```c
void GX_Position1x16(u16 index);
```

### GX_Normal3f32

```c
void GX_Normal3f32(f32 nx, f32 ny, f32 nz);
```

### GX_Normal3s16

```c
void GX_Normal3s16(s16 nx, s16 ny, s16 nz);
```

### GX_Normal3s8

```c
void GX_Normal3s8(s8 nx, s8 ny, s8 nz);
```

### GX_Normal1x8

```c
void GX_Normal1x8(u8 index);
```

### GX_Normal1x16

```c
void GX_Normal1x16(u16 index);
```

### GX_Color4u8

```c
void GX_Color4u8(u8 r, u8 g, u8 b, u8 a);
```

### GX_Color3u8

```c
void GX_Color3u8(u8 r, u8 g, u8 b);
```

### GX_Color3f32

```c
void GX_Color3f32(f32 r, f32 g, f32 b);
```

### GX_Color1u32

```c
void GX_Color1u32(u32 clr);
```

### GX_Color1u16

```c
void GX_Color1u16(u16 clr);
```

### GX_Color1x8

```c
void GX_Color1x8(u8 index);
```

### GX_Color1x16

```c
void GX_Color1x16(u16 index);
```

### GX_TexCoord2f32

```c
void GX_TexCoord2f32(f32 s, f32 t);
```

### GX_TexCoord2u16

```c
void GX_TexCoord2u16(u16 s, u16 t);
```

### GX_TexCoord2s16

```c
void GX_TexCoord2s16(s16 s, s16 t);
```

### GX_TexCoord2u8

```c
void GX_TexCoord2u8(u8 s, u8 t);
```

### GX_TexCoord2s8

```c
void GX_TexCoord2s8(s8 s, s8 t);
```

### GX_TexCoord1f32

```c
void GX_TexCoord1f32(f32 s);
```

### GX_TexCoord1u16

```c
void GX_TexCoord1u16(u16 s);
```

### GX_TexCoord1s16

```c
void GX_TexCoord1s16(s16 s);
```

### GX_TexCoord1u8

```c
void GX_TexCoord1u8(u8 s);
```

### GX_TexCoord1s8

```c
void GX_TexCoord1s8(s8 s);
```

### GX_TexCoord1x8

```c
void GX_TexCoord1x8(u8 index);
```

### GX_TexCoord1x16

```c
void GX_TexCoord1x16(u16 index);
```

### GX_MatrixIndex1x8

```c
void GX_MatrixIndex1x8(u8 index);
```

### GX_AdjustForOverscan

**Changed from libogc**

```c
void GX_AdjustForOverscan(
    const GXRModeObj *rmin,
    GXRModeObj *rmout,
    u16 hor,
    u16 ver
);
```

In libogc:

```c
void GX_AdjustForOverscan(
    GXRModeObj *rmin,
    GXRModeObj *rmout,
    u16 hor,
    u16 ver
);
```

Takes a given render mode and returns a version that is reduced in size to account for overscan.

The number of pixels specified by *hor* is subtracted from each side of the screen, and the number of pixels specified by *ver* is subtracted from both the top and the bottom of the screen. The active screen area is centered within what the render mode specified before the adjustment.

> [!NOTE]
> Due to the wide possibilities of how a render mode may be configured, this function may not work in all cases. For instance, if you use Y-scaling to create a size difference between the EFB and XFB, this function may not do the right thing. In such cases, you should configure the desired render mode manually (or else call this function and then fix up the results).

| Parameter | Meaning |
| --- | --- |
| `rmin` | rmode that is being copied |
| `rmout` | rmode to hold the adjusted version. Needs to be allocated but can be uninitialized. |
| `hor` | pixels to trim from each side of the screen |
| `ver` | pixels to tim from top and bottom of the screen |

### GX_LoadPosMtxImm

**Changed from libogc**

```c
void GX_LoadPosMtxImm(const Mtx mt, u32 pnidx);
```

In libogc:

```c
void GX_LoadPosMtxImm(Mtx mt, u32 pnidx);
```

Used to load a 3x4 modelview matrix *mt* into matrix memory at location *pnidx*.

This matrix can be used to transform positions in model space to view space, either by making the matrix the current one (see [`GX_SetCurrentMtx()`](#gx_setcurrentmtx)), or by setting a matrix *pnidx* for each vertex. The parameter *mt* is a pointer to a 3x4 (row x column) matrix. The parameter *pnidx* is used to refer to the matrix location (see [Position-normal matrix index](gx-constants.md#position-normal-matrix-index)) in matrix memory.

You can also load a normal matrix ([`GX_LoadNrmMtxImm()`](#gx_loadnrmmtximm) or [`GX_LoadNrmMtxIdx3x3()`](#gx_loadnrmmtxidx3x3)) to the same *pnidx*. Generally, the normal matrix will be the inverse transpose of the position matrix. The normal matrix is used during vertex lighting. In cases where the modelview and inverse transpose of the modelview (excluding translation) are the same, you can load the *same* matrix for both position and normal transforms.

> [!NOTE]
> The matrix data is copied from DRAM through the CPU cache into the Graphics FIFO, so matrices loaded using this function are always coherent with the CPU cache.

| Parameter | Meaning |
| --- | --- |
| `mt` | the matrix to load |
| `pnidx` | [Position-normal matrix index](gx-constants.md#position-normal-matrix-index) to load into |

### GX_LoadPosMtxIdx

```c
void GX_LoadPosMtxIdx(u16 mtxidx, u32 pnidx);
```

Loads a 3x4 modelview matrix at index *mtxidx* from the array in main memory.

The array is set by [`GX_SetArray()`](#gx_setarray), and the matrix is loaded into matrix memory at index *pnidx* (see [Position-normal matrix index](gx-constants.md#position-normal-matrix-index)). This modelview matrix is used to transform positions in model space to view space, either by making the matrix the current one (see [`GX_SetCurrentMtx()`](#gx_setcurrentmtx)) or by setting a matrix *pnidx* for each vertex (see [`GX_SetVtxDesc()`](#gx_setvtxdesc)). The matrix will be loaded through the vertex cache.

You can also load a normal matrix ([`GX_LoadNrmMtxImm()`](#gx_loadnrmmtximm) or [`GX_LoadNrmMtxIdx3x3()`](#gx_loadnrmmtxidx3x3)) to the same *pnidx*. Generally, the normal matrix will be the inverse transpose of the position matrix. The normal matrix is used during vertex lighting. In cases where the modelview and inverse transpose of the modelview (excluding translation) are the same, you can load the *same* matrix for both position and normal transforms. Since indexed matrix loads are through the vertex cache, you will only incur the main memory bandwidth load of one matrix load.

> [!NOTE]
> The matrix is loaded directly from main memory into the matrix memory thrugh the vertex cache, so it is incoherent with the CPU's cache. It is the application's responsibility to flush any matrix data from the CPU cache (see [`DCStoreRange()`](cache.md#dcstorerange)) before calling this function.

| Parameter | Meaning |
| --- | --- |
| `mtxidx` | index to the matrix array to load |
| `pnidx` | [Position-normal matrix index](gx-constants.md#position-normal-matrix-index) to load into |

### GX_LoadNrmMtxImm

**Changed from libogc**

```c
void GX_LoadNrmMtxImm(const Mtx mt, u32 pnidx);
```

In libogc:

```c
void GX_LoadNrmMtxImm(Mtx mt, u32 pnidx);
```

Used to load a normal transform matrix into matrix memory at location *pnidx* from the 4x3 matrix *mt*.

This matrix is used to transform normals in model space to view space, either by making it the current matrix (see [`GX_SetCurrentMtx()`](#gx_setcurrentmtx)), or by setting a matrix pnidx for each vertex. The parameter *mt* is a pointer to a 3x4 (row x column) matrix. The translation terms in the 3x4 matrix are not needed for normal rotation and are ignored during the load. The parameter *pnidx* is used to refer to the matrix location (see [Position-normal matrix index](gx-constants.md#position-normal-matrix-index)) in matrix memory.

> [!NOTE]
> You can also load a position matrix ([`GX_LoadPosMtxImm()`](#gx_loadposmtximm)) to the same *pnidx*. Normally, the normal matrix will be the inverse transpose of the position (modelview) matrix and is used during vertex lighting. In cases where the modelview and the inverse transpose of the modelview matrix (excluding translation) are the same, the same matrix can be loaded for both normal and position matrices.

> [!NOTE]
> The matrix data is copied from main memory or the CPU cache into the Graphics FIFO, so matrices loaded by this function are always coherent with the CPU cache.

> [!NOTE]
> To load a normal matrix from a 3x3 matrix, use [`GX_LoadNrmMtxImm3x3()`](#gx_loadnrmmtximm3x3).

| Parameter | Meaning |
| --- | --- |
| `mt` | the matrix to load |
| `pnidx` | [Position-normal matrix index](gx-constants.md#position-normal-matrix-index) to load into |

### GX_LoadNrmMtxImm3x3

**Changed from libogc**

```c
void GX_LoadNrmMtxImm3x3(const Mtx33 mt, u32 pnidx);
```

In libogc:

```c
void GX_LoadNrmMtxImm3x3(Mtx33 mt, u32 pnidx);
```

Used to load a normal transform matrix into matrix memory at location *pnidx* from the 3x3 matrix *mt*.

This matrix is used to transform normals in model space to view space, either by making it the current matrix (see [`GX_SetCurrentMtx()`](#gx_setcurrentmtx)), or by setting a matrix pnidx for each vertex. The parameter *mt* is a pointer to a 3x3 (row x column) matrix. The translation terms in the 3x3 matrix are not needed for normal rotation and are ignored during the load. The parameter *pnidx* is used to refer to the matrix location (see [Position-normal matrix index](gx-constants.md#position-normal-matrix-index)) in matrix memory.

> [!NOTE]
> You can also load a position matrix ([`GX_LoadPosMtxImm()`](#gx_loadposmtximm)) to the same *pnidx*. Normally, the normal matrix will be the inverse transpose of the position (modelview) matrix and is used during vertex lighting. In cases where the modelview and the inverse transpose of the modelview matrix (excluding translation) are the same, the same matrix can be loaded for both normal and position matrices.

> [!NOTE]
> The matrix data is copied from main memory or the CPU cache into the Graphics FIFO, so matrices loaded by this function are always coherent with the CPU cache.

| Parameter | Meaning |
| --- | --- |
| `mt` | the matrix to load |
| `pnidx` | [Position-normal matrix index](gx-constants.md#position-normal-matrix-index) to load into |

### GX_LoadNrmMtxIdx3x3

```c
void GX_LoadNrmMtxIdx3x3(u16 mtxidx, u32 pnidx);
```

Loads a 3x3 normal matrix into matrix memory at location *pnidx* from a 3x3 matrix located at index *mtxidx* from the array in main memory.

The array is set by set by [`GX_SetArray()`](#gx_setarray), and the matrix is loaded into matrix memory at index *pnidx*. This matrix can be used to transform normals in model space to view space, either by making the matrix the current one (see [`GX_SetCurrentMtx()`](#gx_setcurrentmtx)), or by setting a matrix *pnidx* for each vertex (see [`GX_SetVtxDesc()`](#gx_setvtxdesc)). The matrix will be loaded through the vertex cache. You can also load a position matrix ([`GX_LoadPosMtxImm()`](#gx_loadposmtximm) or [`GX_LoadPosMtxIdx()`](#gx_loadposmtxidx)) to the same *pnidx*.

> [!NOTE]
> You cannot use an indexed load to load a 3x3 matrix from an indexed 3x4 matrix in main memory; you must use [`GX_LoadNrmMtxImm()`](#gx_loadnrmmtximm) for this case.

> [!NOTE]
> The matrix is loaded directly from main memory into the matrix memory through the vertex cache, therefore it is incoherent with the CPU's cache. It is the application's responsibility to flush any matrix data from the CPU cache (see [`DCStoreRange()`](cache.md#dcstorerange)) before calling this function.

| Parameter | Meaning |
| --- | --- |
| `mtxidx` | index to the matrix array to load |
| `pnidx` | [Position-normal matrix index](gx-constants.md#position-normal-matrix-index) to load into |

### GX_LoadTexMtxImm

**Changed from libogc**

```c
void GX_LoadTexMtxImm(const Mtx mt, u32 texidx, u8 type);
```

In libogc:

```c
void GX_LoadTexMtxImm(Mtx mt, u32 texidx, u8 type);
```

Loads a texture matrix *mt* into the matrix memory at location *texidx*.

The matrix loaded can be either a 2x4 or 3x4 matrix as indicated by *type*. You can use the loaded matrix to transform texture coordinates, or to generate texture coordinates from position or normal vectors. Such generated texture coordinates are used for projected textures, reflection mapping, etc. See [`GX_SetTexCoordGen()`](#gx_settexcoordgen) for more details.

Texture matrices can be either 2x4 or 3x4. `GX_MTX_2x4` matrices can be used for simple translations and/or rotations of texture coordinates. `GX_MTX_3x4` matrices are used when projection is required.

> [!NOTE]
> The default matrix memory configuration allows for ten (3x4 or 2x4) texture matrices, and a 3x4 identity matrix. The `GX_IDENTITY` matrix is preloaded by [`GX_Init()`](#gx_init).

> [!NOTE]
> This function allows one to load post-transform texture matrices as well. Specifying a texidx in the range of [Post-transform texture matrix index](gx-constants.md#post-transform-texture-matrix-index) will load a post-transform texture matrix instead of a regular, first-pass texture matrix. Note that post-transform matrices are always 3x4. Refer to [`GX_SetTexCoordGen2()`](#gx_settexcoordgen2) for information about how to use post-transform texture matrices.

| Parameter | Meaning |
| --- | --- |
| `mt` | the matrix to load |
| `texidx` | [Texture matrix index](gx-constants.md#texture-matrix-index) |
| `type` | [Matrix type](gx-constants.md#matrix-type) |

### GX_LoadTexMtxIdx

```c
void GX_LoadTexMtxIdx(u16 mtxidx, u32 texidx, u8 type);
```

Loads a texture matrix at index *mtxidx* from the array in main memory.

The array is set by [`GX_SetArray()`](#gx_setarray), and the matrix is loaded into matrix memory at location *texid*. The loaded matrix can be either 2x4 or 3x4 as indicated by *type*. This matrix can be used to generate texture coordinates from positions, normals, and input texture coordinates (see [`GX_SetTexCoordGen()`](#gx_settexcoordgen)). The matrix is loaded through the vertex cache. The size of the matrix to load is indicated by its *type*. Texture matrices can be either 2x4 or 3x4. `GX_MTX_2x4` matrices can be used for simple translations and/or rotations of texture coordinates; `GX_MTX_3x4` matrices are used when projection is required.

> [!NOTE]
> The matrix is loaded directly from main memory into the matrix memory through the vertex cache, so it is incoherent with the CPU's cache. It is the application's responsibility to flush any matrix data from the CPU cache (see [`DCStoreRange()`](cache.md#dcstorerange)) before calling this function.

> [!NOTE]
> This function allows one to load post-transform texture matrices as well. Specifying a *texidx* in the range of [Post-transform texture matrix index](gx-constants.md#post-transform-texture-matrix-index) will load a post-transform texture matrix instead of a regular, first-pass texture matrix. Note that post-transform matrices are always 3x4. Refer to [`GX_SetTexCoordGen2()`](#gx_settexcoordgen2) for information about how to use post-transform texture matrices.

| Parameter | Meaning |
| --- | --- |
| `mtxidx` | index to the matrix array to load |
| `texidx` | [Texture matrix index](gx-constants.md#texture-matrix-index) |
| `type` | [Matrix type](gx-constants.md#matrix-type) |

### GX_SetCurrentMtx

```c
void GX_SetCurrentMtx(u32 mtx);
```

Selects a specific matrix to use for transformations.

The matrix *mtx* specified will be used to select the current modelview transform matrix and normal transform matrix, as long as a matrix index is not present in the vertex data (see [`GX_SetVtxDesc()`](#gx_setvtxdesc)). If the current vertex descriptor enables `GX_VA_PNMTXIDX`, the matrix *mtx* specified by this function will be overwritten when the vertices are drawn.

| Parameter | Meaning |
| --- | --- |
| `mtx` | [Position-normal matrix index](gx-constants.md#position-normal-matrix-index) |

### GX_SetTevOp

```c
void GX_SetTevOp(u8 tevstage, u8 mode);
```

Simplified function to set various TEV parameters for this *tevstage* based on a predefined combiner *mode*.

This is a convenience function designed to make initial programming of the Texture Environment unit (TEV) easier. This function calls [`GX_SetTevColorIn()`](#gx_settevcolorin), [`GX_SetTevColorOp()`](#gx_settevcolorop), [`GX_SetTevAlphaIn()`](#gx_settevalphain) and [`GX_SetTevAlphaOp()`](#gx_settevalphaop) with predefined arguments to implement familiar texture combining functions.

> [!NOTE]
> To enable a consecutive set of TEV stages, you must call [`GX_SetNumTevStages()`](#gx_setnumtevstages).

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage). |
| `mode` | [TEV combiner operation](gx-constants.md#tev-combiner-operation) |

### GX_SetTevColor

```c
void GX_SetTevColor(u8 tev_regid, GXColor color);
```

Used to set one of the primary color registers in the TEV unit.

These registers are available to all TEV stages. At least one of these registers is used to pass the output of one TEV stage to the next in a multi-texture configuration. The application is responsible for allocating these registers so that no collisions in usage occur.

> [!NOTE]
> This function can only set unsigned 8-bit colors. To set signed, 10-bit colors use [`GX_SetTevColorS10()`](#gx_settevcolors10).

| Parameter | Meaning |
| --- | --- |
| `tev_regid` | [TEV color/output register](gx-constants.md#tev-coloroutput-register). Only GX_TEVREG0, GX_TEVREG1 and GX_TEVREG2 are supported. |
| `color` | Constant color value. |

### GX_SetTevColorS10

```c
void GX_SetTevColorS10(u8 tev_regid, GXColorS10 color);
```

Used to set one of the constant color registers in the TEV unit.

These registers are available to all TEV stages. At least one of these registers is used to pass the output of one TEV stage to the next in a multi-texture configuration. The application is responsible for allocating these registers so that no collisions in usage occur.

> [!NOTE]
> This function enables the color components to be signed 10-bit numbers. To set 8-bit unsigned colors (the common case), use [`GX_SetTevColor()`](#gx_settevcolor).

| Parameter | Meaning |
| --- | --- |
| `tev_regid` | [TEV color/output register](gx-constants.md#tev-coloroutput-register). Only GX_TEVREG0, GX_TEVREG1 and GX_TEVREG2 are supported. |
| `color` | Constant color value in S10 format. |

### GX_SetTevColorIn

```c
void GX_SetTevColorIn(u8 tevstage, u8 a, u8 b, u8 c, u8 d);
```

Sets the color input sources for one *tevstage* of the Texture Environment (TEV) color combiner.

This includes constant (register) colors and alphas, texture color/alpha, rasterized color/alpha (the result of per-vertex lighting), and a few useful constants.

> [!NOTE]
> The input controls are independent for each TEV stage.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) |
| `a` | [TEV color combiner input](gx-constants.md#tev-color-combiner-input) |
| `b` | [TEV color combiner input](gx-constants.md#tev-color-combiner-input) |
| `c` | [TEV color combiner input](gx-constants.md#tev-color-combiner-input) |
| `d` | [TEV color combiner input](gx-constants.md#tev-color-combiner-input) |

### GX_SetTevAlphaIn

```c
void GX_SetTevAlphaIn(u8 tevstage, u8 a, u8 b, u8 c, u8 d);
```

Sets the alpha input sources for one *tevstage* of the Texture Environment (TEV) alpha combiner.

There are fewer alpha inputs than color inputs, and there are no color channels available in the alpha combiner.

> [!NOTE]
> The input controls are independent for each TEV stage.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) |
| `a` | [TEV alpha combiner input](gx-constants.md#tev-alpha-combiner-input) |
| `b` | [TEV alpha combiner input](gx-constants.md#tev-alpha-combiner-input) |
| `c` | [TEV alpha combiner input](gx-constants.md#tev-alpha-combiner-input) |
| `d` | [TEV alpha combiner input](gx-constants.md#tev-alpha-combiner-input) |

### GX_SetTevColorOp

```c
void GX_SetTevColorOp(
    u8 tevstage,
    u8 tevop,
    u8 tevbias,
    u8 tevscale,
    u8 clamp,
    u8 tevregid
);
```

Sets the *tevop*, *tevbias*, *tevscale* and *clamp-mode* operation for the color combiner for this *tevstage* of the TEV unit.

This function also specifies the register, *tevregid*, that will contain the result of the color combiner function. The color combiner function is:

*tevregid* = (d (*tevop*) ((1.0 - c)\*a + c\*b) + *tevbias*) \* *tevscale*;

The input sources a,b,c and d are set using [`GX_SetTevColorIn()`](#gx_settevcolorin).

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage). |
| `tevop` | [TEV combiner operator](gx-constants.md#tev-combiner-operator) |
| `tevbias` | [TEV bias value](gx-constants.md#tev-bias-value). |
| `tevscale` | [TEV scale value](gx-constants.md#tev-scale-value). |
| `clamp` | Clamp results when `GX_TRUE`. |
| `tevregid` | [TEV color/output register](gx-constants.md#tev-coloroutput-register) |

### GX_SetTevAlphaOp

```c
void GX_SetTevAlphaOp(
    u8 tevstage,
    u8 tevop,
    u8 tevbias,
    u8 tevscale,
    u8 clamp,
    u8 tevregid
);
```

Sets the *tevop*, *tevbias*, *tevscale* and *clamp-mode* operation for the alpha combiner for this *tevstage* of the TEV unit.

This function also specifies the register, *tevregid*, that will contain the result of the alpha combiner function. The alpha combiner function is:

*tevregid* = (d (*tevop*) ((1.0 - c)\*a + c\*b) + *tevbias*) \* *tevscale*;

The input sources a,b,c and d are set using [`GX_SetTevAlphaIn()`](#gx_settevalphain).

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage). |
| `tevop` | [TEV combiner operator](gx-constants.md#tev-combiner-operator) |
| `tevbias` | [TEV bias value](gx-constants.md#tev-bias-value). |
| `tevscale` | [TEV scale value](gx-constants.md#tev-scale-value). |
| `clamp` | Clamp results when `GX_TRUE`. |
| `tevregid` | [TEV color/output register](gx-constants.md#tev-coloroutput-register) |

### GX_SetNumTexGens

```c
void GX_SetNumTexGens(u32 nr);
```

Sets the number of texture coordinates that are generated and available for use in the Texture Environment TEV stages.

Texture coordinates are generated from input data as described by [`GX_SetTexCoordGen()`](#gx_settexcoordgen). The generated texture coordinates are linked to specific textures and specific TEV stages using [`GX_SetTevOrder()`](#gx_settevorder).

> [!NOTE]
> A consecutive number of texture coordinates may be generated, starting at `GX_TEXCOORD0`. A maximum of 8 texture coordinates may be generated. If *nr* is set to 0, no texture coordinates will be generated. In this case, at least one color channel must be output (see [`GX_SetNumChans()`](#gx_setnumchans)).

| Parameter | Meaning |
| --- | --- |
| `nr` | number of tex coords to generate, between 0 and 8 inclusive |

### GX_SetTexCoordGen

```c
void GX_SetTexCoordGen(u16 texcoord, u32 tgen_typ, u32 tgen_src, u32 mtxsrc);
```

Specifies how texture coordinates are generated.

Output texture coordinates are usually the result of some transform of an input attribute; either position, normal, or texture coordinate. You can also generate texture coordinates from the output color channel of the per-vertex lighting calculations. In C-language syntax the texture coordinate generation function would look like this:

*texcoord* = *tgen_typ*(*tgen_src*, *mtxsrc*);

The current vertex descriptor as set by [`GX_SetVtxDesc()`](#gx_setvtxdesc) only describes the data input to the graphics processor. Using this function, you can create new output texture coordinates from the input data. The texcoord parameter is used to give the output texture coordinate a name. This texture coordinate can be bound to a texture using [`GX_SetTevOrder()`](#gx_settevorder). [`GX_SetNumTexGens()`](#gx_setnumtexgens) specifies a consecutive number of texture coordinates, starting at `GX_TEXCOORD0`, that are available to [`GX_SetTevOrder()`](#gx_settevorder).

[Texture matrix index](gx-constants.md#texture-matrix-index) defines a default set of texture matrix names that can be supplied as mtxsrc. The matrix names are actually row addresses (4 floats per row) in the matrix memory that indicate the first row of a loaded matrix. The user may define another memory map of matrix memory to suit their needs. Keep in mind, however, that modelview matrices (see [`GX_LoadPosMtxImm()`](#gx_loadposmtximm) and [Position-normal matrix index](gx-constants.md#position-normal-matrix-index)) and texture matrices share matrix memory.

> [!NOTE]
> Input texture coordinates must always go through the texture coordinate generation hardware. [`GX_Init()`](#gx_init) initializes the hardware (by calling this function) so that all texture coordinates are transformed by the `GX_IDENTITY` matrix in order to appear as if input coordinates are passed unchanged through to the texture hardware.

There are 8 output texture coordinates that can be referenced in any of the 16 TEV stages. There are a maximum of 8 input texture coordinates.

| Parameter | Meaning |
| --- | --- |
| `texcoord` | [texture coordinate slot](gx-constants.md#texture-coordinate-slot) |
| `tgen_typ` | [Texture coordinate generation type](gx-constants.md#texture-coordinate-generation-type) |
| `tgen_src` | [Texture coordinate source](gx-constants.md#texture-coordinate-source) |
| `mtxsrc` | [Texture matrix index](gx-constants.md#texture-matrix-index) |

### GX_SetTexCoordGen2

```c
void GX_SetTexCoordGen2(
    u16 texcoord,
    u32 tgen_typ,
    u32 tgen_src,
    u32 mtxsrc,
    u32 normalize,
    u32 postmtx
);
```

An extension of [`GX_SetTexCoordGen()`](#gx_settexcoordgen). It allows one to specify additional texgen options.

The first four arguments are identical to those for [`GX_SetTexCoordGen()`](#gx_settexcoordgen) and function in the same way. All requirements for the first four arguments are the same as they are for that function as well. The new options only apply for "ordinary" texgens, where the texgen type is `GX_TG_MTX2x4` or `GX_TG_MTX3x4`. They do not work for light-based texgens or emboss texgens.

The *normalize* argument allows the computed texcoord to be normalized after the multiplication by *mtxsrc* (the first-pass transformation). After the optional normalization step, the texcoord is then multiplied by the 3x4 matrix *postmtx*. This matrix is refered to as the post-transform matrix.

The result of this step is the texture coordinate that is used to look up the texture.

> [!NOTE]
> The post-transform matrices are separate from the first pass matrices. They are stored in a separate memory area in the same format as the first pass matrices, except that all matrices have three rows.

> [!NOTE]
> When a vertex contains only position and one texture coordinate and the texgen type is `GX_TG_MTX2x4`, there are certain limitations. In this special performance case, normalization is not performed (even if specified).

| Parameter | Meaning |
| --- | --- |
| `texcoord` | [texture coordinate slot](gx-constants.md#texture-coordinate-slot) |
| `tgen_typ` | [Texture coordinate generation type](gx-constants.md#texture-coordinate-generation-type) |
| `tgen_src` | [Texture coordinate source](gx-constants.md#texture-coordinate-source) |
| `mtxsrc` | [Texture matrix index](gx-constants.md#texture-matrix-index) |
| `normalize` | if `GX_TRUE`, normalize tex coord after first-pass transform. Only used with `GX_TG_MTX*`. |
| `postmtx` | [Post-transform texture matrix index](gx-constants.md#post-transform-texture-matrix-index) |

### GX_SetZTexture

```c
void GX_SetZTexture(u8 op, u8 fmt, u32 bias);
```

Controls Z texture operations.

Z textures can be used to implement image-based rendering algorithms. A composite image consisting of color and depth image planes can be merged into the Embedded Frame Buffer (EFB).

Normally, the Z for a quad (2x2) of pixels is computed as a reference Z and two slopes. Once Z texturing is enabled, the Z is computed by adding a Z texel to the reference Z (*op* = `GX_ZT_ADD`) or by replacing the reference Z with the Z texel value (*op* = `GX_ZT_REPLACE`).

Z textures are always the output from the last active Texture Environment (TEV) stage (see [`GX_SetNumTevStages()`](#gx_setnumtevstages)) when enabled. When Z texturing is enabled, the texture color of the last TEV stage is not available, but all other color inputs and operations are available. The pixel color is always output from the last active TEV stage. You cannot use the TEV to operate on the Z texture, it is fed directly into the Z texture logic.

Z texel formats can be unsigned 8-bit (`GX_TF_Z8`), 16-bit (`GX_TF_Z16`), or 24-bit (`GX_TF_Z24X8` (32-bit texture)) are used. The Graphics Processor converts the Z-textures to 24-bit values by placing the texel value in the least-significant bits and inserting zero's in the remaining most-significant bits. The 24-bit constant *bias* is added to the Z texture. If the pixel format is GX_PF_RGB565_Z16 the 24-bit result is converted to the current 16-bit Z format before comparing with the EFB's Z.

> [!NOTE]
> The Z-texture calculation is done before the fog range calculation.

> [!NOTE]
> [`GX_Init()`](#gx_init) disables Z texturing.

| Parameter | Meaning |
| --- | --- |
| `op` | [Z Texture operator](gx-constants.md#z-texture-operator) to perform |
| `fmt` | [Z Texture format](gx-constants.md#z-texture-format) to use |
| `bias` | Bias value. Format is 24bit unsigned. |

### GX_SetZMode

```c
void GX_SetZMode(u8 enable, u8 func, u8 update_enable);
```

Sets the Z-buffer compare mode.

The result of the Z compare is used to conditionally write color values to the Embedded Frame Buffer (EFB).

When *enable* is set to `GX_DISABLE`, Z buffering is disabled and the Z buffer is not updated.

The *func* parameter determines the comparison that is performed. In the comparison function, the newly rasterized Z value is on the left while the Z value from the Z buffer is on the right. If the result of the comparison is false, the newly rasterized pixel is discarded.

The parameter *update_enable* determines whether or not the Z buffer is updated with the new Z value after a comparison is performed. This parameter also affects whether the Z buffer is cleared during copy operations (see [`GX_CopyDisp()`](#gx_copydisp) and [`GX_CopyTex()`](#gx_copytex)).

| Parameter | Meaning |
| --- | --- |
| `enable` | Enables comparisons with source and destination Z values if `GX_TRUE`; disables compares otherwise. |
| `func` | [Compare type](gx-constants.md#compare-type) |
| `update_enable` | Enables Z-buffer updates when `GX_TRUE`; otherwise, Z-buffer updates are disabled, but compares may still be enabled. |

### GX_SetZCompLoc

```c
void GX_SetZCompLoc(u8 before_tex);
```

Sets whether Z buffering happens before or after texturing.

Normally, Z buffering should happen before texturing, as this enables better performance by not texturing pixels that are not visible; however, when alpha compare is used, Z buffering must be done after texturing (see [`GX_SetAlphaCompare()`](#gx_setalphacompare)).

| Parameter | Meaning |
| --- | --- |
| `before_tex` | Enables Z-buffering before texturing when set to `GX_TRUE`; otherwise, Z-buffering takes place after texturing. |

### GX_SetLineWidth

```c
void GX_SetLineWidth(u8 width, u8 fmt);
```

Sets the width of line primitives.

The parameter *fmt* is added to the texture coordinate to obtain texture coordinates at the other corners of a wide line. The *fmt* values are added after the texture coordinate generation operation; see [`GX_SetTexCoordGen()`](#gx_settexcoordgen).

| Parameter | Meaning |
| --- | --- |
| `width` | width of the line in 1/16th pixel increments; maximum width is 42.5 px |
| `fmt` | [Texture offset value](gx-constants.md#texture-offset-value) |

### GX_SetPointSize

```c
void GX_SetPointSize(u8 width, u8 fmt);
```

Sets the size of point primitives.

The parameter *fmt* is added to the texture coordinate(s), if any, to obtain texture coordinates at the other corners of a point. The *fmts* are added after the texture coordinate generation operation; see [`GX_SetTexCoordGen()`](#gx_settexcoordgen).

| Parameter | Meaning |
| --- | --- |
| `width` | width of the point in 1/16th pixel increments; maximum width is 42.5 px |
| `fmt` | [Texture offset value](gx-constants.md#texture-offset-value) |

### GX_SetBlendMode

```c
void GX_SetBlendMode(u8 type, u8 src_fact, u8 dst_fact, u8 op);
```

Determines how the source image, generated by the graphics processor, is blended with the Embedded Frame Buffer (EFB).

When *type* is set to `GX_BM_NONE`, the source data is written directly to the EFB. When *type* is set to `GX_BM_BLEND`, the source color and EFB pixels are blended using the following equation:

*dst_pix_clr* = *src_pix_clr* \* *src_fact* + *dst_pix_clr* \* *dst_fact*

The `GX_BL_DSTALPHA` / `GX_BL_INVDSTALPHA` can be used only when the EFB has `GX_PF_RGBA6_Z24` as the pixel format (see [`GX_SetPixelFmt()`](#gx_setpixelfmt)). If the pixel format is `GX_PF_RGBA6_Z24` then the *src_fact* and *dst_fact* are also applied to the alpha channel. To write the alpha channel to the EFB you must call [`GX_SetAlphaUpdate()`](#gx_setalphaupdate).

When type is set to `GX_BM_LOGIC`, the source and EFB pixels are blended using logical bitwise operations. When type is set to `GX_BM_SUBTRACT`, the destination pixel is computed as follows:

*dst_pix_clr* = *dst_pix_clr* - *src_pix_clr \[clamped to zero\]*

Note that *src_fact* and *dst_fact* are not part of this equation.

> [!NOTE]
> Color updates should be enabled by calling [`GX_SetColorUpdate()`](#gx_setcolorupdate).

| Parameter | Meaning |
| --- | --- |
| `type` | [Blending type](gx-constants.md#blending-type) |
| `src_fact` | [Blending control](gx-constants.md#blending-control) |
| `dst_fact` | [Blending control](gx-constants.md#blending-control) |
| `op` | [Logical operation type](gx-constants.md#logical-operation-type) |

### GX_SetCullMode

```c
void GX_SetCullMode(u8 mode);
```

Enables or disables culling of geometry based on its orientation to the viewer.

Primitives in which the vertex order is clockwise to the viewer are considered front-facing.

> [!NOTE]
> [`GX_Init()`](#gx_init) sets this to `GX_CULL_BACK`.

| Parameter | Meaning |
| --- | --- |
| `mode` | [Backface culling mode](gx-constants.md#backface-culling-mode) |

### GX_SetCoPlanar

```c
void GX_SetCoPlanar(u8 enable);
```

Enables or disables coplanar triangle processing.

While coplanar mode is enabled, all subsequent triangles (called decal triangles) will have the same Z coefficients as the reference plane. Coplanar mode should be enabled immediately after a reference triangle is drawn.

> [!NOTE]
> The reference triangle can be culled using `GX_SetCullMode(GX_CULL_ALL)` to create an invisible reference plane; however, the reference triangle must not be completely out of view, i.e. trivially rejected by clipping.

> [!NOTE]
> [`GX_Init()`](#gx_init) disables coplanar mode.

| Parameter | Meaning |
| --- | --- |
| `enable` | when `GX_ENABLE`, coplanar mode is enabled; `GX_DISABLE` disables this mode |

### GX_EnableTexOffsets

```c
void GX_EnableTexOffsets(u8 coord, u8 line_enable, u8 point_enable);
```

Enables a special texture offset feature for points and lines.

When a point's size is defined using [`GX_SetPointSize()`](#gx_setpointsize) or a line's width is described using [`GX_SetLineWidth()`](#gx_setlinewidth), you can also specify a second parameter. The parameter *fmt* is added to the texture coordinate(s), if any, to obtain texture coordinates at the other corners of a point or line. The *fmts* are added after the texture coordinate generation operation; see [`GX_SetTexCoordGen()`](#gx_settexcoordgen). This function enables this operation for a particular texture coordinate. Offset operations for points and lines are enabled separately. If the enables are false, the same texture coordinate is used for every vertex of the line or point.

| Parameter | Meaning |
| --- | --- |
| `coord` | [texture coordinate slot](gx-constants.md#texture-coordinate-slot) |
| `line_enable` | enable or disable tex offset calculation for lines |
| `point_enable` | enable or disable tex offset calculation for points |

### GX_SetClipMode

```c
void GX_SetClipMode(u8 mode);
```

Enables or disables clipping of geometry.

This may help performance issues that occur when objects are far-clipped; however, any near-clipped objects will be rendered incorrectly.

> [!NOTE]
> [`GX_Init()`](#gx_init) sets this to `GX_CLIP_ENABLE`.

| Parameter | Meaning |
| --- | --- |
| `mode` | [Clipping mode](gx-constants.md#clipping-mode) |

### GX_SetScissor

```c
void GX_SetScissor(u32 xOrigin, u32 yOrigin, u32 wd, u32 ht);
```

Sets the scissor rectangle.

The scissor rectangle specifies an area of the screen outside of which all primitives are culled. This function sets the scissor rectangle in screen coordinates. The screen origin (*xOrigin=0*, *yOrigin=0*) is at the top left corner of the display.

The values may be within the range of 0 - 2047 inclusive. Using values that extend beyond the EFB size is allowable since the scissor box may be repositioned within the EFB using [`GX_SetScissorBoxOffset()`](#gx_setscissorboxoffset).

> [!NOTE]
> By default, the scissor rectangle is set to match the viewport rectangle. [`GX_Init()`](#gx_init) initializes the scissor rectangle to match the viewport given the current render mode.

| Parameter | Meaning |
| --- | --- |
| `xOrigin` | left-most coord in screen coordinates |
| `yOrigin` | top-most coord in screen coordinates |
| `wd` | width of the scissorbox in screen coordinates |
| `ht` | height of the scissorbox in screen coordinates |

### GX_GetScissor

**New in libogc2**

```c
void GX_GetScissor(u32 *xOrigin, u32 *yOrigin, u32 *wd, u32 *ht);
```

This function returns the scissor box in the current screen coordinates.

| Parameter | Meaning |
| --- | --- |
| `xOrigin` | *Written to.* Returns the left-most coordinate of the scissor box in screen coordinates |
| `yOrigin` | *Written to.* Returns the top-most coordinate of the scissor box in screen coordinates |
| `wd` | *Written to.* Returns the width of the scissor box width in screen coordinates |
| `ht` | *Written to.* Returns the height of the scissor box in screen coordinates |

### GX_SetScissorBoxOffset

```c
void GX_SetScissorBoxOffset(s32 xoffset, s32 yoffset);
```

Repositions the scissorbox rectangle within the Embedded Frame Buffer (EFB) memory space.

The offsets are subtracted from the screen coordinates to determine the actual EFB coordinates where the pixels are stored. Thus with positive offsets, the scissor box may be shifted left and/or up; and with negative offsets, the scissor box may be shifted right and/or down.

The intended use for this command is to make it easy to do two-pass antialiased rendering. To draw the top half of the screen, the scissor box is set to the top and the offset set to zero. To draw the bottom half, the scissor box is set to the bottom, and the offset is set to shift the scissor box back up to the top.

Another use for the offset is to displace how an image is rendered with respect to the dither matrix. Since the dither matrix is 4x4, a *yoffset* of -2 shifts the image down by 2 lines with respect to the matrix. This can be useful for field-rendering mode.

> [!NOTE]
> Achieving an offset of an odd number of lines is possible, but more difficult than just changing the scissor box: one must render and copy 2 additional lines, then skip one by adjusting the argument of VIDEO_SetNextFrameBuffer().

> [!NOTE]
> [`GX_Init()`](#gx_init) initializes the scissor box offset to zero. Since the GP works on 2x2 regions of pixels, only even offsets are allowed.

| Parameter | Meaning |
| --- | --- |
| `xoffset` | number of pixels to shift the scissorbox left, between -342 - 382 inclusive; must be even |
| `yoffset` | number of pixels to shift the scissorbox up, between -342 - 494 inclusive; must be even |

### GX_SetNumChans

```c
void GX_SetNumChans(u8 num);
```

Sets the number of color channels that are output to the TEV stages.

Color channels are the mechanism used to compute per-vertex lighting effects. Color channels are controlled using [`GX_SetChanCtrl()`](#gx_setchanctrl). Color channels are linked to specific TEV stages using [`GX_SetTevOrder()`](#gx_settevorder).

This function basically defines the number of per-vertex colors that get rasterized. If *num* is set to 0, then at least one texture coordinate must be generated (see [`GX_SetNumTexGens()`](#gx_setnumtexgens)). If *num* is set to 1, then channel `GX_COLOR0A0` will be rasterized. If *num* is set to 2 (the maximum value), then `GX_COLOR0A0` and `GX_COLOR1A1` will be rasterized.

| Parameter | Meaning |
| --- | --- |
| `num` | number of color channels to rasterize; number must be 0, 1 or 2 |

### GX_SetTevOrder

```c
void GX_SetTevOrder(u8 tevstage, u8 texcoord, u32 texmap, u8 color);
```

Specifies the texture and rasterized color that will be available as inputs to this TEV *tevstage*.

The texture coordinate *texcoord* is generated from input attributes using the [`GX_SetTexCoordGen()`](#gx_settexcoordgen) function and is used to look up the texture map, previously loaded by [`GX_LoadTexObj()`](#gx_loadtexobj). The *color* to rasterize for this *tevstage* is also specified. The color is the result of per-vertex lighting which is controlled by [`GX_SetChanCtrl()`](#gx_setchanctrl).

This function will scale the normalized texture coordinates produced by [`GX_SetTexCoordGen()`](#gx_settexcoordgen) according to the size of the texture map in the function call. For this reason, texture coordinates can only be broadcast to multiple texture maps if and only if the maps are the same size. In some cases, you may want to generate a texture coordinate having a certain scale, but disable the texture lookup (this comes up when generating texture coordinates for indirect bump mapping). To accomplish this, use the `GX_TEXMAP_DISABLE` flag:

```c
GX_SetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD0, GX_TEXMAP3 | GX_TEXMAP_DISABLE, GX_COLORNULL); 
```

This will scale `GX_TEXCOORD0` using `GX_TEXMAP3` but disable the lookup of `GX_TEXMAP3`.

> [!NOTE]
> This function does not enable the TEV stage. To enable a consecutive number of TEV stages, starting at stage `GX_TEVSTAGE0`, use [`GX_SetNumTevStages()`](#gx_setnumtevstages).

> [!NOTE]
> The operation of each TEV stage is independent. The color operations are controlled by [`GX_SetTevColorIn()`](#gx_settevcolorin) and [`GX_SetTevColorOp()`](#gx_settevcolorop). The alpha operations are controlled by [`GX_SetTevAlphaIn()`](#gx_settevalphain) and [`GX_SetTevAlphaOp()`](#gx_settevalphaop).

> [!NOTE]
> The number of texture coordinates available for all the active TEV stages is set using [`GX_SetNumTexGens()`](#gx_setnumtexgens). The number of color channels available for all the active TEV stages is set using [`GX_SetNumChans()`](#gx_setnumchans). Active TEV stages should not reference more texture coordinates or colors than are being generated.

> [!NOTE]
> There are some special settings for the *color* argument. If you specify `GX_COLORZERO`, you always get zero as rasterized color. If you specify `GX_ALPHA_BUMP` or `GX_ALPHA_BUMPN`, you can use "Bump alpha" component from indirect texture unit as rasterized color input (see [`GX_SetTevIndirect()`](#gx_settevindirect) for details about how to configure bump alpha). Since bump alpha contains only 5-bit data, `GX_ALPHA_BUMP` shifts them to higher bits, which makes the value range 0-248. Meanwhile `GX_ALPHA_BUMPN` performs normalization and you can get the value range 0-255.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) |
| `texcoord` | [texture coordinate slot](gx-constants.md#texture-coordinate-slot) |
| `texmap` | [texture map slot](gx-constants.md#texture-map-slot) |
| `color` | [Color channel ID](gx-constants.md#color-channel-id) |

### GX_SetNumTevStages

```c
void GX_SetNumTevStages(u8 num);
```

Enables a *consecutive* number of TEV stages.

The output pixel color (before fogging and blending) is the result from the last stage. The last TEV stage must write to register `GX_TEVPREV`; see [`GX_SetTevColorOp()`](#gx_settevcolorop) and [`GX_SetTevAlphaOp()`](#gx_settevalphaop). At least one TEV stage must be enabled. If a Z-texture is enabled, the Z texture must be looked up on the last stage; see [`GX_SetZTexture()`](#gx_setztexture).

> [!NOTE]
> The association of lighting colors, texture coordinates, and texture maps with a TEV stage is set using GX)SetTevOrder(). The number of texture coordinates available is set using [`GX_SetNumTexGens()`](#gx_setnumtexgens). The number of color channels available is set using [`GX_SetNumChans()`](#gx_setnumchans).

> [!NOTE]
> [`GX_Init()`](#gx_init) will set *num* to 1.

| Parameter | Meaning |
| --- | --- |
| `num` | number of active TEV stages, between 1 and 16 inclusive |

### GX_SetAlphaCompare

```c
void GX_SetAlphaCompare(u8 comp0, u8 ref0, u8 aop, u8 comp1, u8 ref1);
```

Sets the parameters for the alpha compare function which uses the alpha output from the last active TEV stage.

The alpha compare operation is:

*alpha_pass* = (*alpha_src* (*comp0*) *ref0*) (*op*) (*alpha_src* (*comp1*) *ref1*)

where *alpha_src* is the alpha from the last active TEV stage. As an example, you can implement these equations:

*alpha_pass* = (*alpha_src* \> *ref0*) **AND** (*alpha_src* \< *ref1*)

or

*alpha_pass* = (*alpha_src* \> *ref0*) **OR** (*alpha_src* \< *ref1*)

> [!NOTE]
> The output alpha can be used in the blending equation (see [`GX_SetBlendMode()`](#gx_setblendmode)) to control how source and destination (frame buffer) pixels are combined.

> [!NOTE]
> The Z compare can occur either before or after texturing (see [`GX_SetZCompLoc()`](#gx_setzcomploc)). In the case where Z compare occurs before texturing, the Z is written based only on the Z test. The color is written if both the Z test and alpha test pass. When Z compare occurs *after* texturing, the color and Z are written if both the Z test and alpha test pass. When using texture to make cutout shapes (like billboard trees) that need to be correctly Z buffered, you should configure the pipeline to Z buffer after texturing.

> [!NOTE]
> The number of active TEV stages is specified using [`GX_SetNumTevStages()`](#gx_setnumtevstages).

| Parameter | Meaning |
| --- | --- |
| `comp0` | [Compare type](gx-constants.md#compare-type) subfunction 0 |
| `ref0` | reference val for subfunction 0 |
| `aop` | [Alpha combine control](gx-constants.md#alpha-combine-control) for combining subfunctions 0 and 1; must not be `GX_MAX_ALPHAOP` |
| `comp1` | [Compare type](gx-constants.md#compare-type) subfunction 1 |
| `ref1` | reference val for subfunction 1 |

### GX_SetTevKColor

```c
void GX_SetTevKColor(u8 sel, GXColor col);
```

Sets one of the "konstant" color registers in the TEV unit.

These registers are available to all TEV stages. They are constant in the sense that they cannot be written to be the TEV itself.

| Parameter | Meaning |
| --- | --- |
| `sel` | [TEV constant color register](gx-constants.md#tev-constant-color-register) |
| `col` | constant color value |

### GX_SetTevKColorSel

```c
void GX_SetTevKColorSel(u8 tevstage, u8 sel);
```

Selects a "konstant" color input to be used in a given TEV stage.

The constant color input is used only if `GX_CC_KONST` is selected for an input for that TEV stage. Only one constant color selection is available for a given TEV stage, though it may be used for more than one input.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) |
| `sel` | [TEV constant color selection](gx-constants.md#tev-constant-color-selection) |

### GX_SetTevKAlphaSel

```c
void GX_SetTevKAlphaSel(u8 tevstage, u8 sel);
```

Selects a "konstant" alpha input to be used in a given TEV stage.

The constant alpha input is used only if `GX_CA_KONST` is selected for an input for that TEV stage. Only one constant alpha selection is available for a given TEV stage, though it may be used for more than one input.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) |
| `sel` | [TEV constant alpha selection](gx-constants.md#tev-constant-alpha-selection) |

### GX_SetTevKColorS10

```c
void GX_SetTevKColorS10(u8 sel, GXColorS10 col);
```

Used to set one of the constant color registers in the Texture Environment (TEV) unit.

These registers are available to all TEV stages. At least one of these registers is used to pass the output of one TEV stage to the next in a multi-texture configuration.

> [!NOTE]
> The application is responsible for allocating these registers so that no collisions in usage occur.

> [!NOTE]
> This function takes 10-bit signed values as color values; use [`GX_SetTevKColor()`](#gx_settevkcolor) to give 8-bit values.

| Parameter | Meaning |
| --- | --- |
| `sel` | [TEV constant color register](gx-constants.md#tev-constant-color-register) |
| `col` | constant color value |

### GX_SetTevSwapMode

```c
void GX_SetTevSwapMode(u8 tevstage, u8 ras_sel, u8 tex_sel);
```

Selects a set of swap modes for the rasterized color and texture color for a given TEV stage.

This allows the color components of these inputs to be rearranged or duplicated.

> [!NOTE]
> There are four different swap mode table entries, and each entry in the table specifies how the RGBA inputs map to the RGBA outputs.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) |
| `ras_sel` | selects a swap mode for the rasterized color input. |
| `tex_sel` | selects a swap mode for the texture color input. |

### GX_SetTevSwapModeTable

```c
void GX_SetTevSwapModeTable(u8 swapid, u8 r, u8 g, u8 b, u8 a);
```

Sets up the TEV color swap table.

The swap table allows the rasterized color and texture color to be swapped component-wise. An entry in the table specifies how the input color components map to the output color components.

| Parameter | Meaning |
| --- | --- |
| `swapid` | [TEV color swap table entry](gx-constants.md#tev-color-swap-table-entry) |
| `r` | input color component that should be mapped to the red output component. |
| `g` | input color component that should be mapped to the green output component. |
| `b` | input color component that should be mapped to the blue output component. |
| `a` | input color component that should be mapped to the alpha output component. |

### GX_SetTevIndirect

```c
void GX_SetTevIndirect(
    u8 tevstage,
    u8 indtexid,
    u8 format,
    u8 bias,
    u8 mtxid,
    u8 wrap_s,
    u8 wrap_t,
    u8 addprev,
    u8 utclod,
    u8 a
);
```

Controls how the results from an indirect lookup will be used to modify a given regular TEV stage lookup.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) being affected |
| `indtexid` | [Indirect texture stage](gx-constants.md#indirect-texture-stage) results to use with this TEV stage |
| `format` | [Indirect texture format](gx-constants.md#indirect-texture-format), i.e. how many bits to extract from the indirect result color to use in indirect offsets and the indirect "bump" alpha |
| `bias` | [Indirect texture bias select](gx-constants.md#indirect-texture-bias-select) to be applied to each component of the indirect offset |
| `mtxid` | which [Indirect texture matrix](gx-constants.md#indirect-texture-matrix) and scale value to multiply the offsets with |
| `wrap_s` | [Indirect texture wrap value](gx-constants.md#indirect-texture-wrap-value) to use with the S component of the regular texture coordinate |
| `wrap_t` | [Indirect texture wrap value](gx-constants.md#indirect-texture-wrap-value) to use with the T component of the regular texture coordinate |
| `addprev` | whether the tex coords results from the previous TEV stage should be added in |
| `utclod` | whether to the unmodified (`GX_TRUE`) or modified (`GX_FALSE`) tex coords for mipmap LOD computation |
| `a` | which offset component will supply the [Indirect texture bump alpha select](gx-constants.md#indirect-texture-bump-alpha-select), if any |

### GX_SetTevDirect

```c
void GX_SetTevDirect(u8 tevstage);
```

Used to turn off all indirect texture processing for the specified regular TEV stage.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | the [TEV stage](gx-constants.md#tev-stage) to change |

### GX_SetNumIndStages

```c
void GX_SetNumIndStages(u8 nstages);
```

Used to set how many indirect lookups will take place.

The results from these indirect lookups may then be used to alter the lookups for any number of regular TEV stages.

| Parameter | Meaning |
| --- | --- |
| `nstages` | number of indirect lookup stages |

### GX_SetIndTexOrder

```c
void GX_SetIndTexOrder(u8 indtexstage, u8 texcoord, u8 texmap);
```

Used to specify the *texcoord* and *texmap* to used with a given indirect lookup.

| Parameter | Meaning |
| --- | --- |
| `indtexstage` | [Indirect texture stage](gx-constants.md#indirect-texture-stage) being affected |
| `texcoord` | [texture coordinate slot](gx-constants.md#texture-coordinate-slot) to be used for this stage |
| `texmap` | [texture map slot](gx-constants.md#texture-map-slot) to be used for this stage |

### GX_SetIndTexCoordScale

```c
void GX_SetIndTexCoordScale(u8 indtexid, u8 scale_s, u8 scale_t);
```

Allows the sharing of a texcoord between an indirect stage and a regular TEV stage.

It allows the texture coordinates to be scaled down for use with an indirect map that is smaller than the corresponding regular map.

| Parameter | Meaning |
| --- | --- |
| `indtexid` | [Indirect texture stage](gx-constants.md#indirect-texture-stage) being affected |
| `scale_s` | [Indirect texture scale](gx-constants.md#indirect-texture-scale) factor for the S coord |
| `scale_t` | [Indirect texture scale](gx-constants.md#indirect-texture-scale) factor for the T coord |

### GX_SetFog

```c
void GX_SetFog(
    u8 type,
    f32 startz,
    f32 endz,
    f32 nearz,
    f32 farz,
    GXColor col
);
```

Enables fog.

Using *type*, the programmer may select one of several functions to control the fog density as a function of range to a quad (2x2 pixels). Range is cosine corrected Z in the x-z plane (eye coordinates), but is not corrected in the y direction (see [`GX_SetFogRangeAdj()`](#gx_setfograngeadj)). The parameters *startz* and *endz* allow further control over the fog behavior. The parameters *nearz* and *farz* should be set consistent with the projection matrix parameters. Note that these parameters are defined in eye-space. The fog color, in RGBX format (i.e. the alpha component is ignored), is set using the *col* parameter. This will be the color of the pixel when fully fogged.

> [!NOTE]
> [`GX_Init()`](#gx_init) turns fog off by default.

| Parameter | Meaning |
| --- | --- |
| `type` | [Fog equation control](gx-constants.md#fog-equation-control) to use |
| `startz` | minimum Z value at which the fog function is active |
| `endz` | maximum Z value at which the fog function is active |
| `nearz` | near plane (which should match the projection matrix parameters) |
| `farz` | far plane (which should match the projection matrix parameters) |
| `col` | fog color; alpha component is ignored |

### GX_SetFogRangeAdj

**Changed from libogc**

```c
void GX_SetFogRangeAdj(u8 enable, u16 center, const GXFogAdjTbl *table);
```

In libogc:

```c
void GX_SetFogRangeAdj(u8 enable, u16 center, GXFogAdjTbl *table);
```

Enables or disables horizontal fog-range adjustment.

This adjustment is a factor that is multiplied by the eye-space Z used for fog computation; it is based upon the X position of the pixels being rendered. The Y direction is not compensated. This effectively increases the fog density at the edges of the screen, making for a more realistic fog effect. The adjustment is computed per quad (2x2 pixels), not per-pixel. The center of the viewport is specified using *center*. The range adjustment table is specified using *table*. The range adjust function is mirrored horizontally about the *center*.

> [!NOTE]
> [`GX_Init()`](#gx_init) disables range adjustment.

See also: [`GX_InitFogAdjTable()`](#gx_initfogadjtable)

| Parameter | Meaning |
| --- | --- |
| `enable` | enables adjustment when `GX_ENABLE` is passed; disabled with `GX_DISABLE` |
| `center` | centers the range adjust function; normally corresponds with the center of the viewport |
| `table` | range adjustment parameter table |

### GX_SetFogColor

```c
void GX_SetFogColor(GXColor color);
```

Sets the fog color.

*color* is the color that a pixel will be if fully fogged. Alpha channel is ignored.

| Parameter | Meaning |
| --- | --- |
| `color` | color to set fog to |

### GX_InitFogAdjTable

```c
void GX_InitFogAdjTable(
    GXFogAdjTbl *table,
    u16 width,
    const f32 projmtx[4][4]
);
```

Generates the standard range adjustment table and puts the results into *table*.

This table can be used by [`GX_SetFogRangeAdj()`](#gx_setfograngeadj) to adjust the eye-space Z used for fog based upon the X position of the pixels being rendered. The Y direction is not compensated. This effectively increases the fog density at the edges of the screen, making for a more realistic fog effect. The width of the viewport is specified using *width*. The *projmtx* parameter is the projection matrix that is used to render into the viewport. It must be specified so that the function can compute the X extent of the viewing frustum in eye space.

> [!NOTE]
> You must allocate *table* yourself.

| Parameter | Meaning |
| --- | --- |
| `table` | range adjustment parameter table |
| `width` | width of the viewport |
| `projmtx` | projection matrix used to render into the viewport |

### GX_SetIndTexMatrix

```c
void GX_SetIndTexMatrix(
    u8 indtexmtx,
    const f32 offset_mtx[2][3],
    s8 scale_exp
);
```

Sets one of the three static indirect matrices and the associated scale factor.

The indirect matrix and scale is used to process the results of an indirect lookup in order to produce offsets to use during a regular lookup. The matrix is multiplied by the \[S T U\] offsets that have been extracted (and optionally biased) from the indirect lookup color. In this matrix-vector multiply, the matrix is on the left and the \[S T U\] column vector is on the right.

> [!NOTE]
> The matrix values are stored in the hardware as a sign and 10 fractional bits (two's complement); thus the smallest number that can be stored is -1 and the largest is (1 - 1/1024) or approximately 0.999. Since +1 cannot be stored, you may consider dividing all the matrix values by 2 (thus +1 becomes +0.5) and adding one to the scale value in order to compensate.

| Parameter | Meaning |
| --- | --- |
| `indtexmtx` | [Indirect texture matrix](gx-constants.md#indirect-texture-matrix) that is being affected |
| `offset_mtx` | values to assign to the indirect matrix |
| `scale_exp` | exponent to use for the associated scale factor |

### GX_SetTevIndBumpST

```c
void GX_SetTevIndBumpST(u8 tevstage, u8 indstage, u8 mtx_sel);
```

Sets up an environment-mapped bump-mapped indirect lookup.

The indirect map specifies offsets in (S,T) space. This kind of lookup requires 3 TEV stages to compute. As a result of all this work, a simple 2D bump map is properly oriented to the surface to which it is applied. It is used to alter a normal-based texgen which then looks up an environment map. The environment map may be a simple light map, or else it may be a reflection map of the surrounding scenery.

> [!NOTE]
> When using this function, texture lookup should be disabled for the first two TEV stages. The third stage is where the texture lookup is actually performed. The associated geometry must supply normal/binormal/tangent coordinates at each vertex. Appropriate texgens must supply each of these to the proper stages (binormal to the first, tangent to the second, and normal to the third). Although a static indirect matrix is not used, one must choose a matrix slot and set up the associated scale value to be used with this lookup.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) that is being affected |
| `indstage` | [Indirect texture stage](gx-constants.md#indirect-texture-stage) results to use with this TEV stage |
| `mtx_sel` | which [Indirect texture matrix](gx-constants.md#indirect-texture-matrix) to multiply the offsets with |

### GX_SetTevIndBumpXYZ

```c
void GX_SetTevIndBumpXYZ(u8 tevstage, u8 indstage, u8 mtx_sel);
```

Sets up an environment-mapped bump-mapped indirect lookup.

The indirect map specifies offsets in object (X, Y, Z) space. This kind of lookup requires only one TEV stage to compute; however, the bump map (indirect map) used is geometry-specific. Thus there is a space/computation tradeoff between using this function and using [`GX_SetTevIndBumpST()`](#gx_settevindbumpst).

> [!NOTE]
> The indirect matrix must be loaded with a transformation for normals from object space to texture space (similar to eye space, but possibly with an inverted Y axis). The surface geometry need only provide regular normals at each vertex. A normal-based texgen must be set up for the regular texture coordinate.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) that is being affected |
| `indstage` | [Indirect texture stage](gx-constants.md#indirect-texture-stage) results to use with this TEV stage |
| `mtx_sel` | which [Indirect texture matrix](gx-constants.md#indirect-texture-matrix) to multiply the offsets with |

### GX_SetTevIndWarp

```c
void GX_SetTevIndWarp(
    u8 tevstage,
    u8 indstage,
    u8 signed_offset,
    u8 replace_mode,
    u8 mtx_sel
);
```

Allows an indirect map to warp or distort the texture coordinates used with a regular TEV stage lookup.

The indirect map should have 8-bit offsets, which may be signed or unsigned. "Signed" actually means "biased," and thus if *signed_offset* is `GX_TRUE`, 128 is subtracted from the values looked up from the indirect map. The indirect results can either modify or completely replace the regular texture coordinates. One may use the indirect matrix and scale to modify the indirect offsets.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) that is being affected |
| `indstage` | [Indirect texture stage](gx-constants.md#indirect-texture-stage) results to use with this TEV stage |
| `signed_offset` | whether the 8-bit offsets should be signed/biased (`GX_TRUE`) or unsigned (`GX_FALSE`) |
| `replace_mode` | whether the offsets should replace (`GX_TRUE`) or be added to (`GX_FALSE`) the regular texture coordinates |
| `mtx_sel` | which [Indirect texture matrix](gx-constants.md#indirect-texture-matrix) to multiply the offsets with |

### GX_SetTevIndTile

```c
void GX_SetTevIndTile(
    u8 tevstage,
    u8 indtexid,
    u16 tilesize_x,
    u16 tilesize_y,
    u16 tilespacing_x,
    u16 tilespacing_y,
    u8 indtexfmt,
    u8 indtexmtx,
    u8 bias_sel,
    u8 alpha_sel
);
```

Used to implement tiled texturing using indirect textures.

It will set up the correct values in the given indirect matrix; you only need to specify which matrix slot to use.

> [!NOTE]
> The regular texture map contains only the tile definitions. The actual texture size to be applied to the polygon being drawn is the product of the base tile size and the size of the indirect map. In order to set the proper texture coordinate scale, one must call [`GX_SetTexCoordScaleManually()`](#gx_settexcoordscalemanually). One can also use [`GX_SetIndTexCoordScale()`](#gx_setindtexcoordscale) in order to use the same texcoord for the indirect stage as the regular TEV stage.

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) that is being affected |
| `indtexid` | [Indirect texture stage](gx-constants.md#indirect-texture-stage) results to use with this TEV stage |
| `tilesize_x` | size of the tile in the X dimension |
| `tilesize_y` | size of the tile in the Y dimension |
| `tilespacing_x` | spacing of the tiles (in the tile-definition map) in the X dimension |
| `tilespacing_y` | spacing of the tiles (in the tile-definition map) in the Y dimension |
| `indtexfmt` | [Indirect texture format](gx-constants.md#indirect-texture-format) to use |
| `indtexmtx` | [Indirect texture matrix](gx-constants.md#indirect-texture-matrix) to multiply the offsets with |
| `bias_sel` | [Indirect texture bias select](gx-constants.md#indirect-texture-bias-select) to indicate tile stacking direction for pseudo-3D textures |
| `alpha_sel` | which [Indirect texture bump alpha select](gx-constants.md#indirect-texture-bump-alpha-select) will supply the indirect "bump" alpha, if any (for pseudo-3D textures). |

### GX_SetTevIndRepeat

```c
void GX_SetTevIndRepeat(u8 tevstage);
```

Set a given TEV stage to use the same texture coordinates as were computed in the previous stage.

> [!NOTE]
> This is only useful when the previous stage texture coordinates took more than one stage to compute, as is the case for [`GX_SetTevIndBumpST()`](#gx_settevindbumpst).

| Parameter | Meaning |
| --- | --- |
| `tevstage` | [TEV stage](gx-constants.md#tev-stage) to modify |

### GX_SetColorUpdate

```c
void GX_SetColorUpdate(u8 enable);
```

Enables or disables color-buffer updates when rendering into the Embedded Frame Buffer (EFB).

> [!NOTE]
> This function also affects whether the color buffer is cleared during copies; see [`GX_CopyDisp()`](#gx_copydisp) and [`GX_CopyTex()`](#gx_copytex).

| Parameter | Meaning |
| --- | --- |
| `enable` | enables color-buffer updates with `GX_TRUE` |

### GX_SetAlphaUpdate

```c
void GX_SetAlphaUpdate(u8 enable);
```

Enables or disables alpha-buffer updates of the Embedded Frame Buffer (EFB).

> [!NOTE]
> This function also affects whether the alpha buffer is cleared during copy operations; see [`GX_CopyDisp()`](#gx_copydisp) and [`GX_CopyTex()`](#gx_copytex).

> [!NOTE]
> The only EFB pixel format supporting an alpha buffer is `GX_PF_RGBA6_Z24`; see [`GX_SetPixelFmt()`](#gx_setpixelfmt). The alpha *enable* is ignored for non-alpha pixel formats.

| Parameter | Meaning |
| --- | --- |
| `enable` | enables alpha-buffer updates with `GX_TRUE` |

### GX_SetPixelFmt

```c
void GX_SetPixelFmt(u8 pix_fmt, u8 z_fmt);
```

Sets the format of pixels in the Embedded Frame Buffer (EFB).

There are two non-antialiased *pix_fmts:* `GX_PF_RGB8_Z24` and `GX_PF_RGBA6_Z24`. The stride of the EFB is fixed at 640 pixels. The non-antialiased EFB has 528 lines available.

When *pix_fmt* is set to `GX_PF_RGB565_Z16`, multi-sample antialiasing is enabled. In order to get proper results, one must also call [`GX_SetCopyFilter()`](#gx_setcopyfilter). The position of the subsamples and the antialiasing filter coefficients are set using [`GX_SetCopyFilter()`](#gx_setcopyfilter). When antialiasing, three 16b color/Z samples are computed for each pixel, and the total available number of pixels in the EFB is reduced by half (640 pixels x 264 lines). This function also sets the compression type for 16-bit Z formats, which allows trading off Z precision for range. The following guidelines apply:

a) far/near ratio \<= 2^16, use `GX_ZC_LINEAR` b) far/near ratio \<= 2^18, use `GX_ZC_NEAR` c) far/near ratio \<= 2^20, use `GX_ZC_MID` d) far/near ratio \<= 2^24, use `GX_ZC_FAR`

It is always best to use as little compression as possible (choice "a" is least compressed, choice "d" is most compressed). You get less precision with higher compression. The "far" in the above list does not necessarily refer to the far clipping plane. You should think of it as the farthest object you want correct occlusion for.

> [!NOTE]
> This function also controls antialiasing (AA) mode.

> [!NOTE]
> Since changing pixel format requires the pixel pipeline to be synchronized, the use of this function causes stall of the graphics processor as a result. Therefore, you should avoid redundant calls of this function.

| Parameter | Meaning |
| --- | --- |
| `pix_fmt` | `GX_PF_RGB8_Z24` or `GX_PF_RGBA6_Z24` for non-AA, `GX_PF_RGB565_Z16` for AA |
| `z_fmt` | [Compressed Z format](gx-constants.md#compressed-z-format) to use |

### GX_SetDither

```c
void GX_SetDither(u8 dither);
```

Enables or disables dithering.

A 4x4 Bayer matrix is used for dithering.

> [!NOTE]
> Only valid when the pixel format (see [`GX_SetPixelFmt()`](#gx_setpixelfmt)) is either `GX_PF_RGBA6_Z24` or `GX_PF_RGB565_Z16`.

> [!NOTE]
> Dithering should probably be turned off if you are planning on using the result of rendering for comparisons (e.g. outline rendering algorithm that writes IDs to the alpha channel, copies the alpha channel to a texture, and later compares the texture in the TEV).

| Parameter | Meaning |
| --- | --- |
| `dither` | enables dithering if `GX_TRUE` is given and pixel format is one of the two above, otherwise disabled |

### GX_SetDstAlpha

```c
void GX_SetDstAlpha(u8 enable, u8 a);
```

Sets a constant alpha value for writing to the Embedded Frame Buffer (EFB).

> [!NOTE]
> To be effective, the EFB pixel type must have an alpha channel (see [`GX_SetPixelFmt()`](#gx_setpixelfmt)). The alpha compare operation (see [`GX_SetAlphaCompare()`](#gx_setalphacompare)) and blending operations (see [`GX_SetBlendMode()`](#gx_setblendmode)) still use source alpha (output from the last TEV stage) but when writing the pixel color, the constant alpha will replace the pixel alpha in the EFB.

| Parameter | Meaning |
| --- | --- |
| `enable` | *a* will be written to the framebuffer if `GX_ENABLE` is here and frame buffer pixel format supports destination alpha |
| `a` | constant alpha value |

### GX_SetFieldMask

```c
void GX_SetFieldMask(u8 even_mask, u8 odd_mask);
```

selectively enables and disables interlacing of the frame buffer image.

This function is used when rendering fields to an interlaced Embedded Frame Buffer (EFB).

> [!NOTE]
> When the mask is `GX_FALSE`, that field will not be written to the EFB, but the other field will be computed. In other words, you pay the fill rate price of a frame to produce a field.

| Parameter | Meaning |
| --- | --- |
| `even_mask` | whether to write pixels with even Y coordinate |
| `odd_mask` | whether to write pixels with odd Y coordinate |

### GX_SetFieldMode

```c
void GX_SetFieldMode(u8 field_mode, u8 half_aspect_ratio);
```

Controls various rasterization and texturing parameters that relate to field-mode and double-strike rendering.

In field-mode rendering, one must adjust the vertical part of the texture LOD computation to account for the fact that pixels cover only half of the space from one rendered scan line to the next (with the other half of the space filled by a pixel from the other field). In both field-mode and double-strike rendering, one must adjust the aspect ratio for points and lines to account for the fact that pixels will be double-height when displayed (the pixel aspect ratio is 1/2).

> [!NOTE]
> The values set here usually come directly from the render mode. The *field_rendering* flags goes straight into *field_mode*. The *half_aspect_ratio* parameter is true if the *xfbHeight* is half of the *viHeight*, false otherwise.

> [!NOTE]
> [`GX_Init()`](#gx_init) sets both fields according to the default render mode.

> [!NOTE]
> On production hardware (i.e. a retail GameCube), only line aspect-ratio adjustment is implemented. Points are not adjusted.

| Parameter | Meaning |
| --- | --- |
| `field_mode` | adjusts texture LOD computation as described above if true, otherwise does not |
| `half_aspect_ratio` | adjusts line aspect ratio accordingly, otherwise does not |

### GX_GetNumXfbLines

**New in libogc2**

```c
u16 GX_GetNumXfbLines(u16 efbHeight, f32 yscale);
```

Calculates the number of lines copied to the XFB, based on given EFB height and Y scale.

| Parameter | Meaning |
| --- | --- |
| `efbHeight` | Height of embedded framebuffer. Range from 2 to 528. Should be a multiple of 2. |
| `yscale` | Vertical scale value. Range from 1.0 to 256.0. |

**Returns** Number of lines that will be copied.

### GX_GetYScaleFactor

```c
f32 GX_GetYScaleFactor(u16 efbHeight, u16 xfbHeight);
```

Calculates an appropriate Y scale factor value for [`GX_SetDispCopyYScale()`](#gx_setdispcopyyscale) based on the height of the EFB and the height of the XFB.

| Parameter | Meaning |
| --- | --- |
| `efbHeight` | Height of embedded framebuffer. Range from 2 to 528. Should be a multiple of 2. |
| `xfbHeight` | Height of external framebuffer. Range from 2 to 1024. Should be equal or greater than *efbHeight*. |

**Returns** Y scale factor which can be used as argument of [`GX_SetDispCopyYScale()`](#gx_setdispcopyyscale).

### GX_SetDispCopyYScale

```c
u32 GX_SetDispCopyYScale(f32 yscale);
```

Sets the vertical scale factor for the EFB to XFB copy operation.

The number of actual lines copied is returned, based on the current EFB height. You can use this number to allocate the proper XFB size. You have to call [`GX_SetDispCopySrc()`](#gx_setdispcopysrc) prior to this function call if you want to get the number of lines by using this function.

| Parameter | Meaning |
| --- | --- |
| `yscale` | Vertical scale value. Range from 1.0 to 256.0. |

**Returns** Number of lines that will be copied.

### GX_SetDispCopySrc

```c
void GX_SetDispCopySrc(u16 left, u16 top, u16 wd, u16 ht);
```

Sets the source parameters for the EFB to XFB copy operation.

| Parameter | Meaning |
| --- | --- |
| `left` | left most source pixel to copy. Must be a multiple of 2 pixels. |
| `top` | top most source line to copy. Must be a multiple of 2 lines. |
| `wd` | width in pixels to copy. Must be a multiple of 2 pixels. |
| `ht` | height in lines to copy. Must be a multiple of 2 lines. |

### GX_SetDispCopyDst

```c
void GX_SetDispCopyDst(u16 wd, u16 ht);
```

Sets the witdth and height of the display buffer in pixels.

The application typical renders an image into the EFB(source) and then copies it into the XFB(destination) in main memory. *wd* specifies the number of pixels between adjacent lines in the destination buffer and can be different than the width of the EFB.

| Parameter | Meaning |
| --- | --- |
| `wd` | Distance between successive lines in the XFB, in pixels. Must be a multiple of 16. |
| `ht` | Height of the XFB in lines. |

### GX_SetCopyClamp

```c
void GX_SetCopyClamp(u8 clamp);
```

Sets the vertical clamping mode to use during the EFB to XFB or texture copy.

| Parameter | Meaning |
| --- | --- |
| `clamp` | bit-wise OR of desired [XFB clamp modes](gx-constants.md#xfb-clamp-modes). Use `GX_CLAMP_NONE` for no clamping. |

### GX_SetDispCopyGamma

```c
void GX_SetDispCopyGamma(u8 gamma);
```

Sets the gamma correction applied to pixels during EFB to XFB copy operation.

| Parameter | Meaning |
| --- | --- |
| `gamma` | [Gamma values](gx-constants.md#gamma-values) |

### GX_SetCopyFilter

```c
void GX_SetCopyFilter(
    u8 aa,
    const u8 sample_pattern[12][2],
    u8 vf,
    const u8 vfilter[7]
);
```

Sets the subpixel sample patterns and vertical filter coefficients used to filter subpixels into pixels.

This function normally uses the *aa*, *sample_pattern* and *vfilter* provided by the render mode struct:

```c
 GXRModeObj* rmode = VIDEO_GetPreferredMode(NULL);
GX_SetCopyFilter(rmode->aa,rmode->sample_pattern,GX_TRUE,rmode->vfilter); 
```

> [!NOTE]
> In order to make use of the *sample_pattern*, antialiasing must be enabled by setting the Embedded Frame Buffer (EFB) format to `GX_PF_RGB565_Z16`; see [`GX_SetPixelFmt()`](#gx_setpixelfmt).

| Parameter | Meaning |
| --- | --- |
| `aa` | utilizes *sample_pattern* if `GX_TRUE`, otherwise all sample points are centered |
| `sample_pattern` | array of coordinates for sample points; valid range is 1 - 11 inclusive |
| `vf` | use *vfilter* if `GX_TRUE`, otherwise use default 1-line filter |
| `vfilter` | vertical filter coefficients; valid coefficient range is 0 - 63 inclusive; sum should equal 64 |

### GX_SetDispCopyFrame2Field

```c
void GX_SetDispCopyFrame2Field(u8 mode);
```

Determines which lines are read from the Embedded Frame Buffer (EFB) when using [`GX_CopyDisp()`](#gx_copydisp).

Specifically, it determines whether all lines, no lines, only even lines, or only odd lines are read.

> [!NOTE]
> The opposite function, which determines whether all lines, no lines, only even lines, or only odd lines are *written* to the EFB, is [`GX_SetFieldMask()`](#gx_setfieldmask).

| Parameter | Meaning |
| --- | --- |
| `mode` | [EFB copy mode](gx-constants.md#efb-copy-mode) to determine which field to copy (or both) |

### GX_SetCopyClear

```c
void GX_SetCopyClear(GXColor color, u32 zvalue);
```

Sets color and Z value to clear the EFB to during copy operations.

These values are used during both display copies and texture copies.

| Parameter | Meaning |
| --- | --- |
| `color` | RGBA color (8-bit/component) to use during clear operation. |
| `zvalue` | 24-bit Z value to use during clear operation. Use the constant `GX_MAX_Z24` to specify the maximum depth value. |

### GX_CopyDisp

```c
void GX_CopyDisp(void *dest, u8 clear);
```

Copies the embedded framebuffer (EFB) to the external framebuffer(XFB) in main memory.

> [!NOTE]
> The stride of the XFB is set using [`GX_SetDispCopyDst()`](#gx_setdispcopydst). The source image in the EFB is described using [`GX_SetDispCopySrc()`](#gx_setdispcopysrc).

> [!NOTE]
> The graphics processor will stall all graphics commands util the copy is complete.

> [!NOTE]
> If the *clear* flag is true, the color and Z buffers will be cleared during the copy. They will be cleared to the constant values set using [`GX_SetCopyClear()`](#gx_setcopyclear).

| Parameter | Meaning |
| --- | --- |
| `dest` | pointer to the external framebuffer. *dest* should be 32B aligned. |
| `clear` | flag that indicates framebuffer should be cleared if `GX_TRUE`. |

### GX_SetTexCopySrc

```c
void GX_SetTexCopySrc(u16 left, u16 top, u16 wd, u16 ht);
```

Sets the source parameters for the Embedded Frame Buffer (EFB) to texture image copy.

The GP will copy textures into the tiled texture format specified in [`GX_CopyTex()`](#gx_copytex). The GP always copies tiles (32B) so image widths and heights that are not a multiple of the tile width will be padded with undefined data in the copied image

| Parameter | Meaning |
| --- | --- |
| `left` | left-most source pixel to copy, multiple of two |
| `top` | top-most source line to copy, multiple of two |
| `wd` | width to copy in pixels, multiple of two |
| `ht` | height to copy in pixels, multiple of two |

### GX_SetTexCopyDst

```c
void GX_SetTexCopyDst(u16 wd, u16 ht, u32 fmt, u8 mode);
```

This function sets the width and height of the destination texture buffer in texels.

This function sets the width (*wd*) and height (*ht*) of the destination texture buffer in texels. The application may render an image into the EFB and then copy it into a texture buffer in main memory. *wd* specifies the number of texels between adjacent lines in the texture buffer and can be different than the width of the source image. This function also sets the texture format (*fmt*) to be created during the copy operation. An optional box filter can be enabled by setting *mode* to `GX_COPY_MIPMAP`. This flag will scale the source image by 1/2.

Normally, the width of the EFB and destination *wd* are the same. When rendering smaller images that get copied and composited into a larger texture buffer, however, the EFB width and texture buffer *wd* are not necessarily the same.

The Z buffer can be copied to a Z texture format by setting *fmt* to `GX_TF_Z24X8`. This operation is only valid when the EFB format is `GX_PF_RGB8_Z24` or `GX_PF_RGBA6_Z24`.

The alpha channel can be copied from an EFB with format `GX_PF_RGBA6_Z24` by setting *fmt* to `GX_TF_A8`.

| Parameter | Meaning |
| --- | --- |
| `wd` | distance between successive lines in the texture buffer, in texels; must be a multiple of the texture tile width, which depends on *fmt*. |
| `ht` | height of the texture buffer |
| `fmt` | [Texture format](gx-constants.md#texture-format) |
| `mode` | [EFB copy mode](gx-constants.md#efb-copy-mode) to determine which field to copy (or both) |

### GX_CopyTex

```c
void GX_CopyTex(void *dest, u8 clear);
```

Copies the embedded framebuffer (EFB) to the texture image buffer *dest* in main memory.

This is useful when creating textures using the Graphics Processor (GP). If the *clear* flag is set to `GX_TRUE`, the EFB will be cleared to the current color(see GX_SetCopyClear()) during the copy operation.

| Parameter | Meaning |
| --- | --- |
| `dest` | pointer to the image buffer in main memory. *dest* should be 32B aligned. |
| `clear` | flag that indicates framebuffer should be cleared if `GX_TRUE`. |

### GX_PixModeSync

```c
void GX_PixModeSync(void);
```

Causes the GPU to wait for the pipe to flush.

This function inserts a synchronization command into the graphics FIFO. When the GPU sees this command it will allow the rest of the pipe to flush before continuing. This command is useful in certain situation such as after using [`GX_CopyTex()`](#gx_copytex) and before a primitive that uses the copied texture.

> [!NOTE]
> The command is actually implemented by writing the control register that determines the format of the embedded frame buffer (EFB). As a result, care should be used if this command is placed within a display list.

### GX_ClearBoundingBox

```c
void GX_ClearBoundingBox(void);
```

Clears the bounding box values before a new image is drawn.

The graphics hardware keeps track of a bounding box of pixel coordinates that are drawn in the Embedded Frame Buffer (EFB).

### GX_PokeAlphaMode

```c
void GX_PokeAlphaMode(u8 func, u8 threshold);
```

Sets a threshold which is compared to the alpha of pixels written to the Embedded Frame Buffer (EFB) using the GX_Poke\*() functions.

The compare function order is:

src_alpha *func* *threshold*

> [!NOTE]
> The alpha compare function can be used to conditionally write pixels to the EFB using the source alpha channel as a template. If the compare function is true, the source color will be written to the EFB based on the result of the Z compare (see [`GX_PokeZMode()`](#gx_pokezmode)). If the alpha compare function is false, the source color is not written to the EFB.

> [!NOTE]
> The alpha compare test happens before the Z compare and before blending (see [`GX_PokeBlendMode()`](#gx_pokeblendmode)).

| Parameter | Meaning |
| --- | --- |
| `func` | [Compare type](gx-constants.md#compare-type) to use |
| `threshold` | to which the source alpha will be compared to |

### GX_PokeAlphaUpdate

```c
void GX_PokeAlphaUpdate(u8 update_enable);
```

Enables or disables alpha-buffer updates for GX_Poke\*() functions.

The normal rendering state (set by [`GX_SetAlphaUpdate()`](#gx_setalphaupdate)) is not affected.

| Parameter | Meaning |
| --- | --- |
| `update_enable` | enables alpha-buffer updates with `GX_TRUE`, otherwise does not |

### GX_PokeColorUpdate

```c
void GX_PokeColorUpdate(u8 update_enable);
```

Enables or disables color-buffer updates when writing the Embedded Frame Buffer (EFB) using the GX_Poke\*() functions.

| Parameter | Meaning |
| --- | --- |
| `update_enable` | enables color-buffer updates with `GX_TRUE`, otherwise does not |

### GX_PokeDither

```c
void GX_PokeDither(u8 dither);
```

Enables dithering when writing the Embedded Frame Buffer (EFB) using GX_Poke\*() functions.

> [!NOTE]
> The *dither* enable is only valid when the pixel format (see [`GX_SetPixelFmt()`](#gx_setpixelfmt)) is either `GX_PF_RGBA6_Z24` or `GX_PF_RGB565_Z16`.

> [!NOTE]
> A 4x4 Bayer matrix is used for dithering.

| Parameter | Meaning |
| --- | --- |
| `dither` | if set to `GX_TRUE` and pixel format is one of the above, dithering is enabled; otherwise disabled |

### GX_PokeBlendMode

```c
void GX_PokeBlendMode(u8 type, u8 src_fact, u8 dst_fact, u8 op);
```

Determines how the source image, is blended with the current Embedded Frame Buffer (EFB).

When type is set to `GX_BM_NONE`, no color data is written to the EFB. When type is set to `GX_BM_BLEND`, the source and EFB pixels are blended using the following equation:

*dst_pix_clr* = *src_pix_clr* \* *src_fact* + *dst_pix_clr* \* *dst_fact*

When type is set to `GX_BM_SUBTRACT`, the destination pixel is computed as follows:

*dst_pix_clr* = *dst_pix_clr* - *src_pix_clr \[clamped to zero\]*

Note that *src_fact* and *dst_fact* are not part of the equation.

> [!NOTE]
> *dst_fact* can be used only when the frame buffer has `GX_PF_RGBA6_Z24` as the pixel format (see [`GX_SetPixelFmt()`](#gx_setpixelfmt)).

> [!NOTE]
> When type is set to `GX_BM_LOGIC`, the source and EFB pixels are blended using logical bitwise operations.

> [!NOTE]
> This function does not effect the normal rendering state; see [`GX_SetBlendMode()`](#gx_setblendmode).

| Parameter | Meaning |
| --- | --- |
| `type` | [Blending type](gx-constants.md#blending-type) |
| `src_fact` | source [Blending control](gx-constants.md#blending-control); the pixel color produced by the graphics processor is multiplied by this factor |
| `dst_fact` | destination [Blending control](gx-constants.md#blending-control); the current frame buffer pixel color is multiplied by this factor |
| `op` | [Logical operation type](gx-constants.md#logical-operation-type) to use |

### GX_PokeAlphaRead

```c
void GX_PokeAlphaRead(u8 mode);
```

Determines what value of alpha will be read from the Embedded Frame Buffer (EFB).

The mode only applies to GX_Peek\*() functions.

> [!NOTE]
> This feature works no matter what pixel type (see [`GX_SetPixelFmt()`](#gx_setpixelfmt)) you are using. If you are using the EFB with alpha plane, it is recommended that you use `GX_READ_NONE` so that you can read correct alpha value from the EFB. If you are using the EFB with no alpha, you should set either of `GX_READ_00` or `GX_READ_FF` in order to get a certain value.

| Parameter | Meaning |
| --- | --- |
| `mode` | [Alpha read mode](gx-constants.md#alpha-read-mode) that determines value of alpha read from a frame buffer with no alpha channel. |

### GX_PokeDstAlpha

```c
void GX_PokeDstAlpha(u8 enable, u8 a);
```

Sets a constant alpha value for writing to the Embedded Frame Buffer (EFB).

The EFB pixel type must have an alpha channel for this function to be effective (see [`GX_SetPixelFmt()`](#gx_setpixelfmt)). The blending operations (see [`GX_PokeBlendMode()`](#gx_pokeblendmode)) still use source alpha but when writing the pixel color, the constant *a* will replace the pixel alpha in the EFB.

| Parameter | Meaning |
| --- | --- |
| `enable` | if set to `GX_ENABLE` and pixel format supports dest alpha, *a* will be written to the framebuffer |
| `a` | constant alpha value |

### GX_PokeARGB

```c
void GX_PokeARGB(u16 x, u16 y, GXColor color);
```

Allows the CPU to write *color* directly to the Embedded Frame Buffer (EFB) at position *x*,*y*.

The alpha value in *color* can be compared with the current alpha threshold (see [`GX_PokeAlphaMode()`](#gx_pokealphamode)). The color will be blended into the EFB using the blend mode set by [`GX_PokeBlendMode()`](#gx_pokeblendmode).

> [!NOTE]
> For an antialiased frame buffer, all 3 subsamples of a pixel are affected by the poke.

| Parameter | Meaning |
| --- | --- |
| `x` | coordinate, in pixels; must be 0 - 639 inclusive |
| `y` | coordinate, in lines; must be 0 - 527 inclusive |
| `color` | color to write at the location |

### GX_PeekARGB

```c
void GX_PeekARGB(u16 x, u16 y, GXColor *color);
```

Allows the CPU to read a color value directly from the Embedded Frame Buffer (EFB) at position *x*,*y*.

> [!NOTE]
> For an antialiased frame buffer, only subsample 0 of a pixel is read.

| Parameter | Meaning |
| --- | --- |
| `x` | coordinate, in pixels; must be 0 - 639 inclusive |
| `y` | coordinate, in lines; must be 0 - 527 inclusive |
| `color` | *Written to.* struct to store color in |

### GX_PokeZ

```c
void GX_PokeZ(u16 x, u16 y, u32 z);
```

Allows the CPU to write a z value directly to the Embedded Frame Buffer (EFB) at position *x*,*y*.

The *z* value can be compared with the current contents of the EFB. The Z compare fuction is set using [`GX_PokeZMode()`](#gx_pokezmode).

> [!NOTE]
> The *z* value should be in the range of 0x00000000 \<= *z* \< 0x00FFFFFF in the case of non-antialiased frame buffer. For an antialiased frame buffer, the *z* value should be in the compressed 16-bit format (0x00000000 \<= *z* \<= 0x0000FFFF), and the poke will affect all 3 subsamples of a pixel.

| Parameter | Meaning |
| --- | --- |
| `x` | coordinate, in pixels; must be 0 - 639 inclusive |
| `y` | coordinate, in lines; must be 0 - 527 inclusive |
| `z` | value to write at position *x*,*y* in the EFB |

### GX_PeekZ

```c
void GX_PeekZ(u16 x, u16 y, u32 *z);
```

Allows the CPU to read a z value directly from the Embedded Frame Buffer (EFB) at position x,y.

The z value is raw integer value from the Z buffer.

> [!NOTE]
> The value range is 24-bit when reading from non-antialiased frame buffer. When reading from an antialiased frame buffer, subsample 0 is read and returned. The value will be compressed 16-bit form in this case.

| Parameter | Meaning |
| --- | --- |
| `x` | coordinate, in pixels; must be 0 - 639 inclusive |
| `y` | coordinate, in lines; must be 0 - 527 inclusive |
| `z` | *Written to.* pointer to a returned Z value |

### GX_PokeZMode

```c
void GX_PokeZMode(u8 comp_enable, u8 func, u8 update_enable);
```

Sets the Z-buffer compare mode when writing the Embedded Frame Buffer (EFB).

The result of the Z compare is used to conditionally write color values to the EFB. The Z value will be updated according to the result of the compare if Z update is enabled.

When *comp_enable* is set to `GX_DISABLE`, poke Z buffering is disabled and the Z buffer is not updated. The *func* parameter determines the comparison that is performed. In the comparison function, the poked Z value is on the left while the Z value from the Z buffer is on the right. If the result of the comparison is false, the poked Z value is discarded. The parameter *update_enable* determines whether or not the Z buffer is updated with the new Z value after a comparison is performed.

> [!NOTE]
> The normal rendering Z mode (set by [`GX_SetZMode()`](#gx_setzmode)) is not affected by this function.

> [!NOTE]
> Even if update_enable is `GX_FALSE`, compares may still be enabled.

| Parameter | Meaning |
| --- | --- |
| `comp_enable` | enables comparisons with source and destination Z values if `GX_TRUE` |
| `func` | [Compare type](gx-constants.md#compare-type) function to use |
| `update_enable` | enables Z-buffer updates when `GX_TRUE` |

### GX_GetTexObjData

```c
void *GX_GetTexObjData(const GXTexObj *obj);
```

Used to get a pointer to texture data from the [`GXTexObj`](#gxtexobj) structure.

> [!NOTE]
> The returned pointer is a physical address.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** Physical pointer to texture data.

### GX_GetTexObjWidth

```c
u16 GX_GetTexObjWidth(const GXTexObj *obj);
```

Returns the texture width described by texture object *obj*.

> [!NOTE]
> Use [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci) to initialize the texture width.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** texture width

### GX_GetTexObjHeight

```c
u16 GX_GetTexObjHeight(const GXTexObj *obj);
```

Returns the texture height described by texture object *obj*.

> [!NOTE]
> Use [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci) to initialize the texture height.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** texture height

### GX_GetTexObjFmt

**Changed from libogc**

```c
u8 GX_GetTexObjFmt(const GXTexObj *obj);
```

In libogc:

```c
u32 GX_GetTexObjFmt(const GXTexObj *obj);
```

Returns the texture format described by texture object *obj*.

> [!NOTE]
> Use [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci) to initialize the texture format.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** texture format of the given texture object

### GX_GetTexObjWrapS

```c
u8 GX_GetTexObjWrapS(const GXTexObj *obj);
```

Returns the texture wrap s mode described by texture object *obj*.

> [!NOTE]
> Use [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci) to initialize the texture wrap s mode.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** wrap s mode

### GX_GetTexObjWrapT

```c
u8 GX_GetTexObjWrapT(const GXTexObj *obj);
```

Returns the texture wrap t mode described by texture object *obj*.

> [!NOTE]
> Use [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci) to initialize the texture wrap t mode.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** wrap t mode

### GX_GetTexObjMipMap

**Changed from libogc**

```c
u8 GX_GetTexObjMipMap(const GXTexObj *obj);
```

In libogc:

```c
u32 GX_GetTexObjMipMap(const GXTexObj *obj);
```

Returns the texture mipmap enable described by texture object *obj*.

> [!NOTE]
> Use [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci) to initialize the texture mipmap enable.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** mipmap enable flag

### GX_GetTexObjUserData

```c
void *GX_GetTexObjUserData(const GXTexObj *obj);
```

Used to get a pointer to user data from the [`GXTexObj`](#gxtexobj) structure.

You can use this function to retrieve private data structures from the texture object. This pointer is set using [`GX_InitTexObjUserData()`](#gx_inittexobjuserdata).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to object to read data from |

**Returns** Pointer to user data.

### GX_GetTexObjTlut

**New in libogc2**

```c
u32 GX_GetTexObjTlut(const GXTexObj *obj);
```

Returns the TLUT name associated with texture object *obj*.

> [!NOTE]
> Use [`GX_InitTexObjCI()`](#gx_inittexobjci) to initialize a texture object with the desired TLUT name.

> [!NOTE]
> Use [`GX_InitTexObjTlut()`](#gx_inittexobjtlut) to modify the TLUT associated with an existing texture object.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |

**Returns** TLUT name associated with this texture object

### GX_GetTexObjAll

```c
void GX_GetTexObjAll(
    const GXTexObj *obj,
    void **img_ptr,
    u16 *wd,
    u16 *ht,
    u8 *fmt,
    u8 *wrap_s,
    u8 *wrap_t,
    u8 *mipmap
);
```

Returns the parameters described by a texture object. Texture objects are used to describe all the parameters associated with a texture, including size, format, wrap modes, filter modes, etc. Texture objects are initialized using either [`GX_InitTexObj()`](#gx_inittexobj) or, for color index format textures, [`GX_InitTexObjCI()`](#gx_inittexobjci).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `img_ptr` | *Written to.* Returns a physical pointer to the image data for a texture. |
| `wd` | *Written to.* Returns the width of the texture or LOD 0 for mipmaps |
| `ht` | *Written to.* Returns the height of the texture or LOD 0 for mipmaps |
| `fmt` | *Written to.* Returns the texel format |
| `wrap_s` | *Written to.* Returns the mode which describes how texture coordinates will be wrapped in the S direction |
| `wrap_t` | *Written to.* Returns the mode which describes how texture coordinates will be wrapped in the T direction |
| `mipmap` | *Written to.* Returns the mipmap enable flag. |

### GX_GetTexObjLODAll

**New in libogc2**

```c
void GX_GetTexObjLODAll(
    const GXTexObj *obj,
    u8 *minfilt,
    u8 *magfilt,
    f32 *minlod,
    f32 *maxlod,
    f32 *lodbias,
    u8 *biasclamp,
    u8 *edgelod,
    u8 *maxaniso
);
```

Returns the LOD-related parameters described by a texture object. Texture objects are used to describe all the parameters associated with a texture, including size, format, wrap modes, filter modes, etc. Texture objects are initialized using either [`GX_InitTexObj()`](#gx_inittexobj) or, for color index format textures, GXInitTexObjCI(). The LOD-related parameters are set using [`GX_InitTexObjLOD()`](#gx_inittexobjlod).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `minfilt` | *Written to.* Returns the minification filter from the texture object |
| `magfilt` | *Written to.* Returns the magnification filter |
| `minlod` | *Written to.* Returns the minimum LOD bound |
| `maxlod` | *Written to.* Returns the maximum LOD bound |
| `lodbias` | *Written to.* Returns the LOD bias control |
| `biasclamp` | *Written to.* Returns the LOD bias clamping parameter |
| `edgelod` | *Written to.* Returns whether or not edge LOD has been enabled |
| `maxaniso` | *Written to.* Returns the anisotropic filtering setting |

### GX_GetTexObjMinFilt

**New in libogc2**

```c
u8 GX_GetTexObjMinFilt(const GXTexObj *obj);
```

### GX_GetTexObjMagFilt

**New in libogc2**

```c
u8 GX_GetTexObjMagFilt(const GXTexObj *obj);
```

### GX_GetTexObjMinLOD

**New in libogc2**

```c
f32 GX_GetTexObjMinLOD(const GXTexObj *obj);
```

### GX_GetTexObjMaxLOD

**New in libogc2**

```c
f32 GX_GetTexObjMaxLOD(const GXTexObj *obj);
```

### GX_GetTexObjLODBias

**New in libogc2**

```c
f32 GX_GetTexObjLODBias(const GXTexObj *obj);
```

### GX_GetTexObjBiasClamp

**New in libogc2**

```c
u8 GX_GetTexObjBiasClamp(const GXTexObj *obj);
```

### GX_GetTexObjEdgeLOD

**New in libogc2**

```c
u8 GX_GetTexObjEdgeLOD(const GXTexObj *obj);
```

### GX_GetTexObjMaxAniso

**New in libogc2**

```c
u8 GX_GetTexObjMaxAniso(const GXTexObj *obj);
```

### GX_GetTlutObjData

**New in libogc2**

```c
void *GX_GetTlutObjData(const GXTlutObj *obj);
```

### GX_GetTlutObjFmt

**New in libogc2**

```c
u8 GX_GetTlutObjFmt(const GXTlutObj *obj);
```

### GX_GetTlutObjNumEntries

**New in libogc2**

```c
u16 GX_GetTlutObjNumEntries(const GXTlutObj *obj);
```

### GX_GetTlutObjAll

**New in libogc2**

```c
void GX_GetTlutObjAll(
    const GXTlutObj *obj,
    void **lut,
    u8 *fmt,
    u16 *entries
);
```

Returns all the parameters describing a Texture Look-Up Table (TLUT) object.

The TLUT object describes the location of the TLUT in main memory, its format and the number of entries.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a TLUT object |
| `lut` | *Written to.* Returns a physical pointer to the look-up table data |
| `fmt` | *Written to.* Returns the format of the entries in the TLUT |
| `entries` | *Written to.* Returns the number of entries in the TLUT |

### GX_GetTexBufferSize

```c
u32 GX_GetTexBufferSize(u16 wd, u16 ht, u32 fmt, u8 mipmap, u8 maxlod);
```

Returns the amount of memory in bytes needed to store a texture of the given size and *fmt*.

If the *mipmap* flag is `GX_TRUE`, then the size of buffer needed for the mipmap pyramid up to *maxlod* will be returned. *maxlod* will be clamped to the number of LODs possible given the map *wd* and *ht*. For mipmaps, *wd* and *ht* must be a power of two.

> [!NOTE]
> This function takes into account the tiling and padding requirements of the GameCube's native texture format. The resulting size can be used along with memalign() to allocate texture buffers (see [`GX_CopyTex()`](#gx_copytex)).

| Parameter | Meaning |
| --- | --- |
| `wd` | width of the texture in texels |
| `ht` | height of the texture in texels |
| `fmt` | format of the texture; use GX_TexFmt() or GX_CITexFmt() to get it |
| `mipmap` | flag indicating whether or not the texture is a mipmap |
| `maxlod` | if *mipmap* is *GX_TRUE*, texture size will include mipmap pyramid up to this value |

**Returns** number of bytes needed for the texture, including tile padding

### GX_InvalidateTexAll

```c
void GX_InvalidateTexAll(void);
```

Invalidates the current caches of the Texture Memory (TMEM).

It takes about 512 GP clocks to invalidate all the texture caches.

> [!NOTE]
> Preloaded textures (see [`GX_PreloadEntireTexture()`](#gx_preloadentiretexture)) are not affected.

### GX_InvalidateTexRegion

**Changed from libogc**

```c
void GX_InvalidateTexRegion(const GXTexRegion *region);
```

In libogc:

```c
void GX_InvalidateTexRegion(GXTexRegion *region);
```

Invalidates the texture cache in Texture Memory (TMEM) described by *region*.

This function should be called when the CPU is used to modify a texture in main memory, or a new texture is loaded into main memory that is possibly cached in the texture region.

> [!NOTE]
> In reality, this function invalidates the cache tags, forcing the texture cache to load new data. Preloaded textures (see [`GX_PreloadEntireTexture()`](#gx_preloadentiretexture)) do not use the tags.

> [!NOTE]
> The texture hardware can invalidate 4 tags each GP clock. Each tag represents a superline or 512B of TMEM. Therefore, it takes 16 GP clocks to invalidate a 32KB texture region.

| Parameter | Meaning |
| --- | --- |
| `region` | ptr to [`GXTexRegion`](#gxtexregion) object |

### GX_InitTexCacheRegion

```c
void GX_InitTexCacheRegion(
    GXTexRegion *region,
    u8 is32bmipmap,
    u32 tmem_even,
    u8 size_even,
    u32 tmem_odd,
    u8 size_odd
);
```

Initializes a texture memory (TMEM) region object for cache.

The region is allocated by the application and can be used as a cache. An application can create many region objects and some of them can overlap; however, no two overlapping regions can be active at the same time.

The possible sizes of a TMEM cache region are 32K, 128K or 512K.

> [!NOTE]
> For pre-loaded textures, the region must be defined by using [`GX_InitTexPreloadRegion()`](#gx_inittexpreloadregion).

> [!NOTE]
> [`GX_Init()`](#gx_init) creates default texture regions, so it is not necessary for the application to use this function unless a different Texture Memory configuration is desired. In that case, the application should also define a region allocator using [`GX_SetTexRegionCallback()`](#gx_settexregioncallback).

> [!NOTE]
> The function [`GX_InvalidateTexRegion()`](#gx_invalidatetexregion) can be used to force the texture in main memory associated with this region to be reloaded. This will be necessary whenever the texture data in main memory changes. You may invalidate all cached regions at once using [`GX_InvalidateTexAll()`](#gx_invalidatetexall).

| Parameter | Meaning |
| --- | --- |
| `region` | ptr to a [`GXTexRegion`](#gxtexregion) struct |
| `is32bmipmap` | should be set to `GX_TRUE` to interpret parameters according to the 32b mipmap meaning. |
| `tmem_even` | base ptr in TMEM for even LODs; must be multiple of 2KB |
| `size_even` | even [Texture cache size](gx-constants.md#texture-cache-size) other than `GX_TEXCACHE_NONE` |
| `tmem_odd` | base ptr in TMEM for odd LODs; must be multiple of 2KB |
| `size_odd` | odd [Texture cache size](gx-constants.md#texture-cache-size) other than `GX_TEXCACHE_NONE` |

### GX_InitTexPreloadRegion

```c
void GX_InitTexPreloadRegion(
    GXTexRegion *region,
    u32 tmem_even,
    u32 size_even,
    u32 tmem_odd,
    u32 size_odd
);
```

Initializes a Texture Memory (TMEM) region object for preloading.

The region is allocated in TMEM by the application and can be used only as a pre-loaded buffer. Cache regions must be allocated by using [`GX_InitTexCacheRegion()`](#gx_inittexcacheregion). For pre-loaded textures, the size of the region must match the size of the texture. An application can create many region objects and some of them can overlap; however, no two overlapping regions can be active at the same time.

> [!NOTE]
> The maximum size of a region is 512K.

> [!WARNING]
> [`GX_Init()`](#gx_init) creates no region for preloading, so the application should allocate appropriate regions if preloading is necessary. It is also required to create cache regions and its allocator by using [`GX_InitTexCacheRegion()`](#gx_inittexcacheregion) and [`GX_SetTexRegionCallback()`](#gx_settexregioncallback), otherwise new cache regions may overwrite the preloaded areas. (Alternatively, if you do not use any color-index textures, you may preload textures into the portion of texture memory normally allocated to color-index usage by the default allocator.)

| Parameter | Meaning |
| --- | --- |
| `region` | ptr to a [`GXTexRegion`](#gxtexregion) struct |
| `tmem_even` | base ptr in TMEM for even LODs; must be 32B aligned |
| `size_even` | size of the even cache, in bytes; should be multiple of 32B |
| `tmem_odd` | base ptr in TMEM for odd LODs; must be 32B aligned |
| `size_odd` | size of the odd cache, in bytes; should be multiple of 32B |

### GX_InitTexObj

```c
void GX_InitTexObj(
    GXTexObj *obj,
    void *img_ptr,
    u16 wd,
    u16 ht,
    u8 fmt,
    u8 wrap_s,
    u8 wrap_t,
    u8 mipmap
);
```

Used to initialize or change a texture object for non-color index textures.

Texture objects are used to describe all the parameters associated with a texture, including size, format, wrap modes, filter modes, etc. It is the application's responsibility to provide memory for a texture object. Once initialized, a texture object can be associated with one of eight active texture IDs using [`GX_LoadTexObj()`](#gx_loadtexobj).

> [!NOTE]
> To initialize a texture object for color index format textures, use [`GX_InitTexObjCI()`](#gx_inittexobjci).

> [!NOTE]
> If the mipmap flag is `GX_TRUE`, then the texture is a mipmap and the texture will be trilerped. If the mipmap flag is `GX_FALSE`, the texture is not a mipmap and the texture will be bilerped. To override the filter modes and other mipmap controls, see [`GX_InitTexObjLOD()`](#gx_inittexobjlod).

| Parameter | Meaning |
| --- | --- |
| `obj` | *Written to.* ptr to a texture object |
| `img_ptr` | ptr to the image data for a texture, aligned to 32B |
| `wd` | width of the texture, or LOD level 0 for mipmaps; max value is 1024; mipmaps must be a power of two |
| `ht` | height of the texture, or LOD level 0 for mipmaps; max value is 1024; mipmaps must be a power of two |
| `fmt` | [Texture format](gx-constants.md#texture-format) |
| `wrap_s` | texture coordinate wrapping strategy in the S direction; use `GX_CLAMP`, `GX_REPEAT` or `GX_MIRROR` |
| `wrap_t` | texture coordinate wrapping strategy in the T direction; use `GX_CLAMP`, `GX_REPEAT` or `GX_MIRROR` |
| `mipmap` | trilinear filtering will be used if `GX_TRUE`, otherwise bilinear is used |

### GX_InitTexObjCI

```c
void GX_InitTexObjCI(
    GXTexObj *obj,
    void *img_ptr,
    u16 wd,
    u16 ht,
    u8 fmt,
    u8 wrap_s,
    u8 wrap_t,
    u8 mipmap,
    u32 tlut_name
);
```

Used to initialize or change a texture object when the texture is color index format.

Texture objects are used to describe all the parameters associated with a texture, including size, format, wrap modes, filter modes, etc. It is the application's responsibility to provide memory for a texture object. Once initialized, a texture object can be associated with one of eight active texture IDs using [`GX_LoadTexObj()`](#gx_loadtexobj).

> [!NOTE]
> If the *mipmap* flag is `GX_TRUE`, then the texture is a mipmap and the texture will be filtered using the `GX_LIN_MIP_NEAR` filter mode (color index mipmaps cannot use the `GX_LIN_MIP_LIN` or `GX_NEAR_MIP_LIN` mode). If the *mipmap* flag is `GX_FALSE`, the texture is not a mipmap and the texture will be bilerped. To override the filter modes and other mipmap controls, use [`GX_InitTexObjLOD()`](#gx_inittexobjlod). Mipmap textures should set the width and height to a power of two, but mipmaps do not need to be square.

> [!NOTE]
> Non-mipmap (planar) textures do not have to be a power of two. However, to use the `GX_REPEAT` or `GX_MIRROR` modes for *wrap_s* and *wrap_t* the width and height, respectively, must be a power of two.

> [!NOTE]
> The *tlut_name* is used to indicate which texture lookup table (TLUT) to use for the index to color conversion. To load the TLUT into texture memory, use [`GX_LoadTlut()`](#gx_loadtlut).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `img_ptr` | ptr to the image data for a texture, aligned to 32B |
| `wd` | width of the texture, or LOD level 0 for mipmaps; max value is 1024; mipmaps must be a power of two |
| `ht` | height of the texture, or LOD level 0 for mipmaps; max value is 1024; mipmaps must be a power of two |
| `fmt` | [Texture format](gx-constants.md#texture-format) |
| `wrap_s` | texture coordinate wrapping strategy in the S direction; use `GX_CLAMP`, `GX_REPEAT` or `GX_MIRROR` |
| `wrap_t` | texture coordinate wrapping strategy in the T direction; use `GX_CLAMP`, `GX_REPEAT` or `GX_MIRROR` |
| `mipmap` | if `GX_TRUE`, it is a mipmap texture, else it is a planar texture |
| `tlut_name` | TLUT name to use for this texture; default texture configuration recognizes [TLUT name](gx-constants.md#tlut-name) |

### GX_InitTexObjTlut

```c
void GX_InitTexObjTlut(GXTexObj *obj, u32 tlut_name);
```

Allows one to modify the TLUT that is associated with an existing texture object.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `tlut_name` | TLUT name to use for this texture; default texture configuration recognizes [TLUT name](gx-constants.md#tlut-name) |

### GX_InitTexObjData

```c
void GX_InitTexObjData(GXTexObj *obj, void *img_ptr);
```

Allows one to modify the image data pointer for an existing texture object.

> [!NOTE]
> The image format and size for the new data must agree with what they were when the texture object was first initialized using [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `img_ptr` | ptr to the texture data in main memory |

### GX_InitTexObjWrapMode

```c
void GX_InitTexObjWrapMode(GXTexObj *obj, u8 wrap_s, u8 wrap_t);
```

Allows one to modify the texture coordinate wrap modes for an existing texture object.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `wrap_s` | texture coordinate wrapping strategy in the S direction; use `GX_CLAMP`, `GX_REPEAT` or `GX_MIRROR` |
| `wrap_t` | texture coordinate wrapping strategy in the T direction; use `GX_CLAMP`, `GX_REPEAT` or `GX_MIRROR` |

### GX_InitTexObjFilterMode

```c
void GX_InitTexObjFilterMode(GXTexObj *obj, u8 minfilt, u8 magfilt);
```

Sets the filter mode for a texture.

When the ratio of texels for this texture to pixels is not 1:1, the filter type for *minfilt* or *magfilt* is used.

| Parameter | Meaning |
| --- | --- |
| `obj` | texture object to set the filters for |
| `minfilt` | filter mode to use when the texel/pixel ratio is \>= 1.0; needs to be one of [Texture filter types](gx-constants.md#texture-filter-types). |
| `magfilt` | filter mode to use when the texel/pixel ratio is \< 1.0; needs to be *GX_NEAR* or *GX_LINEAR* |

### GX_InitTexObjMinLOD

```c
void GX_InitTexObjMinLOD(GXTexObj *obj, f32 minlod);
```

Sets the minimum LOD for a given texture.

| Parameter | Meaning |
| --- | --- |
| `obj` | texture to set the minimum LOD for |
| `minlod` | minimum LOD value; the hardware will use [MAX(min_lod, lod)](gu.md#max); range is 0.0 to 10.0. |

### GX_InitTexObjMaxLOD

```c
void GX_InitTexObjMaxLOD(GXTexObj *obj, f32 maxlod);
```

Sets the maximum LOD for a given texture.

void [GX_InitTexObjMaxLOD(GXTexObj \*obj,f32 maxlod)](#gx_inittexobjmaxlod)

| Parameter | Meaning |
| --- | --- |
| `obj` | texture to set the maximum LOD for |
| `maxlod` | maximum LOD value; the hardware will use [MIN(max_lod, lod)](gu.md#min); range is 0.0 to 10.0. |

### GX_InitTexObjLODBias

```c
void GX_InitTexObjLODBias(GXTexObj *obj, f32 lodbias);
```

Sets the LOD bias for a given texture.

The LOD computed by the graphics hardware can be biased using this function. The *lodbias* is added to the computed lod and the result is clamped between the values given to [`GX_InitTexObjMinLOD()`](#gx_inittexobjminlod) and [`GX_InitTexObjMaxLOD()`](#gx_inittexobjmaxlod). If *GX_ENABLE* is given to [`GX_InitTexObjBiasClamp()`](#gx_inittexobjbiasclamp), the effect of *lodbias* will diminish as the polygon becomes more perpendicular to the view direction.

| Parameter | Meaning |
| --- | --- |
| `obj` | texture to set the LOD bias for |
| `lodbias` | bias to add to computed LOD value |

### GX_InitTexObjBiasClamp

```c
void GX_InitTexObjBiasClamp(GXTexObj *obj, u8 biasclamp);
```

Enables bias clamping for texture LOD.

If *biasclamp* is *GX_ENABLE*, the sum of LOD and *lodbias* (given in [`GX_InitTexObjLODBias()`](#gx_inittexobjlodbias)) is clamped so that it is never less than the minimum extent of the pixel projected in texture space. This prevents over-biasing the LOD when the polygon is perpendicular to the view direction.

| Parameter | Meaning |
| --- | --- |
| `obj` | texture to set the bias clamp value for |
| `biasclamp` | whether or not to enable the bias clamp |

### GX_InitTexObjEdgeLOD

```c
void GX_InitTexObjEdgeLOD(GXTexObj *obj, u8 edgelod);
```

Changes LOD computing mode.

When set to *GX_ENABLE*, the LOD is computed using adjacent texels; when *GX_DISABLE*, diagonal texels are used instead. This should be set to *GX_ENABLE* if you use bias clamping (see [`GX_InitTexObjBiasClamp()`](#gx_inittexobjbiasclamp)) or anisotropic filtering (GX_ANISO_2 or GX_ANISO_4 for [`GX_InitTexObjMaxAniso()`](#gx_inittexobjmaxaniso) argument).

| Parameter | Meaning |
| --- | --- |
| `obj` | texture to set the edge LOD for |
| `edgelod` | mode to set LOD computation to |

### GX_InitTexObjMaxAniso

```c
void GX_InitTexObjMaxAniso(GXTexObj *obj, u8 maxaniso);
```

Sets the maximum anisotropic filter to use for a texture.

Anisotropic filtering is accomplished by iterating the square filter along the direction of anisotropy to better approximate the quadralateral. This type of filtering results in sharper textures at the expense of multiple cycles per quad. The hardware will only use multiple cycles when necessary, and the maximum number of cycles is clamped by the *maxaniso* parameter, so setting *maxaniso* to *GX_ANISO_2* will use at most 2 filter cycles per texture.

> [!NOTE]
> These filter cycles are internal to the texture filter hardware and do not affect the available number of TEV stages. When setting *maxaniso* to *GX_ANISO_2* or *GX_ANISO_4*, the *minfilt* parameter given to [`GX_InitTexObjFilterMode()`](#gx_inittexobjfiltermode) should be set to *GX_LIN_MIP_LIN*.

| Parameter | Meaning |
| --- | --- |
| `obj` | texture to set the max anisotropy value to |
| `maxaniso` | the maximum anistropic filter to use; must be one of [Maximum anisotropy filter control](gx-constants.md#maximum-anisotropy-filter-control) |

### GX_InitTexObjUserData

```c
void GX_InitTexObjUserData(GXTexObj *obj, void *userdata);
```

Used to set a pointer to user data in the [`GXTexObj`](#gxtexobj) structure.

You can use this function to attach private data structures to the texture object. This pointer can be retrieved using [`GX_GetTexObjUserData()`](#gx_gettexobjuserdata).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `userdata` | pointer to your data to attach to this texture |

### GX_LoadTexObj

**Changed from libogc**

```c
void GX_LoadTexObj(const GXTexObj *obj, u8 mapid);
```

In libogc:

```c
void GX_LoadTexObj(GXTexObj *obj, u8 mapid);
```

Loads the state describing a texture into one of eight hardware register sets.

Before this happens, the texture object *obj* should be initialized using [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci). The *id* parameter refers to the texture state register set. Once loaded, the texture can be used in any Texture Environment (TEV) stage using [`GX_SetTevOrder()`](#gx_settevorder).

> [!NOTE]
> This function will call the functions set by [`GX_SetTexRegionCallback()`](#gx_settexregioncallback) (and [`GX_SetTlutRegionCallback()`](#gx_settlutregioncallback) if the texture is color-index format) to obtain the texture regions associated with this texture object. These callbacks are set to default functions by [`GX_Init()`](#gx_init).

> [!WARNING]
> If the texture is a color-index texture, you **must** load the associated TLUT (using [`GX_LoadTlut()`](#gx_loadtlut)) before calling [`GX_LoadTexObj()`](#gx_loadtexobj).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `mapid` | [texture map slot](gx-constants.md#texture-map-slot), `GX_TEXMAP0` to `GX_TEXMAP7` only |

### GX_LoadTlut

**Changed from libogc**

```c
void GX_LoadTlut(const GXTlutObj *obj, u32 tlut_name);
```

In libogc:

```c
void GX_LoadTlut(GXTlutObj *obj, u32 tlut_name);
```

Copies a Texture Look-Up Table (TLUT) from main memory to Texture Memory (TMEM).

The *tlut_name* parameter is the name of a pre-allocated area of TMEM. The callback function set by [`GX_SetTlutRegionCallback()`](#gx_settlutregioncallback) converts the *tlut_name* into a [`GXTlutRegion`](#gxtlutregion) pointer. The TLUT is loaded in the TMEM region described by this pointer. The TLUT object *obj* describes the location of the TLUT in main memory, the TLUT format, and the TLUT size. *obj* should have been previously initialized using [`GX_InitTlutObj()`](#gx_inittlutobj).

> [!NOTE]
> [`GX_Init()`](#gx_init) sets a default callback to convert *tlut_names* from [TLUT name](gx-constants.md#tlut-name) to [`GXTlutRegion`](#gxtlutregion) pointers. The default configuration of TMEM has 20 TLUTs, 16 each 256 entries by 16 bits, and 4 each 1k entries by 16 bits. This configuration can be overriden by calling [`GX_InitTlutRegion()`](#gx_inittlutregion) and [`GX_InitTexCacheRegion()`](#gx_inittexcacheregion) to allocate TMEM. Then you can define your own region allocation scheme using [`GX_SetTlutRegionCallback()`](#gx_settlutregioncallback) and [`GX_SetTexRegionCallback()`](#gx_settexregioncallback).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a TLUT object; application must allocate this |
| `tlut_name` | [TLUT name](gx-constants.md#tlut-name) |

### GX_LoadTexObjPreloaded

**Changed from libogc**

```c
void GX_LoadTexObjPreloaded(
    const GXTexObj *obj,
    const GXTexRegion *region,
    u8 mapid
);
```

In libogc:

```c
void GX_LoadTexObjPreloaded(GXTexObj *obj, GXTexRegion *region, u8 mapid);
```

Loads the state describing a preloaded texture into one of eight hardware register sets.

Before this happens, the texture object *obj* should be initialized using [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci). The *mapid* parameter refers to the texture state register set. The texture should be loaded beforehand using [`GX_PreloadEntireTexture()`](#gx_preloadentiretexture). Once loaded, the texture can be used in any Texture Environment (TEV) stage using [`GX_SetTevOrder()`](#gx_settevorder).

> [!NOTE]
> [`GX_Init()`](#gx_init) initially calls [`GX_SetTevOrder()`](#gx_settevorder) to make a simple texture pipeline that associates `GX_TEXMAP0` with `GX_TEVSTAGE0`, `GX_TEXMAP1` with `GX_TEVSTAGE1`, etc.

> [!NOTE]
> [`GX_LoadTexObjPreloaded()`](#gx_loadtexobjpreloaded) will not call the functions set by [`GX_SetTexRegionCallback()`](#gx_settexregioncallback) (and [`GX_SetTlutRegionCallback()`](#gx_settlutregioncallback) if the texture is color index format) because the region is set explicitly; however, these callback functions must be aware of all regions that are preloaded. The default callbacks set by [`GX_Init()`](#gx_init) assume there are no preloaded regions.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `region` | ptr to a region object that describes an area of texture memory |
| `mapid` | [texture map slot](gx-constants.md#texture-map-slot) for reference in a TEV stage |

### GX_PreloadEntireTexture

**Changed from libogc**

```c
void GX_PreloadEntireTexture(const GXTexObj *obj, const GXTexRegion *region);
```

In libogc:

```c
void GX_PreloadEntireTexture(GXTexObj *obj, GXTexRegion *region);
```

Loads a given texture from DRAM into the texture memory.

Accesses to this texture will bypass the texture cache tag look-up and instead read the texels directly from texture memory. The texture region must be the same size as the texture (see [`GX_InitTexPreloadRegion()`](#gx_inittexpreloadregion)).

> [!NOTE]
> This function loads the texture into texture memory, but to use it as a source for the Texture Environment (TEV) unit, you must first call [`GX_LoadTexObjPreloaded()`](#gx_loadtexobjpreloaded). The default configuration (as set by [`GX_Init()`](#gx_init)) of texture memory has no preloaded regions, so you must install your own region allocator callbacks using [`GX_SetTexRegionCallback()`](#gx_settexregioncallback) and [`GX_SetTlutRegionCallback()`](#gx_settlutregioncallback).

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to object describing the texture to laod |
| `region` | TMEM texture region to load the texture into |

### GX_InitTlutObj

```c
void GX_InitTlutObj(GXTlutObj *obj, void *lut, u8 fmt, u16 entries);
```

Initializes a Texture Look-Up Table (TLUT) object.

The TLUT object describes the location of the TLUT in main memory, its format and the number of entries. The TLUT in main memory described by this object can be loaded into a TLUT allocated in the texture memory using the [`GX_LoadTlut()`](#gx_loadtlut) function.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a TLUT object |
| `lut` | ptr to look-up table data; must be 32B aligned |
| `fmt` | format of the entries in the TLUt; `GX_TL_IA8`, `GX_TL_RGB565` or `GX_TL_RGB5A3` |
| `entries` | number of entries in this table; maximum is 16,384 |

### GX_InitTlutObjData

**New in libogc2**

```c
void GX_InitTlutObjData(GXTlutObj *obj, void *lut);
```

### GX_InitTlutRegion

```c
void GX_InitTlutRegion(GXTlutRegion *region, u32 tmem_addr, u8 tlut_sz);
```

Initializes a Texture Look-Up Table (TLUT) region object.

> [!NOTE]
> [`GX_Init()`](#gx_init) creates default TLUT regions, so the application does not need to call this function unless a new configuration of Texture Memory is desired. In that case, the application should also set a new TLUT region allocator using [`GX_SetTlutRegionCallback()`](#gx_settlutregioncallback).

| Parameter | Meaning |
| --- | --- |
| `region` | obj ptr to a TLUT region struct; application must allocate this |
| `tmem_addr` | location of the TLU in TMEM; ptr must be aligned to table size |
| `tlut_sz` | size of the table |

### GX_InitTexObjLOD

```c
void GX_InitTexObjLOD(
    GXTexObj *obj,
    u8 minfilt,
    u8 magfilt,
    f32 minlod,
    f32 maxlod,
    f32 lodbias,
    u8 biasclamp,
    u8 edgelod,
    u8 maxaniso
);
```

Sets texture Level Of Detail (LOD) controls explicitly for a texture object.

It is the application's responsibility to provide memory for a texture object. When initializing a texture object using [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci), this information is set to default values based on the mipmap flag. This function allows the programmer to override those defaults.

> [!NOTE]
> This function should be called after [`GX_InitTexObj()`](#gx_inittexobj) or [`GX_InitTexObjCI()`](#gx_inittexobjci) for a particular texture object.

> [!NOTE]
> Setting *biasclamp* prevents over-biasing the LOD when the polygon is perpendicular to the view direction.

> [!NOTE]
> *edgelod* should be set if *biasclamp* is set or *maxaniso* is set to `GX_ANISO_2` or `GX_ANISO_4`.

> [!NOTE]
> Theoretically, there is no performance difference amongst various magnification/minification filter settings except `GX_LIN_MIP_LIN` filter with `GX_TF_RGBA8` texture format which takes twice as much as other formats. However, this argument is assuming an environment where texture cache always hits. On real environments, you will see some performance differences by changing filter modes (especially minification filter) because cache-hit ratio changes according to which filter mode is being used.

| Parameter | Meaning |
| --- | --- |
| `obj` | ptr to a texture object |
| `minfilt` | [Texture filter types](gx-constants.md#texture-filter-types) to use when the texel/pixel ratio is \>= 1.0 |
| `magfilt` | [Texture filter types](gx-constants.md#texture-filter-types) to use when the texel/pixel ratio is \< 1.0; use only `GX_NEAR` or `GX_LINEAR` |
| `minlod` | minimum LOD value from 0.0 - 10.0 inclusive |
| `maxlod` | maximum LOD value from 0.0 - 10.0 inclusive |
| `lodbias` | bias to add to computed LOD value |
| `biasclamp` | if `GX_ENABLE`, clamp (LOD+lodbias) so that it is never less than the minimum extent of the pixel projected in texture space |
| `edgelod` | if `GX_ENABLE`, compute LOD using adjacent texels |
| `maxaniso` | [Maximum anisotropy filter control](gx-constants.md#maximum-anisotropy-filter-control) to use |

### GX_SetTexCoordScaleManually

```c
void GX_SetTexCoordScaleManually(u8 texcoord, u8 enable, u16 ss, u16 ts);
```

Overrides the automatic texture coordinate scaling (based upon the associated map size) and lets one manually assign the scale values that are used for a given *texcoord*.

Setting the *enable* parameter to `GX_TRUE` gives this behavior. The given *texcoord* retains these manual scale values until this function is called again. This function is also used to return a given texture coordinate back to normal, automatic scaling (by setting *enable* to `GX_FALSE`).

> [!NOTE]
> A texture coordinate is scaled after being computed by the relevant texgen and before the actual texture lookup Normally, the scale value is set according to the texture map that is associated with the texcoord by [`GX_SetTevOrder()`](#gx_settevorder). However, there are certain cases where a different scale value is desirable. One such case is when using indirect tiled textures (see [`GX_SetTevIndTile()`](#gx_settevindtile)).

| Parameter | Meaning |
| --- | --- |
| `texcoord` | the [texture coordinate slot](gx-constants.md#texture-coordinate-slot) being changed |
| `enable` | if `GX_TRUE`, scale will be set manually, otherwise set automatically and *ss* and *ts* ignored |
| `ss` | manual scale value for the S component of the coordinate |
| `ts` | manual scale value for the T component of the coordinate |

### GX_SetTexCoordCylWrap

```c
void GX_SetTexCoordCylWrap(u8 texcoord, u8 s_enable, u8 t_enable);
```

### GX_SetTexCoordBias

```c
void GX_SetTexCoordBias(u8 texcoord, u8 s_enable, u8 t_enable);
```

Sets the texture coordinate bias of a particular texture.

Range bias is used with texture coordinates applied in `GX_REPEAT` wrap mode in order to increase the precision of texture coordinates that spread out over a large range. The texture coordinate values for a primitive are biased (by an equal integer) towards zero early in the graphics pipeline, thus preserving bits for calculation later in the pipe. Since the coordinates are repeated, this bias by an integer should have no effect upon the actual appearance of the texture.

> [!NOTE]
> Texture coordinate range bias is something that is normally set automatically by the GX API (during [`GX_Begin()`](#gx_begin)); however, when a texture coordinate is being scaled manually (by using [`GX_SetTexCoordScaleManually()`](#gx_settexcoordscalemanually)), the associated bias is no longer modified by GX. Thus, [`GX_SetTexCoordBias()`](#gx_settexcoordbias) allows the bias to be changed while a texture coordinate is being manually controlled.

| Parameter | Meaning |
| --- | --- |
| `texcoord` | [texture coordinate slot](gx-constants.md#texture-coordinate-slot) being changed |
| `s_enable` | enable or disable range bias in the S direction with `GX_ENABLE`/`GX_DISABLE` |
| `t_enable` | enable or disable range bias in the T direction with `GX_ENABLE`/`GX_DISABLE` |

### GX_SetTexRegionCallback

```c
GXTexRegionCallback GX_SetTexRegionCallback(GXTexRegionCallback cb);
```

Sets the callback function called by [`GX_LoadTexObj()`](#gx_loadtexobj) to obtain an available texture region.

[`GX_Init()`](#gx_init) calls this function to set a default region-assignment policy. A programmer can override this default region assignment by implementing his own callback function. A pointer to the texture object and the texture map ID that are passed to [`GX_LoadTexObj()`](#gx_loadtexobj) are provided to the callback function.

| Parameter | Meaning |
| --- | --- |
| `cb` | ptr to a function that takes a pointer to a [`GXTexObj`](#gxtexobj) and a [texture map slot](gx-constants.md#texture-map-slot) as a parameter and returns a pointer to a [`GXTexRegion`](#gxtexregion). |

**Returns** pointer to the previously set callback

### GX_SetTlutRegionCallback

```c
GXTlutRegionCallback GX_SetTlutRegionCallback(GXTlutRegionCallback cb);
```

Sets the callback function called by [`GX_LoadTlut()`](#gx_loadtlut) to find the region into which to load the TLUT.

[`GX_LoadTexObj()`](#gx_loadtexobj) will also call *cb* to obtain the Texture Look-up Table (TLUT) region when the texture forma is color-index.

[`GX_Init()`](#gx_init) calls [`GX_SetTlutRegionCallback()`](#gx_settlutregioncallback) to set a default TLUT index-to-region mapping. The name for the TLUT from the texture object is provided as an argument to the callback. The callback should return a pointer to the [`GXTlutRegion`](#gxtlutregion) for this TLUT index.

> [!NOTE]
> For a given *tlut_name* (in the [`GXTlutRegionCallback`](#gxtlutregioncallback) struct), *cb* must always return the same [`GXTlutRegion`](#gxtlutregion); this is because [`GX_LoadTlut()`](#gx_loadtlut) will initialize data into the [`GXTlutRegion`](#gxtlutregion) which [`GX_LoadTexObj()`](#gx_loadtexobj) will subsequently use.

| Parameter | Meaning |
| --- | --- |
| `cb` | ptr to a function that takes a [`u32`](gctypes.md#u32) TLUT name as a parameter and returns a pointer to a [`GXTlutRegion`](#gxtlutregion). |

**Returns** pointer to the previously set callback

### GX_InitLightPos

```c
void GX_InitLightPos(GXLightObj *lit_obj, f32 x, f32 y, f32 z);
```

Sets the position of the light in the light object.

The GameCube graphics hardware supports local diffuse lights. The position of the light should be in the same space as a transformed vertex position (i.e., view space).

> [!NOTE]
> Although the hardware doesn't support parallel directional diffuse lights, it is possible to get "almost parallel" lights by setting sufficient large values to position parameters (x, y and z) which makes the light position very far away from objects to be lit and all rays considered almost parallel.

> [!NOTE]
> The memory for the light object must be allocated by the application; this function does not load any hardware registers directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to the light object |
| `x` | X coordinate to place the light at |
| `y` | Y coordinate to place the light at |
| `z` | Z coordinate to place the light at |

### GX_InitLightColor

```c
void GX_InitLightColor(GXLightObj *lit_obj, GXColor col);
```

Sets the color of the light in the light object.

> [!NOTE]
> The memory for the light object should be allocated by the application; this function does not load any hardware register directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to the light object |
| `col` | color to set the light to |

### GX_InitLightDir

```c
void GX_InitLightDir(GXLightObj *lit_obj, f32 nx, f32 ny, f32 nz);
```

Sets the direction of a light in the light object.

This direction is used when the light object is used as spotlight or a specular light (see the *attn_fn* parameter of [`GX_SetChanCtrl()`](#gx_setchanctrl)).

> [!NOTE]
> The coordinate space of the light normal should be consistent with a vertex normal transformed by a normal matrix; i.e., it should be transformed to view space.

> [!NOTE]
> This function does not set the direction of parallel directional diffuse lights. If you want parallel diffuse lights, you may put the light position very far from every objects to be lit. (See [`GX_InitLightPos()`](#gx_initlightpos) and [`GX_SetChanCtrl()`](#gx_setchanctrl))

> [!NOTE]
> The memory for the light object must be allocated by the application; this function does not load any hardware registers. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to the light object |
| `nx` | X coordinate of the light normal |
| `ny` | Y coordinate of the light normal |
| `nz` | Z coordinate of the light normal |

### GX_LoadLightObj

```c
void GX_LoadLightObj(const GXLightObj *lit_obj, u8 lit_id);
```

Loads a light object into a set of hardware registers associated with a [Light ID](gx-constants.md#light-id).

This function copies the light object data into the graphics FIFO through the CPU write-gather buffer mechanism. This guarantees that the light object is coherent with the CPU cache.

> [!NOTE]
> The light object must have been initialized first using the necessary GX_InitLight\*() functions.

> [!NOTE]
> Another way to load a light object is with [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to the light object to load |
| `lit_id` | [Light ID](gx-constants.md#light-id) to load this light into |

### GX_LoadLightObjIdx

```c
void GX_LoadLightObjIdx(u32 litobjidx, u8 litid);
```

Instructs the GP to fetch the light object at *ltobjindx* from an array.

The light object is retrieved from the array to which `GX_SetArray(GX_VA_LIGHTARRAY, ...)` points. Then it loads the object into the hardware register associated with [Light ID](gx-constants.md#light-id).

> [!NOTE]
> Data flows directly from the array in DRAM to the GP; therefore, the light object data may not be coherent with the CPU's cache. The application is responsible for storing the light object data from the CPU cache (using [`DCStoreRange()`](cache.md#dcstorerange)) before calling [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `litobjidx` | index to a light object |
| `litid` | [Light ID](gx-constants.md#light-id) to load this light into |

### GX_InitLightDistAttn

```c
void GX_InitLightDistAttn(
    GXLightObj *lit_obj,
    f32 ref_dist,
    f32 ref_brite,
    u8 dist_fn
);
```

Sets coefficients for distance attenuation in a light object.

This function uses three easy-to-control parameters instead of *k0*, *k1*, and *k2* in [`GX_InitLightAttn()`](#gx_initlightattn).

In this function, you can specify the brightness on an assumed reference point. The parameter *ref_distance* is distance between the light and the reference point. The parameter *ref_brite* specifies ratio of the brightness on the reference point. The value for *ref_dist* should be greater than 0 and that for *ref_brite* should be within 0 \< *ref_brite* \< 1, otherwise distance attenuation feature is turned off. The parameter *dist_fn* defines type of the brightness decreasing curve by distance; `GX_DA_OFF` turns distance attenuation feature off.

> [!NOTE]
> If you want more flexible control, it is better to use [`GX_InitLightAttn()`](#gx_initlightattn) and calculate appropriate coefficients.

> [!NOTE]
> This function sets parameters only for distance attenuation. Parameters for angular attenuation should be set by using [`GX_InitLightSpot()`](#gx_initlightspot) or [`GX_InitLightAttnA()`](#gx_initlightattna).

> [!NOTE]
> This function does not load any hardware registers directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to a light object |
| `ref_dist` | distance between the light and reference point |
| `ref_brite` | brightness of the reference point |
| `dist_fn` | [Brightness decreasing function](gx-constants.md#brightness-decreasing-function) to use |

### GX_InitLightAttn

```c
void GX_InitLightAttn(
    GXLightObj *lit_obj,
    f32 a0,
    f32 a1,
    f32 a2,
    f32 k0,
    f32 k1,
    f32 k2
);
```

Sts coefficients used in the lighting attenuation calculation in a given light object.

The parameters *a0*, *a1*, and *a2* are used for angular (spotlight) attenuation. The coefficients *k0*, *k1*, and *k2* are used for distance attenuation. The attenuation function is:

*atten* = *clamp0*(*a2^2* \* *aattn*^2 + *a1* \* *aattn* + *a0*) / (*k2* \* *d*^2 + *k1* \* *d* + *k0*)

where *aattn* is the cosine of the angle between the light direction and the vector from the light position to the vertex, and *d* is the distance from the light position to the vertex when the channel attenuation function is `GX_AF_SPOT`. The light color will be multiplied by the *atten* factor when the attenuation function for the color channel referencing this light is set to `GX_AF_SPOT` (see [`GX_SetChanCtrl()`](#gx_setchanctrl)).

> [!NOTE]
> The convenience function [`GX_InitLightSpot()`](#gx_initlightspot) can be used to set the angle attenuation coefficents based on several spot light types. The convenience function [`GX_InitLightDistAttn()`](#gx_initlightdistattn) can be used to set the distance attenuation coefficients using one of several common attenuation functions.

> [!NOTE]
> The convenience macro [`GX_InitLightShininess()`](#gx_initlightshininess) can be used to set the attenuation parameters for specular lights.

> [!NOTE]
> When the channel attenuation function is set to `GX_AF_SPEC`, the *aattn* and *d* parameter are equal to the dot product of the eye-space vertex normal and the half-angle vector set by [`GX_InitSpecularDir()`](#gx_initspeculardir).

> [!NOTE]
> This function does not load any hardware registers directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to a light object |
| `a0` | angle attenuation coefficient |
| `a1` | angle attenuation coefficient |
| `a2` | angle attenuation coefficient |
| `k0` | distance attenuation coefficient |
| `k1` | distance attenuation coefficient |
| `k2` | distance attenuation coefficient |

### GX_InitLightAttnA

```c
void GX_InitLightAttnA(GXLightObj *lit_obj, f32 a0, f32 a1, f32 a2);
```

Sets coefficients used in the lighting angle attenuation calculation in a given light object.

The parameters *a0*, *a1*, and *a2* are used for angular (spotlight) attenuation. The attenuation function is:

*atten* = *clamp0*(*a2^2* \* *cos(theta)*^2 + *a1* \* *cos(theta)* + *a0*) / (*k2* \* *d*^2 + *k1* \* *d* + *k0*)

where *cos(theta)* is the cosine of the angle between the light normal and the vector from the light position to the vertex, and *d* is the distance from the light position to the vertex. The *k0-2 coefficients* can be set using [`GX_InitLightAttnK()`](#gx_initlightattnk). You can set both the *a0-2 and* *k0-2 coefficients* can be set using [`GX_InitLightAttn()`](#gx_initlightattn). The light color will be multiplied by the *atten* factor when the attenuation function for the color channel referencing this light is set to `GX_AF_SPOT` (see [`GX_SetChanCtrl()`](#gx_setchanctrl)).

> [!NOTE]
> The convenience function [`GX_InitLightSpot()`](#gx_initlightspot) can be used to set the angle attenuation coefficents based on several spot light types. The convenience function [`GX_InitLightDistAttn()`](#gx_initlightdistattn) can be used to set the distance attenuation coefficients using one of several common attenuation functions.

> [!NOTE]
> This function does not load any hardware registers directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to a light object |
| `a0` | angle attenuation coefficient |
| `a1` | angle attenuation coefficient |
| `a2` | angle attenuation coefficient |

### GX_InitLightAttnK

```c
void GX_InitLightAttnK(GXLightObj *lit_obj, f32 k0, f32 k1, f32 k2);
```

Sets coefficients used in the lighting distance attenuation calculation in a given light object.

The coefficients *k0*, *k1*, and *k2* are used for distance attenuation. The attenuation function is:

*atten* = *clamp0*(*a2^2* \* *cos(theta)*^2 + *a1* \* *cos(theta)* + *a0*) / (*k2* \* *d*^2 + *k1* \* *d* + *k0*)

where *cos(theta)* is the cosine of the angle between the light normal and the vector from the light position to the vertex, and *d* is the distance from the light position to the vertex. The *a0-2 coefficients* can be set using [`GX_InitLightAttnA()`](#gx_initlightattna). You can set both the *a0-2 and* *k0-2 coefficients* can be set using [`GX_InitLightAttn()`](#gx_initlightattn). The light color will be multiplied by the *atten* factor when the attenuation function for the color channel referencing this light is set to `GX_AF_SPOT` (see [`GX_SetChanCtrl()`](#gx_setchanctrl)).

> [!NOTE]
> The convenience function [`GX_InitLightSpot()`](#gx_initlightspot) can be used to set the angle attenuation coefficents based on several spot light types. The convenience function [`GX_InitLightDistAttn()`](#gx_initlightdistattn) can be used to set the distance attenuation coefficients using one of several common attenuation functions.

> [!NOTE]
> Note that this function does not load any hardware registers directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to a light object |
| `k0` | distance attenuation coefficient |
| `k1` | distance attenuation coefficient |
| `k2` | distance attenuation coefficient |

### GX_InitSpecularDirHA

```c
void GX_InitSpecularDirHA(
    GXLightObj *lit_obj,
    f32 nx,
    f32 ny,
    f32 nz,
    f32 hx,
    f32 hy,
    f32 hz
);
```

Sets the direction and half-angle vector of a specular light in the light object.

These vectors are used when the light object is used only as specular light. In contrast to [`GX_InitSpecularDir()`](#gx_initspeculardir), which caclulates half-angle vector automatically by assuming the view vector as (0, 0, 1), this function allows users to specify half-angle vector directly as input arguments. It is useful to do detailed control for orientation of highlights.

> [!NOTE]
> This function does not load any hardware registers. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

> [!NOTE]
> Other notes are similar to those described in [`GX_InitSpecularDir()`](#gx_initspeculardir).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to a light object |
| `nx` | X coordinate of the light normal |
| `ny` | Y coordinate of the light normal |
| `nz` | Z coordinate of the light normal |
| `hx` | X coordinate of half-angle |
| `hy` | Y coordinate of half-angle |
| `hz` | Z coordinate of half-angle |

### GX_InitSpecularDir

```c
void GX_InitSpecularDir(GXLightObj *lit_obj, f32 nx, f32 ny, f32 nz);
```

Sets the direction of a specular light in the light object.

This direction is used when the light object is used only as specular light. The coordinate space of the light normal should be consistent with a vertex normal transformed by a normal matrix; i.e., it should be transformed to view space.

> [!NOTE]
> This function should be used if and only if the light object is used as specular light. One specifies a specular light in [`GX_SetChanCtrl()`](#gx_setchanctrl) by setting the [Attenuation function](gx-constants.md#attenuation-function) to `GX_AF_SPEC`. Furthermore, one must not use [`GX_InitLightDir()`](#gx_initlightdir) or [`GX_InitLightPos()`](#gx_initlightpos) to set up a light object which will be used as a specular light since these functions will destroy the information set by [`GX_InitSpecularDir()`](#gx_initspeculardir). In contrast to diffuse lights (including spotlights) that are considered local lights, a specular light is a parallel light (i.e. the specular light is infinitely far away such that all the rays of the light are parallel), and thus one can only specify directional information.

> [!NOTE]
> This function does not load any hardware registers. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to a light object |
| `nx` | X coordinate of the light normal |
| `ny` | Y coordinate of the light normal |
| `nz` | Z coordinate of the light normal |

### GX_InitLightSpot

```c
void GX_InitLightSpot(GXLightObj *lit_obj, f32 cut_off, u8 spotfn);
```

Sets coefficients for angular (spotlight) attenuation in light object.

This function uses two easy-to-control parameters instead of *a0*, *a1*, and *a2* on [`GX_InitLightAttn()`](#gx_initlightattn).

The parameter *cut_off* specifies cutoff angle of the spotlight by degree. The spotlight works while the angle between the ray for a vertex and the light direction given by [`GX_InitLightDir()`](#gx_initlightdir) is smaller than this cutoff angle. The value for *cut_off* should be within 0 \< *cut_off* \<= 90.0, otherwise given light object doesn't become a spotlight.

The parameter *spotfn* defines type of the illumination distribution within cutoff angle. The value `GX_SP_OFF` turns spotlight feature off even if color channel setting is using `GX_AF_SPOT` (see [`GX_SetChanCtrl()`](#gx_setchanctrl)).

> [!NOTE]
> This function can generate only some kind of simple spotlights. If you want more flexible control, it is better to use [`GX_InitLightAttn()`](#gx_initlightattn) and calculate appropriate coefficients.

> [!NOTE]
> This function sets parameters only for angular attenuation. Parameters for distance attenuation should be set by using [`GX_InitLightDistAttn()`](#gx_initlightdistattn) or [`GX_InitLightAttnK()`](#gx_initlightattnk).

> [!NOTE]
> This function does not load any hardware registers directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lit_obj` | ptr to a light object |
| `cut_off` | cutoff angle of the spotlight, in degrees |
| `spotfn` | [Spot illumination distribution function](gx-constants.md#spot-illumination-distribution-function) to use for this light |

### GX_GetOverflowCount

```c
u32 GX_GetOverflowCount(void);
```

### GX_ResetOverflowCount

```c
u32 GX_ResetOverflowCount(void);
```

### GX_GetCurrentGXThread

```c
lwp_t GX_GetCurrentGXThread(void);
```

Returns the current GX thread.

The current GX thread should be the thread that is currently responsible for generating graphics data. By default, the GX thread is the thread that invoked [`GX_Init()`](#gx_init); however, it may be changed by calling [`GX_SetCurrentGXThread()`](#gx_setcurrentgxthread).

> [!NOTE]
> When graphics data is being generated in immediate mode (that is, the CPU FIFO = GP FIFO, and the GP is actively consuming data), the high watermark may be triggered. When this happens, the high watermark interrupt handler will suspend the GX thread, thus preventing any further graphics data from being generated. The low watermark interrupt handler will resume the thread.

**Returns** the current GX thread

### GX_SetCurrentGXThread

```c
lwp_t GX_SetCurrentGXThread(void);
```

Sets the current GX thread to the calling thread.

The new thread should be the thread that will be responsible for generating graphics data. By default, the GX thread is the thread that invoked [`GX_Init()`](#gx_init); however, it may be changed by calling this function.

> [!NOTE]
> It is a programming error to change GX thread while the current GX thread is suspended by a high water mark interrupt. This indicates that you have two threads about to generate GX data.

> [!NOTE]
> When graphics data is being generated in immediate mode (that is, the CPU FIFO = GP FIFO, and the GP is actively consuming data), the high watermark may be triggered. When this happens, the high watermark interrupt handler will suspend the GX thread, thus preventing any further graphics data from being generated. The low watermark interrupt handler will resume the thread.

**Returns** the previous GX thread ID

### GX_RestoreWriteGatherPipe

```c
void GX_RestoreWriteGatherPipe(void);
```

Restores the write-gather pipe.

The CPU fifo that was attached at the time [`GX_RedirectWriteGatherPipe()`](#gx_redirectwritegatherpipe) was called will be re-attached. If there is data pending in the write gather pipe (e.g. if the amount of data written was not a multiple of 32 bytes), the data will be padded with zeroes and flushed out.

> [!WARNING]
> This function must be called between successive calls to [`GX_RedirectWriteGatherPipe()`](#gx_redirectwritegatherpipe).

### GX_SetGPMetric

```c
void GX_SetGPMetric(u32 perf0, u32 perf1);
```

Sets two performance metrics to measure in the GP.

perf0 and perf1 are set to measure. The initial metrics measured are `GX_PERF0_NONE` and `GX_PERF1_NONE`, which return counts of zero for the first call to [`GX_ReadGPMetric()`](#gx_readgpmetric).

Each performance counter has a unique set of events or ratios that it can count. In some cases the same metric can be counted using both counters, for example `GX_PERF0_VERTICES` and `GX_PERF1_VERTICES`. Ratios (the metric name ends in `_RATIO`) are multiplied by 1000 (1000 = all misses/clips, etc., 0 = no misses/clips, etc.).

> [!NOTE]
> [`GX_ReadGPMetric()`](#gx_readgpmetric) and [`GX_ClearGPMetric()`](#gx_cleargpmetric) can be used in the callback associated with the draw sync interrupt (see [`GX_SetDrawSyncCallback()`](#gx_setdrawsynccallback)). This function should not be used in the draw sync callback because it will insert tokens in the GP command stream at random times.

> [!WARNING]
> This function reads results from CPU-accessible registers in the GP, therefore, this command *must not* be used in a display list. In addition, the performance counters in some cases are triggered by sending tokens through the Graphics FIFO to the GP. This implies that the function should only be used in immediate mode (when the Graphics FIFO is connected to the CPU and the GP at the same time). It may also be necessary to send a draw sync token using [`GX_SetDrawSync()`](#gx_setdrawsync) or call [`GX_SetDrawDone()`](#gx_setdrawdone) after [`GX_ReadGPMetric()`](#gx_readgpmetric) to ensure that the state has actually been processed by the GP.

| Parameter | Meaning |
| --- | --- |
| `perf0` | [Performance counter 0 metric](gx-constants.md#performance-counter-0-metric) to measure |
| `perf1` | [Performance counter 1 metric](gx-constants.md#performance-counter-1-metric) to measure |

### GX_ClearGPMetric

```c
void GX_ClearGPMetric(void);
```

Clears the two virtual GP performance counters to zero.

> [!NOTE]
> The counter's function is set using [`GX_SetGPMetric()`](#gx_setgpmetric); the counter's value is read using [`GX_ReadGPMetric()`](#gx_readgpmetric). Consult these for more details.

> [!WARNING]
> This function resets CPU accessible counters, so it should **not** be used in a display list.

### GX_InitXfRasMetric

```c
void GX_InitXfRasMetric(void);
```

Initialize the transformation unit (XF) rasterizer unit (RAS) to take performance measurements.

> [!WARNING]
> This function should be avoided; use the GP performance metric functions instead.

### GX_ReadXfRasMetric

```c
void GX_ReadXfRasMetric(
    u32 *xfwaitin,
    u32 *xfwaitout,
    u32 *rasbusy,
    u32 *clks
);
```

Read performance metric values from the XF and RAS units.

> [!WARNING]
> This function should be avoided; use the GP performance metric functions instead.

> [!WARNING]
> The parameters for this function are a best guess based on names and existing code.

| Parameter | Meaning |
| --- | --- |
| `xfwaitin` | *Written to.* Number of clocks the XF has waited for data to arrive? |
| `xfwaitout` | *Written to.* Number of clocks the XF has waited to push finished data down? |
| `rasbusy` | *Written to.* Number of clocks the RAS has spent being busy? |
| `clks` | *Written to.* Clocks that have passed since last count reset? |

### GX_ReadClksPerVtx

```c
u32 GX_ReadClksPerVtx(void);
```

### GX_ClearVCacheMetric

```c
void GX_ClearVCacheMetric(void);
```

Clears the Vertex Cache performance counter.

This function clears the performance counter by sending a special clear token via the Graphics FIFO.

> [!NOTE]
> To set the metric for the counter, call [`GX_SetVCacheMetric()`](#gx_setvcachemetric); to read the counter value, call [`GX_ReadVCacheMetric()`](#gx_readvcachemetric).

### GX_ReadVCacheMetric

```c
void GX_ReadVCacheMetric(u32 *check, u32 *miss, u32 *stall);
```

Returns Vertex Cache performance counters.

Each call to this function resets the counter to zero. [`GX_SetVCacheMetric()`](#gx_setvcachemetric) sets the metric to be measured by the Vertex Cache performance counter.

> [!WARNING]
> This function reads CPU-accessible registers in the GP and so should not be called in a display list.

| Parameter | Meaning |
| --- | --- |
| `check` | *Written to.* total number of accesses to the vertex cache |
| `miss` | *Written to.* total number of cache misses to the vertex cache |
| `stall` | *Written to.* number of GP clocks that the vertex cache was stalled |

### GX_SetVCacheMetric

```c
void GX_SetVCacheMetric(u32 attr);
```

Sets the metric the Vertex Cache performance counter will measure.

It is possible to monitor a particular attribute or all attributes using *attr*.

> [!NOTE]
> To clear the counter, call [`GX_ClearVCacheMetric()`](#gx_clearvcachemetric); to read the counter value, call [`GX_ReadVCacheMetric()`](#gx_readvcachemetric).

| Parameter | Meaning |
| --- | --- |
| `attr` | [Vertex cache performance counter](gx-constants.md#vertex-cache-performance-counter) to measure |

### GX_ClearPixMetric

**New in libogc2**

```c
void GX_ClearPixMetric(void);
```

### GX_ReadPixMetric

**New in libogc2**

```c
void GX_ReadPixMetric(
    u32 *toppixin,
    u32 *toppixout,
    u32 *botpixin,
    u32 *botpixout,
    u32 *clrpixin,
    u32 *copyclks
);
```

### GX_GetGPStatus

```c
void GX_GetGPStatus(
    u8 *overhi,
    u8 *underlow,
    u8 *readIdle,
    u8 *cmdIdle,
    u8 *brkpt
);
```

Reads the current status of the GP.

*overhi* and *underlow* will indicate whether or not the watermarks have been reached. If the CPU and GP FIFOs are the same, then *overhi* will indicate whether or not the current GX thread is suspended. The value of *brkpt* can be used to determine if a breakpoint is in progress (i.e. GP reads are suspended; they are resumed by a call to [`GX_DisableBreakPt()`](#gx_disablebreakpt)). A callback can also be used to notify your application that the break point has been reached. (see [`GX_SetBreakPtCallback()`](#gx_setbreakptcallback))

| Parameter | Meaning |
| --- | --- |
| `overhi` | *Written to.* `GX_TRUE` if high watermark has been passed |
| `underlow` | *Written to.* `GX_TRUE` if low watermark has been passed |
| `readIdle` | *Written to.* `GX_TRUE` if the GP read unit is idle |
| `cmdIdle` | *Written to.* `GX_TRUE` if all commands have been flushed to XF |
| `brkpt` | *Written to.* `GX_TRUE` if FIFO has reached a breakpoint and GP reads have been stopped |

### GX_ReadGPMetric

```c
void GX_ReadGPMetric(u32 *cnt0, u32 *cnt1);
```

Returns the count of the previously set performance metrics.

> [!NOTE]
> The performance metrics can be set using [`GX_SetGPMetric()`](#gx_setgpmetric); the counters can be cleared using [`GX_ClearGPMetric()`](#gx_cleargpmetric).

> [!NOTE]
> [`GX_ReadGPMetric()`](#gx_readgpmetric) and [`GX_ClearGPMetric()`](#gx_cleargpmetric) can be used in the callback associated with the draw sync interrupt (see [`GX_SetDrawSyncCallback()`](#gx_setdrawsynccallback)). The function [`GX_SetGPMetric()`](#gx_setgpmetric) should **not** be used in the draw sync callback because it will insert tokens in the GP command stream at random times.

> [!WARNING]
> This function reads results from CPU-accessible registers in the GP, therefore, this command *must not* be used in a display list. It may also be necessary to send a draw sync token using [`GX_SetDrawSync()`](#gx_setdrawsync) or [`GX_SetDrawDone()`](#gx_setdrawdone) before [`GX_ReadGPMetric()`](#gx_readgpmetric) is called to ensure that the state has actually been processed by the GP.

| Parameter | Meaning |
| --- | --- |
| `cnt0` | *Written to.* current value of GP counter 0 |
| `cnt1` | *Written to.* current value of GP counter 1 |

### GX_ReadBoundingBox

```c
void GX_ReadBoundingBox(u16 *top, u16 *bottom, u16 *left, u16 *right);
```

Returns the bounding box of pixel coordinates that are drawn in the Embedded Framebuffer (EFB).

This function reads the bounding box values. [`GX_ClearBoundingBox()`](#gx_clearboundingbox) can be used reset the values of the bounding box.

> [!NOTE]
> Since the hardware can only test the bounding box in quads (2x2 pixel blocks), the result of this function may contain error of plus or minus 1 pixel. Also because of this, **left** and **top** are always even-numbered and **right** and **bottom** are always odd-numbered.

| Parameter | Meaning |
| --- | --- |
| `top` | *Written to.* uppermost line in the bounding box |
| `bottom` | *Written to.* lowest line in the bounding box |
| `left` | *Written to.* leftmost pixel in the bounding box |
| `right` | *Written to.* rightmost pixel in the bounding box |

### GX_RedirectWriteGatherPipe

```c
volatile void *GX_RedirectWriteGatherPipe(void *ptr);
```

Temporarily points the CPU's write-gather pipe at a new location.

After calling this function, subsequent writes to the address returned by this function (or the [`WGPipe`](#wgpipe) union) will be gathered and sent to a destination buffer. The write pointer is automatically incremented by the GP. The write gather pipe can be restored by calling [`GX_RestoreWriteGatherPipe()`](#gx_restorewritegatherpipe). This function cannot be called between a [`GX_Begin()`](#gx_begin)/GX_End() pair.

> [!NOTE]
> The destination buffer, referred to by *ptr*, must be 32 byte aligned. The amount of data written should also be 32-byte aligned. If it is not, zeroes will be added to pad the destination buffer to 32 bytes. No part of the destination buffer should be modified inside the CPU caches - this may introduce cache incoherency problems.

> [!NOTE]
> The write gather pipe is one of the fastest ways to move data out of the CPU (the other being the locked cache DMA). In general, you are compute-bound when sending data from the CPU.

> [!NOTE]
> This function is cheaper than trying to create a fake CPU fifo around a destination buffer, which requires calls to [`GX_SetCPUFifo()`](#gx_setcpufifo), [`GX_InitFifoBase()`](#gx_initfifobase), etc. This function performs very light weight state saves by assuming that the CPU and GP FIFOs never change.

> [!WARNING]
> **No GX commands can be called until the write gather pipe is restored. You MUST call GX_RestoreWriteGatherPipe() before calling this function again, or else the final call to restore the pipe will fail.**

| Parameter | Meaning |
| --- | --- |
| `ptr` | to destination buffer, 32-byte aligned |

**Returns** real address of the write-gather "port". All writes to this address will be gathered by the CPU write gather pipe. You may also use the [`WGPipe`](#wgpipe) union. If you do not use the [`WGPipe`](#wgpipe) union, ensure that your local variable is volatile.

## Macros

### GX_InitLightPosv

```c
#define GX_InitLightPosv(lo, vec) (GX_InitLightPos((lo), *(f32*)(vec), *((f32*)(vec)+1), *((f32*)(vec)+2)))
```

Sets the position of the light in the light object using a vector structure.

> [!NOTE]
> The GameCube graphics hardware supports local diffuse lights. The position of the light should be in the same space as a transformed vertex position (i.e. view space).

> [!NOTE]
> The memory for the light object must be allocated by the application; this function does not load any hardware registers directly. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

| Parameter | Meaning |
| --- | --- |
| `lo` | ptr to the light object |
| `vec` | struct or array of three values for the position |

### GX_InitLightDirv

```c
#define GX_InitLightDirv(lo, vec) (GX_InitLightDir((lo), *(f32*)(vec), *((f32*)(vec)+1), *((f32*)(vec)+2)))
```

Sets the direction of a light in the light object using a vector structure.

This direction is used when the light object is used as a spotlight or a specular light, see the *attn_fn* parameter of [`GX_SetChanCtrl()`](#gx_setchanctrl).

> [!NOTE]
> The memory for the light object must be allocated by the application; this function does not load any hardware registers. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

> [!NOTE]
> The coordinate space of the light normal should be consistent with a vertex normal transformed by a normal matrix; i.e., it should be transformed to view space.

> [!NOTE]
> This function does not set the direction of parallel lights.

| Parameter | Meaning |
| --- | --- |
| `lo` | ptr to the light object |
| `vec` | struct or array of three values for the direction |

### GX_InitSpecularDirv

```c
#define GX_InitSpecularDirv(lo, vec) (GX_InitSpecularDir((lo), *(f32*)(vec), *((f32*)(vec)+1), *((f32*)(vec)+2)))
```

Sets the direction of a specular light in the light object using a vector.

This direction is used when the light object is used only as specular light.

> [!NOTE]
> The memory for the light object must be allocated by the application; this function does not load any hardware registers. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

> [!NOTE]
> The coordinate space of the light normal should be consistent with a vertex normal transformed by a normal matrix; i.e., it should be transformed to view space.

> [!WARNING]
> This function should be used if and only if the light object is used as specular light. One specifies a specular light in [`GX_SetChanCtrl()`](#gx_setchanctrl) by setting *attn_fn* to `GX_AF_SPEC`. Furthermore, one must not use [`GX_InitLightDir()`](#gx_initlightdir) or [`GX_InitLightPos()`](#gx_initlightpos) to set up a light object which will be used as a specular light since these functions will destroy the information set by [`GX_InitSpecularDir()`](#gx_initspeculardir). In contrast to diffuse lights (including spotlights) that are considered *local* lights, a specular light is a *parallel* light (i.e. the specular light is infinitely far away such that all the rays of the light are parallel), and thus one can only specify directional information.

| Parameter | Meaning |
| --- | --- |
| `lo` | ptr to the light object |
| `vec` | struct or array of three values for the direction |

### GX_InitSpecularDirHAv

```c
#define GX_InitSpecularDirHAv(lo, vec0, vec1)
```

Sets the direction and half-angle vector of a specular light in the light object using a vector.

These vectors are used when the light object is used only as specular light.

> [!NOTE]
> The memory for the light object must be allocated by the application; this function does not load any hardware registers. To load a light object into a hardware light, use [`GX_LoadLightObj()`](#gx_loadlightobj) or [`GX_LoadLightObjIdx()`](#gx_loadlightobjidx).

> [!NOTE]
> In contrast to [`GX_InitSpecularDirv()`](#gx_initspeculardirv), which caclulates half-angle vector automatically by assuming the view vector as (0,0,1), this function allows users to specify half-angle vector directly as input arguments. It is useful to do detailed control for orientation of highlights.

> [!NOTE]
> Other notes are similar to that described in [`GX_InitSpecularDirv()`](#gx_initspeculardirv).

| Parameter | Meaning |
| --- | --- |
| `lo` | ptr to the light object |
| `vec0` | struct or array of three values for the direction |
| `vec1` | struct or array of three values for the half-angle |

### GX_InitLightShininess

```c
#define GX_InitLightShininess(lobj, shininess)
```

Sets *shininess* of a per-vertex specular light.

In reality, shininess is a property of the *material* being lit, not the light. However, in the Graphics Processor, the specular calculation is implemented by reusing the diffuse angle/distance attenuation function, so shininess is determined by the light attenuation parameters (see [`GX_InitLightAttn()`](#gx_initlightattn)). Note that the equation is attempting to approximate the function (N\*H)^shininess. Since the attenuation equation is only a ratio of quadratics, a true exponential function is not possible. To enable the specular calculation, you must set the attenuation parameter of the lighting channel to `GX_AF_SPEC` using [`GX_SetChanCtrl()`](#gx_setchanctrl).

| Parameter | Meaning |
| --- | --- |
| `lobj` | ptr to the light object |
| `shininess` | shininess parameter |

## Structures

### WGPipe

**Changed from libogc**

```c
typedef union _wgpipe {
    vu8 U8;
    vs8 S8;
    vu16 U16;
    vs16 S16;
    vu32 U32;
    vs32 S32;
    vf32 F32;
    vf64 F64;
} WGPipe;
```

In libogc:

```c
typedef union _wgpipe {
    vu8 U8;
    vs8 S8;
    vu16 U16;
    vs16 S16;
    vu32 U32;
    vs32 S32;
    vf32 F32;
} WGPipe;
```

### GXColor

```c
typedef struct _gx_color {
  u8 r;
  u8 g;
  u8 b;
    u8 a;
} GXColor;
```

Structure used to pass colors to some GX functions.

| Field | Meaning |
| --- | --- |
| `r` | Red color component. |
| `g` | Green color component. |
| `b` | Blue alpha component. |
| `a` | Alpha component. If a function does not use the alpha value, it is safely ignored. |

### GXColorS10

```c
typedef struct _gx_colors10 {
  s16 r;
  s16 g;
  s16 b;
    s16 a;
} GXColorS10;
```

Structure used to pass signed 10-bit colors to some GX functions.

| Field | Meaning |
| --- | --- |
| `r` | Red color component. |
| `g` | Green color component. |
| `b` | Blue color component. |
| `a` | Alpha component. If a function does not use the alpha value, it is safely ignored. |

### GXTexObj

```c
typedef struct _gx_texobj {
    u32 val[8];
} GXTexObj;
```

Object containing information about a texture.

This structure contains precompiled register state setting commands and data. The application must use the GX_InitTexObj\*() function to initialize or change this object. The proper size of the object is returned by

```c
sizeof(GXTexObj) 
```

but the internal data representation is not visible to the application.

### GXTlutObj

```c
typedef struct _gx_tlutobj {
    u32 val[3];
} GXTlutObj;
```

Object containing information on a TLUT.

This structure contains precompiled register state setting commands and data. The application must use the [`GX_InitTlutObj()`](#gx_inittlutobj) function to initialize or change this object. The proper size of the object is returned by

```c
sizeof(GXTlutObj) 
```

but the internal data representation is not visible to the application.

### GXTexRegion

```c
typedef struct _gx_texreg {
    u32 val[4];
} GXTexRegion;
```

Object containing information on a texture cache region.

This structure contains precompiled register state setting commands and data. The application must use the [`GX_InitTexCacheRegion()`](#gx_inittexcacheregion) function to initialize or change this object. The proper size of the object is returned by

```c
sizeof(GXTexRegion) 
```

but the internal data representation is not visible to the application.

### GXTlutRegion

```c
typedef struct _gx_tlutreg {
    u32 val[4];
} GXTlutRegion;
```

Object containing information on a TLUT cache region.

This structure contains precompiled register state setting commands and data. The application must use the [`GX_InitTlutRegion()`](#gx_inittlutregion) function to initialize or change this object. The proper size of the object is returned by

```c
sizeof(GXTlutRegion) 
```

but the internal data representation is not visible to the application.

### GXLightObj

```c
typedef struct _gx_litobj {
    u32 val[16];
} GXLightObj;
```

Object containing information on a light.

This structure contains precompiled register state setting commands and data. The application must use the GX_InitLight\*() functions to initialize or change this object. The proper size of the object is returned by

```c
sizeof(GXLightObj) 
```

but the internal data representation is not visible to the application.

### Vtx

```c
typedef struct _vtx {
    f32 x,y,z;
    u16 s,t;
    u32 rgba;
} Vtx;
```

### GXVtxDesc

```c
typedef struct {
    u8 attr;
    u8 type;
} GXVtxDesc;
```

Structure describing how a single vertex attribute will be referenced.

An array of these structures can be used to describe all the attributes in a vertex. The attribute `GX_VA_NULL` should be used to mark the end of the array.

| Field | Meaning |
| --- | --- |
| `attr` | [Vertex attribute array type](gx-constants.md#vertex-attribute-array-type) for this element. |
| `type` | [Vertex data input type](gx-constants.md#vertex-data-input-type) for this element. |

### GXVtxAttrFmt

```c
typedef struct {
    u32 vtxattr;
    u32 comptype;
    u32 compsize;
    u32 frac;
} GXVtxAttrFmt;
```

Structure describing the attribute format for one attribute.

An array of these structures can be used to describe the format of all attributes in a vertex. The attribute `GX_VA_NULL` should be used to mark the end of the array.

| Field | Meaning |
| --- | --- |
| `vtxattr` | [Vertex attribute array type](gx-constants.md#vertex-attribute-array-type) for this element. |
| `comptype` | [Attribute component type](gx-constants.md#attribute-component-type) for this element. |
| `compsize` | [Number of components in an attribute](gx-constants.md#number-of-components-in-an-attribute) for this element. |
| `frac` | Number of fractional bits for a fixed-point number. |

### GXFifoObj

```c
typedef struct {
    u8 pad[GX_FIFO_OBJSIZE];
} GXFifoObj;
```

Object describing a graphics FIFO.

This structure contains precompiled register state setting commands and data. The application must use the GX_InitFifo\*() functions to initialize or change this object. The proper size of the object is returned by

```c
sizeof(GXFifoObj) 
```

but the internal data representation is not visible to the application.

### GXTexReg

```c
typedef struct {
    u8 dummy[4];
} GXTexReg;
```

### GXFogAdjTbl

```c
typedef struct {
    u16 r[10];
} GXFogAdjTbl;
```

Fog range adjustment parameter table.

| Field | Meaning |
| --- | --- |
| `r` | u4.8 format range parameter. |

## Types

### GXBreakPtCallback

```c
typedef void(* GXBreakPtCallback) (void);
```

function pointer typedef for the GP breakpoint-token callback

### GXDrawDoneCallback

```c
typedef void(* GXDrawDoneCallback) (void);
```

function pointer typedef for the GP drawdone-token callback

### GXDrawSyncCallback

```c
typedef void(* GXDrawSyncCallback) (u16 token);
```

function pointer typedef for the drawsync-token callback

### GXTexRegionCallback

**Changed from libogc**

```c
typedef GXTexRegion *(* GXTexRegionCallback) (const GXTexObj *obj, u8 mapid);
```

In libogc:

```c
typedef GXTexRegion *(* GXTexRegionCallback) (GXTexObj *obj, u8 mapid);
```

function pointer typedef for the texture region callback

### GXTlutRegionCallback

```c
typedef GXTlutRegion *(* GXTlutRegionCallback) (u32 tlut_name);
```

function pointer typedef for the TLUT region callback

## Variables

| Name | Type |
| --- | --- |
| `wgPipe` | `WGPipe *const` |

## Not in libogc2

These are in libogc's `ogc/gx.h`, but not in libogc2.

- `GX_GetTexObjLOD()`
- `GX_GetTexObjFilterMode()`
