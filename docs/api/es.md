<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/es.h . Do not edit: change the headers, or written/. -->

# ogc/es.h

`#include <ogc/es.h>`

**Wii only**

**Compared with libogc:** 1 new, 10 changed, 17 [no longer there](#not-in-libogc2).

## Functions

### __ES_Init

**Wii only**

```c
s32 __ES_Init(void);
```

### __ES_Close

**Wii only**

```c
s32 __ES_Close(void);
```

### __ES_Reset

**Wii only**

```c
s32 __ES_Reset(void);
```

### ES_GetTitleID

**Wii only**

```c
s32 ES_GetTitleID(u64 *titleID);
```

### ES_SetUID

**Wii only**

```c
s32 ES_SetUID(u64 uid);
```

### ES_GetDataDir

**Wii only**

```c
s32 ES_GetDataDir(u64 titleID, char *filepath);
```

### ES_GetNumTicketViews

**Wii only**

```c
s32 ES_GetNumTicketViews(u64 titleID, u32 *cnt);
```

### ES_GetTicketViews

**Wii only**

```c
s32 ES_GetTicketViews(u64 titleID, tikview *views, u32 cnt);
```

### ES_GetNumOwnedTitles

**Wii only**

```c
s32 ES_GetNumOwnedTitles(u32 *cnt);
```

### ES_GetOwnedTitles

**Wii only**

```c
s32 ES_GetOwnedTitles(u64 *titles, u32 cnt);
```

### ES_GetNumTitles

**Wii only**

```c
s32 ES_GetNumTitles(u32 *cnt);
```

### ES_GetTitles

**Wii only**

```c
s32 ES_GetTitles(u64 *titles, u32 cnt);
```

### ES_GetNumStoredTMDContents

**Wii only**

```c
s32 ES_GetNumStoredTMDContents(
    const signed_blob *stmd,
    u32 tmd_size,
    u32 *cnt
);
```

### ES_GetStoredTMDContents

**Wii only**

```c
s32 ES_GetStoredTMDContents(
    const signed_blob *stmd,
    u32 tmd_size,
    u32 *contents,
    u32 cnt
);
```

### ES_GetStoredTMDSize

**Wii only**

```c
s32 ES_GetStoredTMDSize(u64 titleID, u32 *size);
```

### ES_GetStoredTMD

**Wii only**

```c
s32 ES_GetStoredTMD(u64 titleID, signed_blob *stmd, u32 size);
```

### ES_GetTitleContentsCount

**Wii only**

```c
s32 ES_GetTitleContentsCount(u64 titleID, u32 *num);
```

### ES_GetTitleContents

**Changed from libogc** · **Wii only**

```c
s32 ES_GetTitleContents(u64 titleID, u8 *data, u32 size);
```

In libogc:

```c
s32 ES_GetTitleContents(u64 titleID, u32 *contents, u32 num);
```

### ES_GetTMDViewSize

**Wii only**

```c
s32 ES_GetTMDViewSize(u64 titleID, u32 *size);
```

### ES_GetTMDView

**Changed from libogc** · **Wii only**

```c
s32 ES_GetTMDView(u64 titleID, u8 *data, u32 size);
```

In libogc:

```c
s32 ES_GetTMDView(u64 titleID, tmd_view *view, u32 size);
```

### ES_GetNumSharedContents

**Wii only**

```c
s32 ES_GetNumSharedContents(u32 *cnt);
```

### ES_GetSharedContents

**Wii only**

```c
s32 ES_GetSharedContents(sha1 *contents, u32 cnt);
```

### ES_LaunchTitle

**Wii only**

```c
s32 ES_LaunchTitle(u64 titleID, const tikview *view);
```

### ES_LaunchTitleBackground

**Wii only**

```c
s32 ES_LaunchTitleBackground(u64 titleID, const tikview *view);
```

### ES_Identify

**Wii only**

```c
s32 ES_Identify(
    const signed_blob *certificates,
    u32 certificates_size,
    const signed_blob *tmd,
    u32 tmd_size,
    const signed_blob *ticket,
    u32 ticket_size,
    u32 *keyid
);
```

### ES_AddTicket

**Wii only**

```c
s32 ES_AddTicket(
    const signed_blob *tik,
    u32 tik_size,
    const signed_blob *certificates,
    u32 certificates_size,
    const signed_blob *crl,
    u32 crl_size
);
```

### ES_DeleteTicket

**Wii only**

```c
s32 ES_DeleteTicket(const tikview *view);
```

### ES_AddTitleTMD

**New in libogc2** · **Wii only**

```c
s32 ES_AddTitleTMD(const signed_blob *tmd, u32 tmd_size);
```

### ES_AddTitleStart

**Wii only**

```c
s32 ES_AddTitleStart(
    const signed_blob *tmd,
    u32 tmd_size,
    const signed_blob *certificatess,
    u32 certificatess_size,
    const signed_blob *crl,
    u32 crl_size
);
```

### ES_AddContentStart

**Wii only**

```c
s32 ES_AddContentStart(u64 titleID, u32 cid);
```

### ES_AddContentData

**Changed from libogc** · **Wii only**

```c
s32 ES_AddContentData(s32 cid, u8 *data, u32 data_size);
```

In libogc:

```c
s32 ES_AddContentData(s32 cid, const void *data, u32 data_size);
```

### ES_AddContentFinish

**Wii only**

```c
s32 ES_AddContentFinish(u32 cid);
```

### ES_AddTitleFinish

**Wii only**

```c
s32 ES_AddTitleFinish(void);
```

### ES_AddTitleCancel

**Wii only**

```c
s32 ES_AddTitleCancel(void);
```

### ES_ImportBoot

**Wii only**

```c
s32 ES_ImportBoot(
    const signed_blob *tik,
    u32 tik_size,
    const signed_blob *tik_certs,
    u32 tik_certs_size,
    const signed_blob *tmd,
    u32 tmd_size,
    const signed_blob *tmd_certs,
    u32 tmd_certs_size,
    const u8 *content,
    u32 content_size
);
```

### ES_OpenContent

**Wii only**

```c
s32 ES_OpenContent(u16 index);
```

### ES_OpenTitleContent

**Changed from libogc** · **Wii only**

```c
s32 ES_OpenTitleContent(u64 titleID, tikview *views, u16 index);
```

In libogc:

```c
s32 ES_OpenTitleContent(u64 titleID, const tikview *views, u16 index);
```

### ES_ReadContent

**Changed from libogc** · **Wii only**

```c
s32 ES_ReadContent(s32 cfd, u8 *data, u32 data_size);
```

In libogc:

```c
s32 ES_ReadContent(s32 cfd, void *data, u32 data_size);
```

### ES_SeekContent

**Wii only**

```c
s32 ES_SeekContent(s32 cfd, s32 where, s32 whence);
```

### ES_CloseContent

**Wii only**

```c
s32 ES_CloseContent(s32 cfd);
```

### ES_DeleteTitle

**Wii only**

```c
s32 ES_DeleteTitle(u64 titleID);
```

### ES_DeleteTitleContent

**Wii only**

```c
s32 ES_DeleteTitleContent(u64 titleID);
```

### ES_Encrypt

**Changed from libogc** · **Wii only**

```c
s32 ES_Encrypt(u32 keynum, u8 *iv, u8 *source, u32 size, u8 *dest);
```

In libogc:

```c
s32 ES_Encrypt(
    u32 keynum,
    u32 *iv,
    const void *source,
    u32 size,
    void *dest
);
```

### ES_Decrypt

**Changed from libogc** · **Wii only**

```c
s32 ES_Decrypt(u32 keynum, u8 *iv, u8 *source, u32 size, u8 *dest);
```

In libogc:

```c
s32 ES_Decrypt(
    u32 keynum,
    u32 *iv,
    const void *source,
    u32 size,
    void *dest
);
```

### ES_Sign

**Changed from libogc** · **Wii only**

```c
s32 ES_Sign(u8 *source, u32 size, u8 *sig, u8 *certs);
```

In libogc:

```c
s32 ES_Sign(
    const void *source,
    u32 size,
    u8 *ap_signature,
    signed_blob *ap_certificate
);
```

### ES_GetDeviceCert

**Wii only**

```c
s32 ES_GetDeviceCert(u8 *outbuf);
```

### ES_GetDeviceID

**Wii only**

```c
s32 ES_GetDeviceID(u32 *device_id);
```

### ES_GetBoot2Version

**Wii only**

```c
s32 ES_GetBoot2Version(u32 *version);
```

### ES_NextCert

**Changed from libogc** · **Wii only**

```c
signed_blob *ES_NextCert(const signed_blob *certs);
```

In libogc:

```c
const signed_blob *ES_NextCert(const signed_blob *certs);
```

## Macros

### TMD_SIZE

**Wii only**

```c
#define TMD_SIZE(x) (((x)->num_contents)*sizeof(tmd_content) + sizeof(tmd))
```

### TMD_CONTENTS

**Wii only**

```c
#define TMD_CONTENTS(x) ((x)->contents)
```

### IS_VALID_SIGNATURE

**Wii only**

```c
#define IS_VALID_SIGNATURE(x)
```

### SIGNATURE_SIZE

**Wii only**

```c
#define SIGNATURE_SIZE(x)
```

### SIGNATURE_SIG

**Wii only**

```c
#define SIGNATURE_SIG(x) (((u8*)x)+4)
```

### IS_VALID_CERT

**Wii only**

```c
#define IS_VALID_CERT(x)
```

### CERTIFICATE_SIZE

**Wii only**

```c
#define CERTIFICATE_SIZE(x)
```

### SIGNATURE_PAYLOAD

**Wii only**

```c
#define SIGNATURE_PAYLOAD(x) ((void *)(((u8*)(x)) + SIGNATURE_SIZE(x)))
```

### SIGNED_TMD_SIZE

**Wii only**

```c
#define SIGNED_TMD_SIZE(x) ( TMD_SIZE((tmd*)SIGNATURE_PAYLOAD(x)) + SIGNATURE_SIZE(x))
```

### SIGNED_TIK_SIZE

**Wii only**

```c
#define SIGNED_TIK_SIZE(x) ( sizeof(tik) + SIGNATURE_SIZE(x) )
```

### SIGNED_CERT_SIZE

**Wii only**

```c
#define SIGNED_CERT_SIZE(x) ( CERTIFICATE_SIZE((cert_header*)SIGNATURE_PAYLOAD(x)) + SIGNATURE_SIZE(x))
```

## Structures

### sig_rsa2048

**Wii only**

```c
typedef struct _sig_rsa2048 {
    sigtype type;
    u8 sig[256];
    u8 fill[60];
} sig_rsa2048;
```

### sig_rsa4096

**Wii only**

```c
typedef struct _sig_rsa4096 {
    sigtype type;
    u8 sig[512];
    u8 fill[60];
} sig_rsa4096;
```

### sig_ecdsa

**Wii only**

```c
typedef struct _sig_ecdsa {
    sigtype type;
    u8 sig[60];
    u8 fill[64];
} sig_ecdsa;
```

### tiklimit

**Wii only**

```c
typedef struct _tiklimit {
    u32 tag;
    u32 value;
} tiklimit;
```

### tikview

**Wii only**

```c
typedef struct _tikview {
    u32 view;
    u64 ticketid;
    u32 devicetype;
    u64 titleid;
    u16 access_mask;
    u8 reserved[0x3c];
    u8 cidx_mask[0x40];
    u16 padding;
    tiklimit limits[8];
} tikview;
```

### tik

**Wii only**

```c
typedef struct _tik {
    sig_issuer issuer;
    u8 fill[63];
    aeskey cipher_title_key;
    u8 fill2;
    u64 ticketid;
    u32 devicetype;
    u64 titleid;
    u16 access_mask;
    u8 reserved[0x3c];
    u8 cidx_mask[0x40];
    u16 padding;
    tiklimit limits[8];
} tik;
```

### tmd_content

**Wii only**

```c
typedef struct _tmd_content {
    u32 cid;
    u16 index;
    u16 type;
    u64 size;
    sha1 hash;
} tmd_content;
```

### tmd

**Changed from libogc** · **Wii only**

```c
typedef struct _tmd {
    sig_issuer issuer;
    u8 version;
    u8 ca_crl_version;
    u8 signer_crl_version;
    u8 fill2;
    u64 sys_version;
    u64 title_id;
    u32 title_type;
    u16 group_id;
    u16 zero;
    u16 region;
    u8 ratings[16];
    u8 reserved[12];
    u8 ipc_mask[12];
    u8 reserved2[18];
    u32 access_rights;
    u16 title_version;
    u16 num_contents;
    u16 boot_index;
    u16 fill3;
    tmd_content contents[];
} tmd;
```

In libogc:

```c
typedef struct _tmd {
    sig_issuer issuer;
    u8 version;
    u8 ca_crl_version;
    u8 signer_crl_version;
    u8 vwii_title;
    u64 sys_version;
    u64 title_id;
    u32 title_type;
    u16 group_id;
    u16 zero;
    u16 region;
    u8 ratings[16];
    u8 reserved[12];
    u8 ipc_mask[12];
    u8 reserved2[18];
    u32 access_rights;
    u16 title_version;
    u16 num_contents;
    u16 boot_index;
    u16 fill3;
    tmd_content contents[];
} tmd;
```

### tmd_view_content

**Wii only**

```c
typedef struct _tmd_view_content {
    u32 cid;
    u16 index;
    u16 type;
    u64 size;
} tmd_view_content;
```

### tmd_view

**Wii only**

```c
typedef struct _tmdview {
    u8 version;
    u8 filler[3];
    u64 sys_version;
    u64 title_id;
    u32 title_type;
    u16 group_id;
    u8 reserved[0x3e];
    u16 title_version;
    u16 num_contents;
    tmd_view_content contents[];
} tmd_view;
```

### cert_header

**Wii only**

```c
typedef struct _cert_header {
    sig_issuer issuer;
    u32 cert_type;
    char cert_name[64];
    u32 cert_id;
} cert_header;
```

### cert_rsa2048

**Wii only**

```c
typedef struct _cert_rsa2048 {
    sig_issuer issuer;
    u32 cert_type;
    char cert_name[64];
    u32 cert_id;
    u8 modulus[256];
    u32 exponent;
    u8 pad[0x34];
} cert_rsa2048;
```

### cert_rsa4096

**Wii only**

```c
typedef struct _cert_rsa4096 {
    sig_issuer issuer;
    u32 cert_type;
    char cert_name[64];
    u32 cert_id;
    u8 modulus[512];
    u32 exponent;
    u8 pad[0x34];
} cert_rsa4096;
```

### cert_ecdsa

**Wii only**

```c
typedef struct _cert_ecdsa {
    sig_issuer issuer;
    u32 cert_type;
    char cert_name[64];
    u32 cert_id;
    u8 r[30];
    u8 s[30];
    u8 pad[0x3c];
} cert_ecdsa;
```

## Types

### sigtype

**Wii only**

```c
typedef u32 sigtype;
```

### sig_header

**Wii only**

```c
typedef sigtype sig_header;
```

### signed_blob

**Wii only**

```c
typedef sig_header signed_blob;
```

### sha1

**Wii only**

```c
typedef u8 sha1[20];
```

### aeskey

**Wii only**

```c
typedef u8 aeskey[16];
```

### sig_issuer

**Wii only**

```c
typedef char sig_issuer[0x40];
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `ES_EINVAL` | `-0x1004` | Wii only |
| `ES_ENOMEM` | `-0x100C` | Wii only |
| `ES_ENOTINIT` | `-0x1100` | Wii only |
| `ES_EALIGN` | `-0x1101` | Wii only |
| `ES_SIG_RSA4096` | `0x10000` | Wii only |
| `ES_SIG_RSA2048` | `0x10001` | Wii only |
| `ES_SIG_ECDSA` | `0x10002` | Wii only |
| `ES_CERT_RSA4096` | `0` | Wii only |
| `ES_CERT_RSA2048` | `1` | Wii only |
| `ES_CERT_ECDSA` | `2` | Wii only |
| `ES_KEY_COMMON` | `4` | Wii only |
| `ES_KEY_SDCARD` | `6` | Wii only |
| `STD_SIGNED_TIK_SIZE` | `( sizeof(tik) + sizeof(sig_rsa2048) )` | Wii only |
| `MAX_NUM_TMD_CONTENTS` | `512` | Wii only |
| `MAX_TMD_SIZE` | `( sizeof(tmd) + MAX_NUM_TMD_CONTENTS*sizeof(tmd_content) )` | Wii only |
| `MAX_SIGNED_TMD_SIZE` | `( MAX_TMD_SIZE + sizeof(sig_rsa2048) )` | Wii only |

## Not in libogc2

These are in libogc's `ogc/es.h`, but not in libogc2.

- `ES_KEY_NANDFS`
- `ES_KEY_BACKUP`
- `ES_KEY_KOREAN`
- `ES_GetConsumptionCount()`
- `ES_GetConsumption()`
- `ES_DiGetTMDViewSize()`
- `ES_DiGetTMDView()`
- `ES_DiGetTicketView()`
- `ES_DiVerifyWithTicketView()`
- `ES_ExportTitleInit()`
- `ES_ExportContentBegin()`
- `ES_ExportContentData()`
- `ES_ExportContentEnd()`
- `ES_ExportTitleDone()`
- `ES_ReimportTitleInit()`
- `ES_VerifySign()`
- `ES_CheckHasKoreanKey()`
