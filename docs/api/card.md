<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/card.h . Do not edit: change the headers, or written/. -->

# ogc/card.h

`#include <ogc/card.h>`

Memory card subsystem.

**Compared with libogc:** 2 new, 3 changed, 6 [no longer there](#not-in-libogc2).

## Functions

### CARD_Init

```c
s32 CARD_Init(const char *gamecode, const char *company);
```

Performs the initialization of the memory card subsystem.

| Parameter | Meaning |
| --- | --- |
| `gamecode` | pointer to a 4byte long string to specify the vendors game code. May be NULL |
| `company` | pointer to a 2byte long string to specify the vendors company code. May be NULL |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Probe

```c
s32 CARD_Probe(s32 chn);
```

Performs a check against the desired EXI channel if a device is inserted.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_ProbeEx

```c
s32 CARD_ProbeEx(s32 chn, s32 *mem_size, s32 *sector_size);
```

Performs a check against the desired EXI channel if a memory card is inserted or mounted.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `mem_size` | *Written to.* pointer to a integer variable, ready to take the resulting value (this param is optional and can be NULL) |
| `sector_size` | *Written to.* pointer to a integer variable, ready to take the resulting value (this param is optional and can be NULL) |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Mount

```c
s32 CARD_Mount(s32 chn, void *workarea, cardcallback detach_cb);
```

Mounts the memory card in the slot CHN. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `workarea` | pointer to memory area to hold the cards system area. The startaddress of the workdarea should be aligned on a 32byte boundery |
| `detach_cb` | pointer to a callback function. This callback function will be called when the card is removed from the slot. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_MountAsync

```c
s32 CARD_MountAsync(
    s32 chn,
    void *workarea,
    cardcallback detach_cb,
    cardcallback attach_cb
);
```

Mounts the memory card in the slot CHN. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `workarea` | pointer to memory area to hold the cards system area. The startaddress of the workdarea should be aligned on a 32byte boundery |
| `detach_cb` | pointer to a callback function. This callback function will be called when the card is removed from the slot. |
| `attach_cb` | pointer to a callback function. This callback function will be called when the mount process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Unmount

```c
s32 CARD_Unmount(s32 chn);
```

Unmounts the memory card in the slot CHN and releases the EXI bus.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Read

```c
s32 CARD_Read(card_file *file, void *buffer, u32 len, u32 offset);
```

Reads the data from the file into the buffer from the given offset with the given length. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `file` | pointer to the [`card_file`](#card_file) structure. It holds the fileinformations to read from. |
| `buffer` | *Written to.* pointer to memory area read-in the data. The startaddress of the buffer should be aligned to a 32byte boundery. |
| `len` | length of data to read. |
| `offset` | offset into the file to read from. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_ReadAsync

```c
s32 CARD_ReadAsync(
    card_file *file,
    void *buffer,
    u32 len,
    u32 offset,
    cardcallback callback
);
```

Reads the data from the file into the buffer from the given offset with the given length. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `file` | pointer to the [`card_file`](#card_file) structure. It holds the fileinformations to read from. |
| `buffer` | *Written to.* pointer to memory area read-in the data. The startaddress of the buffer should be aligned to a 32byte boundery. |
| `len` | length of data to read. |
| `offset` | offset into the file to read from. |
| `callback` | pointer to a callback function. This callback will be called when the read process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Open

```c
s32 CARD_Open(s32 chn, const char *filename, card_file *file);
```

Opens the file with the given filename and fills in the fileinformations.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `filename` | name of the file to open. |
| `file` | *Written to.* pointer to the [`card_file`](#card_file) structure. It receives the fileinformations for later usage. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_OpenEntry

```c
s32 CARD_OpenEntry(s32 chn, card_dir *entry, card_file *file);
```

Opens the file with the given filename and fills in the fileinformations.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `entry` | pointer to the directory entry to open. |
| `file` | *Written to.* pointer to the [`card_file`](#card_file) structure. It receives the fileinformations for later usage. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Close

```c
s32 CARD_Close(card_file *file);
```

Closes the file with the given [`card_file`](#card_file) structure and releases the handle.

| Parameter | Meaning |
| --- | --- |
| `file` | pointer to the [`card_file`](#card_file) structure to close. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Create

```c
s32 CARD_Create(s32 chn, const char *filename, u32 size, card_file *file);
```

Creates a new file with the given filename and fills in the fileinformations. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `filename` | name of the file to create. |
| `size` | size of the newly created file. This must be a multiple of the memory card's sector size. |
| `file` | *Written to.* pointer to the [`card_file`](#card_file) structure. It receives the fileinformations for later usage. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_CreateAsync

```c
s32 CARD_CreateAsync(
    s32 chn,
    const char *filename,
    u32 size,
    card_file *file,
    cardcallback callback
);
```

Creates a new file with the given filename and fills in the fileinformations. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `filename` | name of the file to create. |
| `size` | size of the newly created file. This must be a multiple of the memory card's sector size. |
| `file` | *Written to.* pointer to the [`card_file`](#card_file) structure. It receives the fileinformations for later usage. |
| `callback` | pointer to a callback function. This callback will be called when the create process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_CreateEntry

```c
s32 CARD_CreateEntry(s32 chn, card_dir *direntry, card_file *file);
```

Creates a new file with the given filename and fills in the fileinformations. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `entry` | pointer to the directory entry to create. |
| `file` | *Written to.* pointer to the [`card_file`](#card_file) structure. It receives the fileinformations for later usage. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_CreateEntryAsync

```c
s32 CARD_CreateEntryAsync(
    s32 chn,
    card_dir *direntry,
    card_file *file,
    cardcallback callback
);
```

Creates a new file with the given filename and fills in the fileinformations. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `entry` | pointer to the directory entry to create |
| `file` | *Written to.* pointer to the [`card_file`](#card_file) structure. It receives the fileinformations for later usage. |
| `callback` | pointer to a callback function. This callback will be called when the create process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Delete

```c
s32 CARD_Delete(s32 chn, const char *filename);
```

Deletes a file with the given filename. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `filename` | name of the file to delete. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_DeleteAsync

```c
s32 CARD_DeleteAsync(s32 chn, const char *filename, cardcallback callback);
```

Deletes a file with the given filename. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `filename` | name of the file to delete. |
| `callback` | pointer to a callback function. This callback will be called when the delete process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_DeleteEntry

```c
s32 CARD_DeleteEntry(s32 chn, card_dir *dir_entry);
```

Deletes a file with the given directory entry informations.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `dir_entry` | pointer to the [`card_dir`](#card_dir) structure which holds the informations for the delete operation. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_DeleteEntryAsync

```c
s32 CARD_DeleteEntryAsync(
    s32 chn,
    card_dir *dir_entry,
    cardcallback callback
);
```

Deletes a file with the given directory entry informations. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `dir_entry` | pointer to the [`card_dir`](#card_dir) structure which holds the informations for the delete operation. |
| `callback` | pointer to a callback function. This callback will be called when the delete process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Write

**Changed from libogc**

```c
s32 CARD_Write(card_file *file, const void *buffer, u32 len, u32 offset);
```

In libogc:

```c
s32 CARD_Write(card_file *file, void *buffer, u32 len, u32 offset);
```

Writes the data to the file from the buffer to the given offset with the given length. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `file` | pointer to the [`card_file`](#card_file) structure which holds the fileinformations. |
| `buffer` | pointer to the memory area to read from. The startaddress of the buffer should be aligned on a 32byte boundery. |
| `len` | length of data to write. |
| `offset` | starting point in the file to start writing. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_WriteAsync

**Changed from libogc**

```c
s32 CARD_WriteAsync(
    card_file *file,
    const void *buffer,
    u32 len,
    u32 offset,
    cardcallback callback
);
```

In libogc:

```c
s32 CARD_WriteAsync(
    card_file *file,
    void *buffer,
    u32 len,
    u32 offset,
    cardcallback callback
);
```

Writes the data to the file from the buffer to the given offset with the given length. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `file` | pointer to the [`card_file`](#card_file) structure which holds the fileinformations. |
| `buffer` | pointer to the memory area to read from. The startaddress of the buffer should be aligned on a 32byte boundery. |
| `len` | length of data to write. |
| `offset` | starting point in the file to start writing. |
| `callback` | pointer to a callback function. This callback will be called when the write process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_GetErrorCode

```c
s32 CARD_GetErrorCode(s32 chn);
```

Returns the result code from the last operation.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |

**Returns** [card error codes](#memory-card-error-codes) of last operation

### CARD_FindFirst

```c
s32 CARD_FindFirst(s32 chn, card_dir *dir, bool showall);
```

Start to iterate thru the memory card's directory structure and returns the first directory entry.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `dir` | *Written to.* pointer to [`card_dir`](#card_dir) structure to receive the result set. |
| `showall` | Whether to show all files of the memory card or only those which are identified by the company and gamecode string. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_FindNext

```c
s32 CARD_FindNext(card_dir *dir);
```

Returns the next directory entry from the memory cards directory structure.

| Parameter | Meaning |
| --- | --- |
| `dir` | *Written to.* pointer to [`card_dir`](#card_dir) structure to receive the result set. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_GetDirectory

```c
s32 CARD_GetDirectory(
    s32 chn,
    card_dir *dir_entries,
    s32 *count,
    bool showall
);
```

Returns the directory entries. size of entries is max. 128.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot |
| `dir_entries` | *Written to.* pointer to [`card_dir`](#card_dir) structure to receive the result set. |
| `count` | *Written to.* pointer to an integer to receive the counted entries. |
| `showall` | Whether to show all files of the memory card or only those which are identified by the company and gamecode string. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_GetMemSize

**New in libogc2**

```c
s32 CARD_GetMemSize(s32 chn, u16 *mem_size);
```

### CARD_GetSectorSize

```c
s32 CARD_GetSectorSize(s32 chn, u32 *sector_size);
```

Returns the next directory entry from the memory cards directory structure.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `sector_size` | *Written to.* pointer to receive the result. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_GetBlockCount

**Changed from libogc**

```c
s32 CARD_GetBlockCount(s32 chn, u16 *block_count);
```

In libogc:

```c
s32 CARD_GetBlockCount(s32 chn, u32 *block_count);
```

Returns the next directory entry from the memory cards directory structure.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `block_count` | *Written to.* pointer to receive the result. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_GetStatus

```c
s32 CARD_GetStatus(s32 chn, s32 fileno, card_stat *stats);
```

Get additional file statistic informations.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `fileno` | file index. returned by a previous call to [`CARD_Open()`](#card_open). |
| `stats` | *Written to.* pointer to receive the result set. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_SetStatus

```c
s32 CARD_SetStatus(s32 chn, s32 fileno, card_stat *stats);
```

Set additional file statistic informations. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `fileno` | file index. returned by a previous call to [`CARD_Open()`](#card_open). |
| `stats` | *Written to.* pointer which holds the informations to set. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_SetStatusAsync

```c
s32 CARD_SetStatusAsync(
    s32 chn,
    s32 fileno,
    card_stat *stats,
    cardcallback callback
);
```

Set additional file statistic informations. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `fileno` | file index. returned by a previous call to [`CARD_Open()`](#card_open). |
| `stats` | *Written to.* pointer which holds the informations to set. |
| `callback` | pointer to a callback function. This callback will be called when the setstatus process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_GetAttributes

```c
s32 CARD_GetAttributes(s32 chn, s32 fileno, u8 *attr);
```

Get additional file attributes. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `fileno` | file index. returned by a previous call to [`CARD_Open()`](#card_open). |
| `attr` | *Written to.* pointer to receive attribute value. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_SetAttributes

```c
s32 CARD_SetAttributes(s32 chn, s32 fileno, u8 attr);
```

Set additional file attributes. Synchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `fileno` | file index. returned by a previous call to [`CARD_Open()`](#card_open). |
| `attr` | attribute value to set. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_SetAttributesAsync

```c
s32 CARD_SetAttributesAsync(
    s32 chn,
    s32 fileno,
    u8 attr,
    cardcallback callback
);
```

Set additional file attributes. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `fileno` | file index. returned by a previous call to [`CARD_Open()`](#card_open). |
| `attr` | attribute value to set. |
| `callback` | pointer to a callback function. This callback will be called when the setattributes process has finished. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_Format

```c
s32 CARD_Format(s32 chn);
```

Not finished function

### CARD_FormatAsync

```c
s32 CARD_FormatAsync(s32 chn, cardcallback callback);
```

Not finished function

### CARD_SetCompany

```c
s32 CARD_SetCompany(const char *company);
```

Set additional file attributes. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |

**Returns** [card error codes](#memory-card-error-codes)

### CARD_SetGamecode

```c
s32 CARD_SetGamecode(const char *gamecode);
```

Set additional file attributes. This function returns immediately. Asynchronous version.

| Parameter | Meaning |
| --- | --- |
| `chn` | CARD slot. |

**Returns** [card error codes](#memory-card-error-codes)

## Macros

### CARD_GetBannerFmt

```c
#define CARD_GetBannerFmt(stat) (((stat)->banner_fmt)&CARD_BANNER_MASK)
```

### CARD_SetBannerFmt

```c
#define CARD_SetBannerFmt(stat, fmt) ((stat)->banner_fmt = (u8)(((stat)->banner_fmt&~CARD_BANNER_MASK)|(fmt)))
```

### CARD_GetIconFmt

```c
#define CARD_GetIconFmt(stat, n) (((stat)->icon_fmt>>(2*(n)))&CARD_ICON_MASK)
```

### CARD_SetIconFmt

```c
#define CARD_SetIconFmt(stat, n, fmt) ((stat)->icon_fmt = (u16)(((stat)->icon_fmt&~(CARD_ICON_MASK<<(2*(n))))|((fmt)<<(2*(n)))))
```

### CARD_GetIconSpeed

```c
#define CARD_GetIconSpeed(stat, n) (((stat)->icon_speed>>(2*(n)))&~CARD_SPEED_MASK);
```

### CARD_SetIconSpeed

```c
#define CARD_SetIconSpeed(stat, n, speed) ((stat)->icon_speed = (u16)(((stat)->icon_fmt&~(CARD_SPEED_MASK<<(2*(n))))|((speed)<<(2*(n)))))
```

### CARD_SetIconAddr

```c
#define CARD_SetIconAddr(stat, addr) ((stat)->icon_addr = (u32)(addr))
```

### CARD_SetCommentAddr

```c
#define CARD_SetCommentAddr(stat, addr) ((stat)->comment_addr = (u32)(addr))
```

## Structures

### card_file

```c
typedef struct _card_file {
    s32 chn;
    s32 filenum;
    s32 offset;
    s32 len;
    u16 iblock;
} card_file;
```

structure to hold the fileinformations upon open and for later use.

| Field | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `filenum` | file index in the card directory structure. |
| `offset` | offset into the file. |
| `len` | length of file. |
| `iblock` | block index on memory card. |

### card_dir

```c
typedef struct _card_dir {
    s32 chn;
    u32 fileno;
    u32 filelen;
    u8 permissions;
    char filename[CARD_FILENAMELEN];
    u8 gamecode[4];
    u8 company[2];
    bool showall;
} card_dir;
```

structure to hold the information of a directory entry

| Field | Meaning |
| --- | --- |
| `chn` | CARD slot. |
| `fileno` | file index in the card directory structure. |
| `filelen` | length of file. |
| `filename` | name of the file on card. |
| `gamecode` | string identifier \<=4. |
| `company` | string identifier \<=2. |
| `showall` | boolean flag whether to showall entries or ony those identified by card_gamecode and card_company, previously set within the call to [`CARD_Init()`](#card_init) |

### card_stat

```c
typedef struct _card_stat {
    char filename[CARD_FILENAMELEN];
    u32 len;
    u32 time;
    u8 gamecode[4];
    u8 company[2];
    u8 banner_fmt;
    u32 icon_addr;
    u16 icon_fmt;
    u16 iconfmt[CARD_MAXICONS];
    u16 icon_speed;
    u16 iconspeed[CARD_MAXICONS];
    u32 comment_addr;
    u32 offset_banner;
    u32 offset_banner_tlut;
    u32 offset_icon[CARD_MAXICONS];
    u32 offset_icon_tlut[CARD_MAXICONS];
    u32 offset_data;
} card_stat;
```

structure to hold the additional statistical informations.

| Field | Meaning |
| --- | --- |
| `filename` | name of the file on card. |
| `len` | length of file. |
| `gamecode` | string identifier \<=4. |
| `company` | string identifier \<=2. |
| `banner_fmt` | format of banner. |
| `icon_addr` | icon image address in file. |
| `icon_speed` | speed of an animated icon. |
| `comment_addr` | address in file of the comment block. |
| `offset_banner` | offset in file to the banner's image data. |
| `offset_banner_tlut` | offset in file to the banner's texture lookup table. |
| `offset_icon` | array of offsets in file to the icon's image data \<CARD_MAXICONS. |
| `offset_icon_tlut` | offset in file to the icons's texture lookup table. |
| `offset_data` | offset to additional data. |

## Types

### cardcallback

```c
typedef void(* cardcallback) (s32 chan, s32 result);
```

function pointer typedef for the user's operation callback

## Constants

### Memory card slots

| Name | Value | Meaning |
| --- | --- | --- |
| `CARD_SLOTA` | `0` | memory card slot A |
| `CARD_SLOTB` | `1` | memory card slot B |

### Memory card error codes

| Name | Value | Meaning |
| --- | --- | --- |
| `CARD_ERROR_UNLOCKED` | `1` | card beeing unlocked or allready unlocked. |
| `CARD_ERROR_READY` | `0` | card is ready. |
| `CARD_ERROR_BUSY` | `-1` | card is busy. |
| `CARD_ERROR_WRONGDEVICE` | `-2` | wrong device connected in slot |
| `CARD_ERROR_NOCARD` | `-3` | no memory card in slot |
| `CARD_ERROR_NOFILE` | `-4` | specified file not found |
| `CARD_ERROR_IOERROR` | `-5` | internal EXI I/O error |
| `CARD_ERROR_BROKEN` | `-6` | directory structure or file entry broken |
| `CARD_ERROR_EXIST` | `-7` | file allready exists with the specified parameters |
| `CARD_ERROR_NOENT` | `-8` | found no empty block to create the file |
| `CARD_ERROR_INSSPACE` | `-9` | not enough space to write file to memory card |
| `CARD_ERROR_NOPERM` | `-10` | not enough permissions to operate on the file |
| `CARD_ERROR_LIMIT` | `-11` | card size limit reached |
| `CARD_ERROR_NAMETOOLONG` | `-12` | filename too long |
| `CARD_ERROR_ENCODING` | `-13` | font encoding PAL/SJIS mismatch |
| `CARD_ERROR_CANCELED` | `-14` | card operation canceled |
| `CARD_ERROR_FATAL_ERROR` | `-128` | fatal error, non recoverable |

### Other constants

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `CARD_WORKAREA` | `(5*8*1024)` | minimum size of the workarea passed to Mount\[Async\]\() | New |
| `CARD_READSIZE` | `512` | minimum size of block to read from memory card |  |
| `CARD_FILENAMELEN` | `32` | maximum filename length |  |
| `CARD_MAXFILES` | `127` | maximum number of files on the memory card |  |
| `CARD_ATTRIB_PUBLIC` | `0x04` |  |  |
| `CARD_ATTRIB_NOCOPY` | `0x08` |  |  |
| `CARD_ATTRIB_NOMOVE` | `0x10` |  |  |
| `CARD_BANNER_W` | `96` |  |  |
| `CARD_BANNER_H` | `32` |  |  |
| `CARD_BANNER_NONE` | `0x00` |  |  |
| `CARD_BANNER_CI` | `0x01` |  |  |
| `CARD_BANNER_RGB` | `0x02` |  |  |
| `CARD_BANNER_MASK` | `0x03` |  |  |
| `CARD_MAXICONS` | `8` |  |  |
| `CARD_ICON_W` | `32` |  |  |
| `CARD_ICON_H` | `32` |  |  |
| `CARD_ICON_NONE` | `0x00` |  |  |
| `CARD_ICON_CI` | `0x01` |  |  |
| `CARD_ICON_RGB` | `0x02` |  |  |
| `CARD_ICON_MASK` | `0x03` |  |  |
| `CARD_ANIM_LOOP` | `0x00` |  |  |
| `CARD_ANIM_BOUNCE` | `0x04` |  |  |
| `CARD_ANIM_MASK` | `0x04` |  |  |
| `CARD_SPEED_END` | `0x00` |  |  |
| `CARD_SPEED_FAST` | `0x01` |  |  |
| `CARD_SPEED_MIDDLE` | `0x02` |  |  |
| `CARD_SPEED_SLOW` | `0x03` |  |  |
| `CARD_SPEED_MASK` | `0x03` |  |  |

## Not in libogc2

These are in libogc's `ogc/card.h`, but not in libogc2.

- `CARD_WORKAREA_SIZE`
- `card_direntry`
- `CARD_GetStatusEx()`
- `CARD_SetStatusEx()`
- `CARD_GetSerialNo()`
- `CARD_GetFreeBlocks()`
