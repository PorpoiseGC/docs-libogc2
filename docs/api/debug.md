<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/debug.h . Do not edit: change the headers, or written/. -->

# debug.h

`#include <debug.h>`

**Compared with libogc:** no differences.

## Functions

### _break

```c
void _break(void);
```

Stub function to insert the hardware break instruction. This function is used to enter the debug stub and to connect with the host. The developer is free to insert this function at any position in project's source code.

### DEBUG_Init

```c
void DEBUG_Init(s32 device_type, s32 channel_port);
```

Performs the initialization of the debug stub.

| Parameter | Meaning |
| --- | --- |
| `device_type` | type of device to use. can be either USB or TCP. |
| `channel_port` | depending on the used device this can be either the EXI channel or the TCP port. |

## Variables

| Name | Type |
| --- | --- |
| `tcp_localip` | `const char *` |
| `tcp_netmask` | `const char *` |
| `tcp_gateway` | `const char *` |

## Constants

### Other constants

| Name | Value | Meaning |
| --- | --- | --- |
| `GDBSTUB_DEVICE_USB` | `0` | device type: USBGecko |
| `GDBSTUB_DEVICE_TCP` | `1` | device type: BBA-TCP |
| `GDBSTUB_DEF_CHANNEL` | `0` | default EXI channel. channel can be 0 or 1. Note: Used for device type USBGecko |
| `GDBSTUB_DEF_TCPPORT` | `2828` | default TCP port. Note: Used for device type TCP |
