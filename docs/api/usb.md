<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/usb.h . Do not edit: change the headers, or written/. -->

# ogc/usb.h

`#include <ogc/usb.h>`

**Wii only**

**Compared with libogc:** 5 [no longer there](#not-in-libogc2).

## Functions

### USB_Initialize

**Wii only**

```c
s32 USB_Initialize(void);
```

### USB_Deinitialize

**Wii only**

```c
s32 USB_Deinitialize(void);
```

### USB_OpenDevice

**Wii only**

```c
s32 USB_OpenDevice(s32 device_id, u16 vid, u16 pid, s32 *fd);
```

### USB_CloseDevice

**Wii only**

```c
s32 USB_CloseDevice(s32 *fd);
```

### USB_CloseDeviceAsync

**Wii only**

```c
s32 USB_CloseDeviceAsync(s32 *fd, usbcallback cb, void *usrdata);
```

### USB_GetDescriptors

**Wii only**

```c
s32 USB_GetDescriptors(s32 fd, usb_devdesc *udd);
```

### USB_FreeDescriptors

**Wii only**

```c
void USB_FreeDescriptors(usb_devdesc *udd);
```

### USB_GetGenericDescriptor

**Wii only**

```c
s32 USB_GetGenericDescriptor(
    s32 fd,
    u8 type,
    u8 index,
    u8 interface,
    void *data,
    u32 size
);
```

### USB_GetHIDDescriptor

**Wii only**

```c
s32 USB_GetHIDDescriptor(s32 fd, u8 interface, usb_hiddesc *uhd, u32 size);
```

### USB_GetDeviceDescription

**Wii only**

```c
s32 USB_GetDeviceDescription(s32 fd, usb_devdesc *devdesc);
```

### USB_DeviceRemovalNotifyAsync

**Wii only**

```c
s32 USB_DeviceRemovalNotifyAsync(s32 fd, usbcallback cb, void *userdata);
```

### USB_DeviceChangeNotifyAsync

**Wii only**

```c
s32 USB_DeviceChangeNotifyAsync(
    u8 interface_class,
    usbcallback cb,
    void *userdata
);
```

### USB_SuspendDevice

**Wii only**

```c
s32 USB_SuspendDevice(s32 fd);
```

### USB_ResumeDevice

**Wii only**

```c
s32 USB_ResumeDevice(s32 fd);
```

### USB_ReadIsoMsg

**Wii only**

```c
s32 USB_ReadIsoMsg(
    s32 fd,
    u8 bEndpoint,
    u8 bPackets,
    u16 *rpPacketSizes,
    void *rpData
);
```

### USB_ReadIsoMsgAsync

**Wii only**

```c
s32 USB_ReadIsoMsgAsync(
    s32 fd,
    u8 bEndpoint,
    u8 bPackets,
    u16 *rpPacketSizes,
    void *rpData,
    usbcallback cb,
    void *userdata
);
```

### USB_ReadIntrMsg

**Wii only**

```c
s32 USB_ReadIntrMsg(s32 fd, u8 bEndpoint, u16 wLength, void *rpData);
```

### USB_ReadIntrMsgAsync

**Wii only**

```c
s32 USB_ReadIntrMsgAsync(
    s32 fd,
    u8 bEndpoint,
    u16 wLength,
    void *rpData,
    usbcallback cb,
    void *usrdata
);
```

### USB_ReadBlkMsg

**Wii only**

```c
s32 USB_ReadBlkMsg(s32 fd, u8 bEndpoint, u16 wLength, void *rpData);
```

### USB_ReadBlkMsgAsync

**Wii only**

```c
s32 USB_ReadBlkMsgAsync(
    s32 fd,
    u8 bEndpoint,
    u16 wLength,
    void *rpData,
    usbcallback cb,
    void *usrdata
);
```

### USB_ReadCtrlMsg

**Wii only**

```c
s32 USB_ReadCtrlMsg(
    s32 fd,
    u8 bmRequestType,
    u8 bmRequest,
    u16 wValue,
    u16 wIndex,
    u16 wLength,
    void *rpData
);
```

### USB_ReadCtrlMsgAsync

**Wii only**

```c
s32 USB_ReadCtrlMsgAsync(
    s32 fd,
    u8 bmRequestType,
    u8 bmRequest,
    u16 wValue,
    u16 wIndex,
    u16 wLength,
    void *rpData,
    usbcallback cb,
    void *usrdata
);
```

### USB_WriteIsoMsg

**Wii only**

```c
s32 USB_WriteIsoMsg(
    s32 fd,
    u8 bEndpoint,
    u8 bPackets,
    u16 *rpPacketSizes,
    void *rpData
);
```

### USB_WriteIsoMsgAsync

**Wii only**

```c
s32 USB_WriteIsoMsgAsync(
    s32 fd,
    u8 bEndpoint,
    u8 bPackets,
    u16 *rpPacketSizes,
    void *rpData,
    usbcallback cb,
    void *userdata
);
```

### USB_WriteIntrMsg

**Wii only**

```c
s32 USB_WriteIntrMsg(s32 fd, u8 bEndpoint, u16 wLength, void *rpData);
```

### USB_WriteIntrMsgAsync

**Wii only**

```c
s32 USB_WriteIntrMsgAsync(
    s32 fd,
    u8 bEndpoint,
    u16 wLength,
    void *rpData,
    usbcallback cb,
    void *usrdata
);
```

### USB_WriteBlkMsg

**Wii only**

```c
s32 USB_WriteBlkMsg(s32 fd, u8 bEndpoint, u16 wLength, void *rpData);
```

### USB_WriteBlkMsgAsync

**Wii only**

```c
s32 USB_WriteBlkMsgAsync(
    s32 fd,
    u8 bEndpoint,
    u16 wLength,
    void *rpData,
    usbcallback cb,
    void *usrdata
);
```

### USB_WriteCtrlMsg

**Wii only**

```c
s32 USB_WriteCtrlMsg(
    s32 fd,
    u8 bmRequestType,
    u8 bmRequest,
    u16 wValue,
    u16 wIndex,
    u16 wLength,
    void *rpData
);
```

### USB_WriteCtrlMsgAsync

**Wii only**

```c
s32 USB_WriteCtrlMsgAsync(
    s32 fd,
    u8 bmRequestType,
    u8 bmRequest,
    u16 wValue,
    u16 wIndex,
    u16 wLength,
    void *rpData,
    usbcallback cb,
    void *usrdata
);
```

### USB_GetConfiguration

**Wii only**

```c
s32 USB_GetConfiguration(s32 fd, u8 *configuration);
```

### USB_SetConfiguration

**Wii only**

```c
s32 USB_SetConfiguration(s32 fd, u8 configuration);
```

### USB_SetAlternativeInterface

**Wii only**

```c
s32 USB_SetAlternativeInterface(s32 fd, u8 interface, u8 alternateSetting);
```

### USB_ClearHalt

**Wii only**

```c
s32 USB_ClearHalt(s32 fd, u8 endpointAddress);
```

### USB_GetDeviceList

**Wii only**

```c
s32 USB_GetDeviceList(
    usb_device_entry *descr_buffer,
    u8 num_descr,
    u8 interface_class,
    u8 *cnt_descr
);
```

### USB_GetAsciiString

**Wii only**

```c
s32 USB_GetAsciiString(
    s32 fd,
    u8 bIndex,
    u16 wLangID,
    u16 wLength,
    void *rpData
);
```

## Structures

### usb_endpointdesc

**Wii only**

```c
typedef struct _usbendpointdesc {
    u8 bLength;
    u8 bDescriptorType;
    u8 bEndpointAddress;
    u8 bmAttributes;
    u16 wMaxPacketSize;
    u8 bInterval;
} usb_endpointdesc;
```

### usb_interfacedesc

**Wii only**

```c
typedef struct _usbinterfacedesc {
    u8 bLength;
    u8 bDescriptorType;
    u8 bInterfaceNumber;
    u8 bAlternateSetting;
    u8 bNumEndpoints;
    u8 bInterfaceClass;
    u8 bInterfaceSubClass;
    u8 bInterfaceProtocol;
    u8 iInterface;
    u8 *extra;
    u16 extra_size;
    struct _usbendpointdesc *endpoints;
} usb_interfacedesc;
```

### usb_configurationdesc

**Wii only**

```c
typedef struct _usbconfdesc {
    u8 bLength;
    u8 bDescriptorType;
    u16 wTotalLength;
    u8 bNumInterfaces;
    u8 bConfigurationValue;
    u8 iConfiguration;
    u8 bmAttributes;
    u8 bMaxPower;
    struct _usbinterfacedesc *interfaces;
} usb_configurationdesc;
```

### usb_devdesc

**Wii only**

```c
typedef struct _usbdevdesc {
    u8 bLength;
    u8 bDescriptorType;
    u16 bcdUSB;
    u8 bDeviceClass;
    u8 bDeviceSubClass;
    u8 bDeviceProtocol;
    u8 bMaxPacketSize0;
    u16 idVendor;
    u16 idProduct;
    u16 bcdDevice;
    u8 iManufacturer;
    u8 iProduct;
    u8 iSerialNumber;
    u8 bNumConfigurations;
    struct _usbconfdesc *configurations;
} usb_devdesc;
```

### usb_hiddesc

**Wii only**

```c
typedef struct _usbhiddesc {
    u8 bLength;
    u8 bDescriptorType;
    u16 bcdHID;
    u8 bCountryCode;
    u8 bNumDescriptors;
    u16 wDescriptorLength;
    struct _usbhiddesc descr[1];
} usb_hiddesc;
```

### usb_device_entry

**Wii only**

```c
typedef struct _usb_device_entry {
    s32 device_id;
    u16 vid;
    u16 pid;
    u32 token;
} usb_device_entry;
```

## Types

### usbcallback

**Wii only**

```c
typedef s32(* usbcallback) (s32 result, void *usrdata);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `USB_MAXPATH` | `IPC_MAXPATH_LEN` | Wii only |
| `USB_OK` | `0` | Wii only |
| `USB_FAILED` | `1` | Wii only |
| `USB_CLASS_HID` | `0x03` | Wii only |
| `USB_SUBCLASS_BOOT` | `0x01` | Wii only |
| `USB_PROTOCOL_KEYBOARD` | `0x01` | Wii only |
| `USB_PROTOCOL_MOUSE` | `0x02` | Wii only |
| `USB_REPTYPE_INPUT` | `0x01` | Wii only |
| `USB_REPTYPE_OUTPUT` | `0x02` | Wii only |
| `USB_REPTYPE_FEATURE` | `0x03` | Wii only |
| `USB_DT_DEVICE` | `0x01` | Wii only |
| `USB_DT_CONFIG` | `0x02` | Wii only |
| `USB_DT_STRING` | `0x03` | Wii only |
| `USB_DT_INTERFACE` | `0x04` | Wii only |
| `USB_DT_ENDPOINT` | `0x05` | Wii only |
| `USB_DT_DEVICE_QUALIFIER` | `0x06` | Wii only |
| `USB_DT_OTHER_SPEED_CONFIG` | `0x07` | Wii only |
| `USB_DT_INTERFACE_POWER` | `0x08` | Wii only |
| `USB_DT_OTG` | `0x09` | Wii only |
| `USB_DT_DEBUG` | `0x10` | Wii only |
| `USB_DT_INTERFACE_ASSOCIATION` | `0x11` | Wii only |
| `USB_DT_HID` | `0x21` | Wii only |
| `USB_DT_REPORT` | `0x22` | Wii only |
| `USB_DT_PHYSICAL` | `0x23` | Wii only |
| `USB_DT_CLASS_SPECIFIC_INTERFACE` | `0x24` | Wii only |
| `USB_DT_CLASS_SPECIFIC_ENDPOINT` | `0x25` | Wii only |
| `USB_DT_HUB` | `0x29` | Wii only |
| `USB_REQ_GETSTATUS` | `0x00` | Wii only |
| `USB_REQ_CLEARFEATURE` | `0x01` | Wii only |
| `USB_REQ_SETFEATURE` | `0x03` | Wii only |
| `USB_REQ_SETADDRESS` | `0x05` | Wii only |
| `USB_REQ_GETDESCRIPTOR` | `0x06` | Wii only |
| `USB_REQ_SETDESCRIPTOR` | `0x07` | Wii only |
| `USB_REQ_GETCONFIG` | `0x08` | Wii only |
| `USB_REQ_SETCONFIG` | `0x09` | Wii only |
| `USB_REQ_GETINTERFACE` | `0x0A` | Wii only |
| `USB_REQ_SETINTERFACE` | `0x0B` | Wii only |
| `USB_REQ_SYNCFRAME` | `0x0C` | Wii only |
| `USB_REQ_GETREPORT` | `0x01` | Wii only |
| `USB_REQ_GETIDLE` | `0x02` | Wii only |
| `USB_REQ_GETPROTOCOL` | `0x03` | Wii only |
| `USB_REQ_SETREPORT` | `0x09` | Wii only |
| `USB_REQ_SETIDLE` | `0x0A` | Wii only |
| `USB_REQ_SETPROTOCOL` | `0x0B` | Wii only |
| `USB_DT_DEVICE_SIZE` | `18` | Wii only |
| `USB_DT_CONFIG_SIZE` | `9` | Wii only |
| `USB_DT_INTERFACE_SIZE` | `9` | Wii only |
| `USB_DT_ENDPOINT_SIZE` | `7` | Wii only |
| `USB_DT_ENDPOINT_AUDIO_SIZE` | `9 /* Audio extension */` | Wii only |
| `USB_DT_HID_SIZE` | `9` | Wii only |
| `USB_DT_HUB_NONVAR_SIZE` | `7` | Wii only |
| `USB_CTRLTYPE_DIR_HOST2DEVICE` | `(0<<7)` | Wii only |
| `USB_CTRLTYPE_DIR_DEVICE2HOST` | `(1<<7)` | Wii only |
| `USB_CTRLTYPE_TYPE_STANDARD` | `(0<<5)` | Wii only |
| `USB_CTRLTYPE_TYPE_CLASS` | `(1<<5)` | Wii only |
| `USB_CTRLTYPE_TYPE_VENDOR` | `(2<<5)` | Wii only |
| `USB_CTRLTYPE_TYPE_RESERVED` | `(3<<5)` | Wii only |
| `USB_CTRLTYPE_REC_DEVICE` | `0` | Wii only |
| `USB_CTRLTYPE_REC_INTERFACE` | `1` | Wii only |
| `USB_CTRLTYPE_REC_ENDPOINT` | `2` | Wii only |
| `USB_CTRLTYPE_REC_OTHER` | `3` | Wii only |
| `USB_REQTYPE_INTERFACE_GET` | `(USB_CTRLTYPE_DIR_DEVICE2HOST\|USB_CTRLTYPE_TYPE_CLASS\|USB_CTRLTYPE_REC_INTERFACE)` | Wii only |
| `USB_REQTYPE_INTERFACE_SET` | `(USB_CTRLTYPE_DIR_HOST2DEVICE\|USB_CTRLTYPE_TYPE_CLASS\|USB_CTRLTYPE_REC_INTERFACE)` | Wii only |
| `USB_REQTYPE_ENDPOINT_GET` | `(USB_CTRLTYPE_DIR_DEVICE2HOST\|USB_CTRLTYPE_TYPE_CLASS\|USB_CTRLTYPE_REC_ENDPOINT)` | Wii only |
| `USB_REQTYPE_ENDPOINT_SET` | `(USB_CTRLTYPE_DIR_HOST2DEVICE\|USB_CTRLTYPE_TYPE_CLASS\|USB_CTRLTYPE_REC_ENDPOINT)` | Wii only |
| `USB_FEATURE_ENDPOINT_HALT` | `0` | Wii only |
| `USB_ENDPOINT_INTERRUPT` | `0x03` | Wii only |
| `USB_ENDPOINT_IN` | `0x80` | Wii only |
| `USB_ENDPOINT_OUT` | `0x00` | Wii only |
| `USB_OH0_DEVICE_ID` | `0x00000000` | Wii only |
| `USB_OH1_DEVICE_ID` | `0x00200000` | Wii only |

## Not in libogc2

These are in libogc's `ogc/usb.h`, but not in libogc2.

- `USB_SUBCLASS_NONE`
- `USB_PROTOCOL_NONE`
- `USB_DT_MINREPORT_SIZE`
- `USB_GetReportDescriptorSize()`
- `USB_GetReportDescriptor()`
