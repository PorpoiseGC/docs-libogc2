<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# bte/bte.h

`#include <bte/bte.h>`

**Compared with libogc:** 3 new, 2 changed, 27 [no longer there](#not-in-libogc2).

## Functions

### BTE_Init

```c
void BTE_Init(void);
```

### BTE_Shutdown

```c
void BTE_Shutdown(void);
```

### BTE_InitCore

```c
s32 BTE_InitCore(btecallback cb);
```

### BTE_ApplyPatch

```c
s32 BTE_ApplyPatch(btecallback cb);
```

### BTE_InitSub

```c
s32 BTE_InitSub(btecallback cb);
```

### BTE_ReadStoredLinkKey

```c
s32 BTE_ReadStoredLinkKey(struct linkkey_info *keys, u8 max_cnt, btecallback cb);
```

### BTE_ReadBdAddr

```c
s32 BTE_ReadBdAddr(struct bd_addr *bdaddr, btecallback cb);
```

### bte_new

```c
struct bte_pcb *bte_new(void);
```

### bte_arg

```c
void bte_arg(struct bte_pcb *pcb, void *arg);
```

### bte_received

```c
void bte_received(struct bte_pcb *pcb, s32(*)(void *arg, void *buffer, u16 len) recv);
```

### bte_disconnected

```c
void bte_disconnected(struct bte_pcb *pcb, s32(disconn_cfm)(void *arg, struct bte_pcb *pcb, u8 err));
```

### bte_registerdeviceasync

**New in libogc2**

```c
s32 bte_registerdeviceasync(struct bte_pcb *pcb, struct bd_addr *bdaddr, s32(*)(void *arg, struct bte_pcb *pcb, u8 err) conn_cfm);
```

### bte_disconnect

```c
s32 bte_disconnect(struct bte_pcb *pcb);
```

### bte_inquiry

**New in libogc2**

```c
s32 bte_inquiry(struct inquiry_info *info, u8 max_cnt, u8 flush);
```

### bte_inquiry_ex

**New in libogc2**

```c
s32 bte_inquiry_ex(struct inquiry_info_ex *info, u8 max_cnt, u8 flush);
```

### bte_senddata

```c
s32 bte_senddata(struct bte_pcb *pcb, void *message, u16 len);
```

### bte_sendmessage

```c
s32 bte_sendmessage(struct bte_pcb *pcb, void *message, u16 len);
```

### bte_sendmessageasync

```c
s32 bte_sendmessageasync(struct bte_pcb *pcb, void *message, u16 len, s32(*)(void *arg, struct bte_pcb *pcb, u8 err) sent);
```

## Structures

### inquiry_info

```c
struct inquiry_info {
    struct bd_addr bdaddr;
    u8 cod[3];
};
```

### inquiry_info_ex

```c
struct inquiry_info_ex {
    struct bd_addr bdaddr;
    u8 cod[3];
    u8 psrm;
    u8 psm;
    u16 co;
};
```

### linkkey_info

**Changed from libogc**

```c
struct linkkey_info {
    struct bd_addr bdaddr;
    u8 key[16];
};
```

In libogc:

```c
struct linkkey_info {
    struct bd_addr bdaddr;
    u8 key[BD_LINK_KEY_LEN];
};
```

### bte_pcb

**Changed from libogc**

```c
struct bte_pcb {
    u8 err;
    u32 state;
    void *cbarg;
    struct ctrl_req_t *ctrl_req_head;
    struct ctrl_req_t *ctrl_req_tail;
    lwpq_t cmdq;
    struct bd_addr bdaddr;
    struct l2cap_pcb *ctl_pcb;
    struct l2cap_pcb *data_pcb;
    s32(*recv)(void *arg, void *buffer, u16 len);
    s32(*conn_cfm)(void *arg, struct bte_pcb *pcb, u8 err);
    s32(*disconn_cfm)(void *arg, struct bte_pcb *pcb, u8 err);
};
```

In libogc:

```c
struct bte_pcb {
    u8 err;
    u32 state;
    void *cbarg;
    struct ctrl_req_t *ctrl_req_head;
    struct ctrl_req_t *ctrl_req_tail;
    lwpq_t cmdq;
    struct bd_addr bdaddr;
    struct l2cap_pcb *ctl_pcb;
    struct l2cap_pcb *data_pcb;
    s32(*recv)(void *arg, void *buffer, u16 len);
    s32(*conn_req)(void *arg, struct bte_pcb *pcb, struct bd_addr *bdaddr, u8 *cod, u8 link_type, u8 err);
    s32(*conn_cfm)(void *arg, struct bte_pcb *pcb, u8 err);
    s32(*disconn_cfm)(void *arg, struct bte_pcb *pcb, u8 err);
};
```

## Types

### btecallback

```c
typedef s32(* btecallback) (s32 result, void *userdata);
```

## Variables

| Name | Type |
| --- | --- |
| `BTE_SetDisconnectCallback` | `void(*)(struct bd_addr *bdaddr, u8 reason)(void(*callback)(struct bd_addr *bdaddr, u8 reason))` |

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `ERR_OK` | `0` |
| `ERR_MEM` | `-1` |
| `ERR_BUF` | `-2` |
| `ERR_ABRT` | `-3` |
| `ERR_RST` | `-4` |
| `ERR_CLSD` | `-5` |
| `ERR_CONN` | `-6` |
| `ERR_VAL` | `-7` |
| `ERR_ARG` | `-8` |
| `ERR_RTE` | `-9` |
| `ERR_USE` | `-10` |
| `ERR_IF` | `-11` |
| `ERR_PKTSIZE` | `-17` |
| `HIDP_STATE_READY` | `0x00` |
| `HIDP_STATE_LISTEN` | `0x01` |
| `HIDP_STATE_CONNECTING` | `0x02` |
| `HIDP_STATE_CONNECTED` | `0x04` |
| `HIDP_CONTROL_CHANNEL` | `0x11` |
| `HIDP_DATA_CHANNEL` | `0x13` |
| `HIDP_HDR_TRANS_MASK` | `0xf0` |
| `HIDP_HDR_PARAM_MASK` | `0x0f` |
| `HIDP_TRANS_HANDSHAKE` | `0x00` |
| `HIDP_TRANS_HIDCONTROL` | `0x10` |
| `HIDP_TRANS_GETREPORT` | `0x40` |
| `HIDP_TRANS_SETREPORT` | `0x50` |
| `HIDP_TRANS_GETPROTOCOL` | `0x60` |
| `HIDP_TRANS_SETPROTOCOL` | `0x70` |
| `HIDP_TRANS_GETIDLE` | `0x80` |
| `HIDP_TRANS_SETIDLE` | `0x90` |
| `HIDP_TRANS_DATA` | `0xa0` |
| `HIDP_TRANS_DATAC` | `0xb0` |
| `HIDP_HSHK_SUCCESSFULL` | `0x00` |
| `HIDP_HSHK_NOTREADY` | `0x01` |
| `HIDP_HSHK_INV_REPORTID` | `0x02` |
| `HIDP_HSHK_NOTSUPPORTED` | `0x03` |
| `HIDP_HSHK_IVALIDPARAM` | `0x04` |
| `HIDP_HSHK_UNKNOWNERROR` | `0x0e` |
| `HIDP_HSHK_FATALERROR` | `0x0f` |
| `HIDP_CTRL_NOP` | `0x00` |
| `HIDP_CTRL_HARDRESET` | `0x01` |
| `HIDP_CTRL_SOFTRESET` | `0x02` |
| `HIDP_CTRL_SUSPEND` | `0x03` |
| `HIDP_CTRL_RESUME` | `0x04` |
| `HIDP_CTRL_VC_UNPLUG` | `0x05` |
| `HIDP_DATA_RTYPE_MASK` | `0x03` |
| `HIDP_DATA_RSRVD_MASK` | `0x0c` |
| `HIDP_DATA_RTYPE_OTHER` | `0x00` |
| `HIDP_DATA_RTYPE_INPUT` | `0x01` |
| `HIDP_DATA_RTYPE_OUPUT` | `0x02` |
| `HIDP_DATA_RTYPE_FEATURE` | `0x03` |
| `HIDP_PROTO_BOOT` | `0x00` |
| `HIDP_PROTO_REPORT` | `0x01` |

## Not in libogc2

These are in libogc's `bte/bte.h`, but not in libogc2.

- `BD_LINK_KEY_LEN`
- `BD_NAME_LEN`
- `BD_MAX_INQUIRY_DEVS`
- `pair_mode`
- `bte_inquiry_res`
- `pad_name_info`
- `BTE_Close()`
- `BTE_SetEvtFilter()`
- `BTE_ReadRemoteName()`
- `BTE_Inquiry()`
- `BTE_PeriodicInquiry()`
- `BTE_ExitPeriodicInquiry()`
- `BTE_LinkKeyRequestReply()`
- `BTE_LinkKeyRequestNegativeReply()`
- `BTE_SetHostSyncButtonCallback()`
- `BTE_SetConnectionRequestCallback()`
- `BTE_SetLinkKeyRequestCallback()`
- `BTE_SetLinkKeyNotificationCallback()`
- `BTE_GetPairMode()`
- `BTE_WriteStoredLinkKey()`
- `BTE_ClearStoredLinkKeys()`
- `BTE_DeleteStoredLinkKey()`
- `bte_free()`
- `bte_listenasync()`
- `bte_listenasync_step2()`
- `bte_connectasync()`
- `bte_connectasync_step2()`
