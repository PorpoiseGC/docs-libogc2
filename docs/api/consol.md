<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/consol.h . Do not edit: change the headers, or written/. -->

# ogc/consol.h

`#include <ogc/consol.h>`

Console subsystem.

**Compared with libogc:** 1 new, 2 changed.

## Functions

### CON_Init

**Changed from libogc**

```c
s32 CON_Init(
    void *framebuffer,
    int xstart,
    int ystart,
    int xres,
    int yres,
    int stride
);
```

In libogc:

```c
void CON_Init(
    void *framebuffer,
    int xstart,
    int ystart,
    int xres,
    int yres,
    int stride
);
```

Initializes the console subsystem with given parameters.

| Parameter | Meaning |
| --- | --- |
| `framebuffer` | pointer to the framebuffer used for drawing the characters |
| `xstart` | start position of the console output in pixel |
| `ystart` | start position of the console output in pixel |
| `xres` | size of the console in pixel |
| `yres` | size of the console in pixel |
| `stride` | size of one line of the framebuffer in bytes |

**Returns** 0 on success, \<0 on error

### CON_InitEx

```c
s32 CON_InitEx(
    GXRModeObj *rmode,
    s32 conXOrigin,
    s32 conYOrigin,
    s32 conWidth,
    s32 conHeight
);
```

Initialize stdout console.

| Parameter | Meaning |
| --- | --- |
| `rmode` | pointer to the video/render mode configuration |
| `conXOrigin` | starting pixel in X direction of the console output on the external framebuffer |
| `conYOrigin` | starting pixel in Y direction of the console output on the external framebuffer |
| `conWidth` | width of the console output 'window' to be drawn |
| `conHeight` | height of the console output 'window' to be drawn |

**Returns** 0 on success, \<0 on error

### CON_GetMetrics

```c
void CON_GetMetrics(int *cols, int *rows);
```

retrieve the columns and rows of the current console

| Parameter | Meaning |
| --- | --- |
| `cols` | *Written to.* number of columns and rows of the current console |
| `rows` | *Written to.* number of columns and rows of the current console |

### CON_GetPosition

```c
void CON_GetPosition(int *cols, int *rows);
```

retrieve the current cursor position of the current console

| Parameter | Meaning |
| --- | --- |
| `col` | *Written to.* current cursor position |
| `row` | *Written to.* current cursor position |

### CON_EnableGecko

**Changed from libogc**

```c
void CON_EnableGecko(s32 chan, bool safe);
```

In libogc:

```c
void CON_EnableGecko(int channel, int safe);
```

Enable or disable the USB Gecko console.

| Parameter | Meaning |
| --- | --- |
| `chan` | EXI channel, or -1 to disable the USB Gecko console |
| `safe` | If true, use safe mode (wait for peer) |

### CON_EnableBarnacle

**New in libogc2**

```c
void CON_EnableBarnacle(s32 chan, s32 dev);
```

Enable or disable the UART console.

| Parameter | Meaning |
| --- | --- |
| `chan` | EXI channel, or -1 to disable the UART console |
| `dev` | EXI device |

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `console_init` | `CON_Init` |
| `SYS_ConsoleInit` | `CON_InitEx` |
