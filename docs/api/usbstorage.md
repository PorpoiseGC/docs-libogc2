<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/usbstorage.h . Do not edit: change the headers, or written/. -->

# ogc/usbstorage.h

`#include <ogc/usbstorage.h>`

**Wii only**

**Compared with libogc:** 4 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### USBStorage_Initialize

**Wii only**

```c
s32 USBStorage_Initialize(void);
```

### USBStorage_Deinitialize

**Wii only**

```c
void USBStorage_Deinitialize(void);
```

### USBStorage_Open

**Wii only**

```c
s32 USBStorage_Open(usbstorage_handle *dev, s32 device_id, u16 vid, u16 pid);
```

### USBStorage_Close

**Wii only**

```c
s32 USBStorage_Close(usbstorage_handle *dev);
```

### USBStorage_Reset

**Wii only**

```c
s32 USBStorage_Reset(usbstorage_handle *dev);
```

### USBStorage_GetMaxLUN

**Wii only**

```c
s32 USBStorage_GetMaxLUN(usbstorage_handle *dev);
```

### USBStorage_MountLUN

**Wii only**

```c
s32 USBStorage_MountLUN(usbstorage_handle *dev, u8 lun);
```

### USBStorage_Suspend

**Wii only**

```c
s32 USBStorage_Suspend(usbstorage_handle *dev);
```

### USBStorage_IsDVD

**Wii only**

```c
s32 USBStorage_IsDVD(void);
```

### USBStorage_ioctl

**Wii only**

```c
s32 USBStorage_ioctl(int request, ...);
```

### USBStorage_ReadCapacity

**Changed from libogc** · **Wii only**

```c
s32 USBStorage_ReadCapacity(
    usbstorage_handle *dev,
    u8 lun,
    u32 *sector_size,
    u64 *n_sectors
);
```

In libogc:

```c
s32 USBStorage_ReadCapacity(
    usbstorage_handle *dev,
    u8 lun,
    u32 *sector_size,
    u32 *n_sectors
);
```

### USBStorage_Read

**Changed from libogc** · **Wii only**

```c
s32 USBStorage_Read(
    usbstorage_handle *dev,
    u8 lun,
    u64 sector,
    u32 n_sectors,
    u8 *buffer
);
```

In libogc:

```c
s32 USBStorage_Read(
    usbstorage_handle *dev,
    u8 lun,
    u32 sector,
    u16 n_sectors,
    u8 *buffer
);
```

### USBStorage_Write

**Changed from libogc** · **Wii only**

```c
s32 USBStorage_Write(
    usbstorage_handle *dev,
    u8 lun,
    u64 sector,
    u32 n_sectors,
    const u8 *buffer
);
```

In libogc:

```c
s32 USBStorage_Write(
    usbstorage_handle *dev,
    u8 lun,
    u32 sector,
    u16 n_sectors,
    const u8 *buffer
);
```

### USBStorage_StartStop

**Wii only**

```c
s32 USBStorage_StartStop(
    usbstorage_handle *dev,
    u8 lun,
    u8 lo_ej,
    u8 start,
    u8 imm
);
```

## Structures

### usbstorage_handle

**Changed from libogc** · **Wii only**

```c
struct usbstorage_handle {
    u8 configuration;
    u32 interface;
    u32 altInterface;
    u8 bInterfaceSubClass;
    u8 ep_in;
    u8 ep_out;
    u8 max_lun;
    u32 *sector_size;
    u64 *n_sectors;
    s32 usb_fd;
    mutex_t lock;
    syswd_t alarm;
    s32 retval;
    u32 tag;
    u8 suspended;
    u8 *buffer;
    u32 buffer_size;
};
```

In libogc:

```c
struct usbstorage_handle {
    u8 configuration;
    u32 interface;
    u32 altInterface;
    u8 bInterfaceSubClass;
    u8 ep_in;
    u8 ep_out;
    u8 max_lun;
    u32 *sector_size;
    s32 usb_fd;
    mutex_t lock;
    syswd_t alarm;
    s32 retval;
    u32 tag;
    u8 suspended;
    u8 *buffer;
};
```

### raw_device_command

**Wii only**

```c
typedef struct {
   uint8_t command[16];
   uint8_t command_length;
   uint8_t flags;
   uint8_t scsi_status;
   void* data;
   size_t data_length;
} raw_device_command;
```

## Variables

| Name | Type |
| --- | --- |
| `__io_usbstorage` | `DISC_INTERFACE` |

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `USBSTORAGE_OK` | `0` | Wii only |
| `USBSTORAGE_ENOINTERFACE` | `-10000` | Wii only |
| `USBSTORAGE_ESENSE` | `-10001` | Wii only |
| `USBSTORAGE_ESHORTWRITE` | `-10002` | Wii only |
| `USBSTORAGE_ESHORTREAD` | `-10003` | Wii only |
| `USBSTORAGE_ESIGNATURE` | `-10004` | Wii only |
| `USBSTORAGE_ETAG` | `-10005` | Wii only |
| `USBSTORAGE_ESTATUS` | `-10006` | Wii only |
| `USBSTORAGE_EDATARESIDUE` | `-10007` | Wii only |
| `USBSTORAGE_ETIMEDOUT` | `-10008` | Wii only |
| `USBSTORAGE_EINIT` | `-10009` | Wii only |
| `USBSTORAGE_PROCESSING` | `-10010` | Wii only |
| `B_RAW_DEVICE_DATA_IN` | `0x01` | Wii only |
| `B_RAW_DEVICE_COMMAND` | `0` | Wii only |
| `DEVICE_TYPE_WII_USB` | `(('W'<<24)\|('U'<<16)\|('S'<<8)\|'B')` | Wii only |

## Not in libogc2

These are in libogc's `ogc/usbstorage.h`, but not in libogc2.

- `__io_usbstorage_sector_size`
