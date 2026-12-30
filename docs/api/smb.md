<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/smb.h . Do not edit: change the headers, or written/. -->

# smb.h

`#include <smb.h>`

**Compared with libogc:** 1 changed.

## Functions

### smbInitDevice

```c
bool smbInitDevice(
    const char *name,
    const char *user,
    const char *password,
    const char *share,
    const char *ip
);
```

Prototypes

### smbInit

```c
bool smbInit(
    const char *user,
    const char *password,
    const char *share,
    const char *ip
);
```

### smbClose

```c
void smbClose(const char *name);
```

### smbCheckConnection

```c
bool smbCheckConnection(const char *name);
```

### smbSetSearchFlags

```c
void smbSetSearchFlags(unsigned short flags);
```

### SMB_Connect

```c
s32 SMB_Connect(
    SMBCONN *smbhndl,
    const char *user,
    const char *password,
    const char *share,
    const char *IP
);
```

### SMB_Close

```c
void SMB_Close(SMBCONN smbhndl);
```

### SMB_Reconnect

```c
s32 SMB_Reconnect(SMBCONN *_smbhndl, bool test_conn);
```

### SMB_PathInfo

```c
s32 SMB_PathInfo(const char *filename, SMBDIRENTRY *sdir, SMBCONN smbhndl);
```

### SMB_FindFirst

```c
s32 SMB_FindFirst(
    const char *filename,
    unsigned short flags,
    SMBDIRENTRY *sdir,
    SMBCONN smbhndl
);
```

### SMB_FindNext

```c
s32 SMB_FindNext(SMBDIRENTRY *sdir, SMBCONN smbhndl);
```

### SMB_FindClose

```c
s32 SMB_FindClose(SMBDIRENTRY *sdir, SMBCONN smbhndl);
```

### SMB_OpenFile

```c
SMBFILE SMB_OpenFile(
    const char *filename,
    unsigned short access,
    unsigned short creation,
    SMBCONN smbhndl
);
```

### SMB_CloseFile

```c
void SMB_CloseFile(SMBFILE sfid);
```

### SMB_ReadFile

```c
s32 SMB_ReadFile(char *buffer, size_t size, off_t offset, SMBFILE sfid);
```

### SMB_WriteFile

```c
s32 SMB_WriteFile(
    const char *buffer,
    size_t size,
    off_t offset,
    SMBFILE sfid
);
```

### SMB_CreateDirectory

```c
s32 SMB_CreateDirectory(const char *dirname, SMBCONN smbhndl);
```

### SMB_DeleteDirectory

```c
s32 SMB_DeleteDirectory(const char *dirname, SMBCONN smbhndl);
```

### SMB_DeleteFile

```c
s32 SMB_DeleteFile(const char *filename, SMBCONN smbhndl);
```

### SMB_Rename

```c
s32 SMB_Rename(const char *filename, const char *newname, SMBCONN smbhndl);
```

### SMB_DiskInformation

```c
s32 SMB_DiskInformation(struct statvfs *buf, SMBCONN smbhndl);
```

## Structures

### SMBDIRENTRY

**Changed from libogc**

```c
struct SMBDIRENTRY {
    u64 size;
    u64 ctime;
    u64 atime;
    u64 mtime;
    u32 attributes;
    u16 sid;
    char name[765+1];
};
```

In libogc:

```c
struct SMBDIRENTRY {
    u64 size;
    u64 ctime;
    u64 atime;
    u64 mtime;
    u32 attributes;
    u16 sid;
    char name[768];
};
```

## Types

### SMBCONN

```c
typedef u32 SMBCONN;
```

### SMBFILE

```c
typedef void* SMBFILE;
```

## Constants

### Other constants

| Name | Value | Meaning |
| --- | --- | --- |
| `SMB_MAXPATH` | `4096` |  |
| `SMB_SUCCESS` | `0` | SMB Error codes |
| `SMB_ERROR` | `-1` |  |
| `SMB_BAD_PROTOCOL` | `-2` |  |
| `SMB_BAD_COMMAND` | `-3` |  |
| `SMB_PROTO_FAIL` | `-4` |  |
| `SMB_NOT_USER` | `-5` |  |
| `SMB_BAD_KEYLEN` | `-6` |  |
| `SMB_BAD_DATALEN` | `-7` |  |
| `SMB_BAD_LOGINDATA` | `-8` |  |
| `SMB_OF_OPEN` | `1` | SMB File Open Function |
| `SMB_OF_TRUNCATE` | `2` |  |
| `SMB_OF_CREATE` | `16` |  |
| `SMB_SRCH_READONLY` | `1` | FileSearch |
| `SMB_SRCH_HIDDEN` | `2` |  |
| `SMB_SRCH_SYSTEM` | `4` |  |
| `SMB_SRCH_VOLUME` | `8` |  |
| `SMB_SRCH_DIRECTORY` | `16` |  |
| `SMB_SRCH_ARCHIVE` | `32` |  |
| `SMB_OPEN_READING` | `0` | SMB File Access Modes |
| `SMB_OPEN_WRITING` | `1` |  |
| `SMB_OPEN_READWRITE` | `2` |  |
| `SMB_OPEN_COMPATIBLE` | `0` |  |
| `SMB_DENY_READWRITE` | `0x10` |  |
| `SMB_DENY_WRITE` | `0x20` |  |
| `SMB_DENY_READ` | `0x30` |  |
| `SMB_DENY_NONE` | `0x40` |  |
