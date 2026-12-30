<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/ipc.h . Do not edit: change the headers, or written/. -->

# ogc/ipc.h

`#include <ogc/ipc.h>`

**Compared with libogc:** 7 [no longer there](#not-in-libogc2).

## Functions

### __IPC_Reinitialize

```c
void __IPC_Reinitialize(void);
```

### iosCreateHeap

```c
s32 iosCreateHeap(s32 size);
```

### iosAlloc

```c
void *iosAlloc(s32 hid, s32 size);
```

### iosFree

```c
void iosFree(s32 hid, void *ptr);
```

### IPC_GetBufferLo

```c
void *IPC_GetBufferLo(void);
```

### IPC_GetBufferHi

```c
void *IPC_GetBufferHi(void);
```

### IPC_SetBufferLo

```c
void IPC_SetBufferLo(void *bufferlo);
```

### IPC_SetBufferHi

```c
void IPC_SetBufferHi(void *bufferhi);
```

### IOS_Open

```c
s32 IOS_Open(const char *filepath, u32 mode);
```

### IOS_OpenAsync

```c
s32 IOS_OpenAsync(
    const char *filepath,
    u32 mode,
    ipccallback ipc_cb,
    void *usrdata
);
```

### IOS_Close

```c
s32 IOS_Close(s32 fd);
```

### IOS_CloseAsync

```c
s32 IOS_CloseAsync(s32 fd, ipccallback ipc_cb, void *usrdata);
```

### IOS_Seek

```c
s32 IOS_Seek(s32 fd, s32 where, s32 whence);
```

### IOS_SeekAsync

```c
s32 IOS_SeekAsync(
    s32 fd,
    s32 where,
    s32 whence,
    ipccallback ipc_cb,
    void *usrdata
);
```

### IOS_Read

```c
s32 IOS_Read(s32 fd, void *buf, s32 len);
```

### IOS_ReadAsync

```c
s32 IOS_ReadAsync(
    s32 fd,
    void *buf,
    s32 len,
    ipccallback ipc_cb,
    void *usrdata
);
```

### IOS_Write

```c
s32 IOS_Write(s32 fd, const void *buf, s32 len);
```

### IOS_WriteAsync

```c
s32 IOS_WriteAsync(
    s32 fd,
    const void *buf,
    s32 len,
    ipccallback ipc_cb,
    void *usrdata
);
```

### IOS_Ioctl

```c
s32 IOS_Ioctl(
    s32 fd,
    s32 ioctl,
    void *buffer_in,
    s32 len_in,
    void *buffer_io,
    s32 len_io
);
```

### IOS_IoctlAsync

```c
s32 IOS_IoctlAsync(
    s32 fd,
    s32 ioctl,
    void *buffer_in,
    s32 len_in,
    void *buffer_io,
    s32 len_io,
    ipccallback ipc_cb,
    void *usrdata
);
```

### IOS_Ioctlv

```c
s32 IOS_Ioctlv(s32 fd, s32 ioctl, s32 cnt_in, s32 cnt_io, ioctlv *argv);
```

### IOS_IoctlvAsync

```c
s32 IOS_IoctlvAsync(
    s32 fd,
    s32 ioctl,
    s32 cnt_in,
    s32 cnt_io,
    ioctlv *argv,
    ipccallback ipc_cb,
    void *usrdata
);
```

### IOS_IoctlvFormat

```c
s32 IOS_IoctlvFormat(s32 hId, s32 fd, s32 ioctl, const char *format, ...);
```

### IOS_IoctlvFormatAsync

```c
s32 IOS_IoctlvFormatAsync(
    s32 hId,
    s32 fd,
    s32 ioctl,
    ipccallback usr_cb,
    void *usr_data,
    const char *format,
    ...
);
```

### IOS_IoctlvReboot

```c
s32 IOS_IoctlvReboot(
    s32 fd,
    s32 ioctl,
    s32 cnt_in,
    s32 cnt_io,
    ioctlv *argv
);
```

### IOS_IoctlvRebootBackground

```c
s32 IOS_IoctlvRebootBackground(
    s32 fd,
    s32 ioctl,
    s32 cnt_in,
    s32 cnt_io,
    ioctlv *argv
);
```

## Structures

### ioctlv

```c
typedef struct _ioctlv {
    void *data;
    u32 len;
} ioctlv;
```

## Types

### ipccallback

```c
typedef s32(* ipccallback) (s32 result, void *usrdata);
```

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `IPC_HEAP` | `-1` |
| `IPC_OPEN_NONE` | `0` |
| `IPC_OPEN_READ` | `1` |
| `IPC_OPEN_WRITE` | `2` |
| `IPC_OPEN_RW` | `(IPC_OPEN_READ\|IPC_OPEN_WRITE)` |
| `IPC_MAXPATH_LEN` | `64` |
| `IPC_OK` | `0` |
| `IPC_EINVAL` | `-4` |
| `IPC_ENOHEAP` | `-5` |
| `IPC_ENOENT` | `-6` |
| `IPC_EQUEUEFULL` | `-8` |
| `IPC_ENOMEM` | `-22` |

## Not in libogc2

These are in libogc's `ogc/ipc.h`, but not in libogc2.

- `HW_IPC_PPCBASE`
- `HW_IPC_PPCMSG`
- `HW_IPC_PPCCTRL`
- `HW_IPC_PPC_SEND`
- `HW_IPC_PPC_MSG_ACK`
- `HW_IPC_PPC_CTRL_ACK`
- `HW_IPC_PPC_CTRL_REGS`
