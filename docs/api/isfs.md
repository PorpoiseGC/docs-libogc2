<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/isfs.h . Do not edit: change the headers, or written/. -->

# ogc/isfs.h

`#include <ogc/isfs.h>`

**Wii only**

**Compared with libogc:** no differences.

## Functions

### ISFS_Initialize

**Wii only**

```c
s32 ISFS_Initialize(void);
```

### ISFS_Deinitialize

**Wii only**

```c
s32 ISFS_Deinitialize(void);
```

### ISFS_Format

**Wii only**

```c
s32 ISFS_Format(void);
```

### ISFS_FormatAsync

**Wii only**

```c
s32 ISFS_FormatAsync(isfscallback cb, void *usrdata);
```

### ISFS_Open

**Wii only**

```c
s32 ISFS_Open(const char *filepath, u8 mode);
```

### ISFS_OpenAsync

**Wii only**

```c
s32 ISFS_OpenAsync(
    const char *filepath,
    u8 mode,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_Close

**Wii only**

```c
s32 ISFS_Close(s32 fd);
```

### ISFS_CloseAsync

**Wii only**

```c
s32 ISFS_CloseAsync(s32 fd, isfscallback cb, void *usrdata);
```

### ISFS_Delete

**Wii only**

```c
s32 ISFS_Delete(const char *filepath);
```

### ISFS_DeleteAsync

**Wii only**

```c
s32 ISFS_DeleteAsync(const char *filepath, isfscallback cb, void *usrdata);
```

### ISFS_ReadDir

**Wii only**

```c
s32 ISFS_ReadDir(const char *filepath, char *name_list, u32 *num);
```

### ISFS_ReadDirAsync

**Wii only**

```c
s32 ISFS_ReadDirAsync(
    const char *filepath,
    char *name_list,
    u32 *num,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_CreateFile

**Wii only**

```c
s32 ISFS_CreateFile(
    const char *filepath,
    u8 attributes,
    u8 owner_perm,
    u8 group_perm,
    u8 other_perm
);
```

### ISFS_CreateFileAsync

**Wii only**

```c
s32 ISFS_CreateFileAsync(
    const char *filepath,
    u8 attributes,
    u8 owner_perm,
    u8 group_perm,
    u8 other_perm,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_Write

**Wii only**

```c
s32 ISFS_Write(s32 fd, const void *buffer, u32 length);
```

### ISFS_WriteAsync

**Wii only**

```c
s32 ISFS_WriteAsync(
    s32 fd,
    const void *buffer,
    u32 length,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_Read

**Wii only**

```c
s32 ISFS_Read(s32 fd, void *buffer, u32 length);
```

### ISFS_ReadAsync

**Wii only**

```c
s32 ISFS_ReadAsync(
    s32 fd,
    void *buffer,
    u32 length,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_Seek

**Wii only**

```c
s32 ISFS_Seek(s32 fd, s32 where, s32 whence);
```

### ISFS_SeekAsync

**Wii only**

```c
s32 ISFS_SeekAsync(
    s32 fd,
    s32 where,
    s32 whence,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_CreateDir

**Wii only**

```c
s32 ISFS_CreateDir(
    const char *filepath,
    u8 attributes,
    u8 owner_perm,
    u8 group_perm,
    u8 other_perm
);
```

### ISFS_CreateDirAsync

**Wii only**

```c
s32 ISFS_CreateDirAsync(
    const char *filepath,
    u8 attributes,
    u8 owner_perm,
    u8 group_perm,
    u8 other_perm,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_GetStats

**Wii only**

```c
s32 ISFS_GetStats(void *stats);
```

### ISFS_GetStatsAsync

**Wii only**

```c
s32 ISFS_GetStatsAsync(void *stats, isfscallback cb, void *usrdata);
```

### ISFS_GetFileStats

**Wii only**

```c
s32 ISFS_GetFileStats(s32 fd, fstats *status);
```

### ISFS_GetFileStatsAsync

**Wii only**

```c
s32 ISFS_GetFileStatsAsync(
    s32 fd,
    fstats *status,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_GetAttr

**Wii only**

```c
s32 ISFS_GetAttr(
    const char *filepath,
    u32 *ownerID,
    u16 *groupID,
    u8 *attributes,
    u8 *ownerperm,
    u8 *groupperm,
    u8 *otherperm
);
```

### ISFS_GetAttrAsync

**Wii only**

```c
s32 ISFS_GetAttrAsync(
    const char *filepath,
    u32 *ownerID,
    u16 *groupID,
    u8 *attributes,
    u8 *ownerperm,
    u8 *groupperm,
    u8 *otherperm,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_Rename

**Wii only**

```c
s32 ISFS_Rename(const char *filepathOld, const char *filepathNew);
```

### ISFS_RenameAsync

**Wii only**

```c
s32 ISFS_RenameAsync(
    const char *filepathOld,
    const char *filepathNew,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_SetAttr

**Wii only**

```c
s32 ISFS_SetAttr(
    const char *filepath,
    u32 ownerID,
    u16 groupID,
    u8 attributes,
    u8 ownerperm,
    u8 groupperm,
    u8 otherperm
);
```

### ISFS_SetAttrAsync

**Wii only**

```c
s32 ISFS_SetAttrAsync(
    const char *filepath,
    u32 ownerID,
    u16 groupID,
    u8 attributes,
    u8 ownerperm,
    u8 groupperm,
    u8 otherperm,
    isfscallback cb,
    void *usrdata
);
```

### ISFS_GetUsage

**Wii only**

```c
s32 ISFS_GetUsage(const char *filepath, u32 *usage1, u32 *usage2);
```

### ISFS_GetUsageAsync

**Wii only**

```c
s32 ISFS_GetUsageAsync(
    const char *filepath,
    u32 *usage1,
    u32 *usage2,
    isfscallback cb,
    void *usrdata
);
```

## Structures

### fstats

**Wii only**

```c
typedef struct _fstats {
    u32 file_length;
    u32 file_pos;
} fstats;
```

## Types

### isfscallback

**Wii only**

```c
typedef s32(* isfscallback) (s32 result, void *usrdata);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `ISFS_MAXPATH` | `IPC_MAXPATH_LEN` | Wii only |
| `ISFS_OPEN_READ` | `0x01` | Wii only |
| `ISFS_OPEN_WRITE` | `0x02` | Wii only |
| `ISFS_OPEN_RW` | `(ISFS_OPEN_READ \| ISFS_OPEN_WRITE)` | Wii only |
| `ISFS_OK` | `0` | Wii only |
| `ISFS_ENOMEM` | `-22` | Wii only |
| `ISFS_EINVAL` | `-101` | Wii only |
