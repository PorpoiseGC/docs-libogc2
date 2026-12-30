<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/sdcard/card_io.h . Do not edit: change the headers, or written/. -->

# sdcard/card_io.h

`#include <sdcard/card_io.h>`

**Compared with libogc:** 51 new, 1 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### sdgecko_initIODefault

```c
void sdgecko_initIODefault(void);
```

### sdgecko_initIO

```c
s32 sdgecko_initIO(s32 drv_no);
```

### sdgecko_preIO

```c
s32 sdgecko_preIO(s32 drv_no);
```

### sdgecko_enableCRC

**New in libogc2**

```c
s32 sdgecko_enableCRC(s32 drv_no, bool enable);
```

### sdgecko_readCID

```c
s32 sdgecko_readCID(s32 drv_no);
```

### sdgecko_readCSD

```c
s32 sdgecko_readCSD(s32 drv_no);
```

### sdgecko_readStatus

```c
s32 sdgecko_readStatus(s32 drv_no);
```

### sdgecko_readSector

**New in libogc2**

```c
s32 sdgecko_readSector(s32 drv_no, void *buf, u32 sector_no);
```

### sdgecko_readSectors

```c
s32 sdgecko_readSectors(
    s32 drv_no,
    u32 sector_no,
    u32 num_sectors,
    void *buf
);
```

### sdgecko_writeSector

**New in libogc2**

```c
s32 sdgecko_writeSector(s32 drv_no, const void *buf, u32 sector_no);
```

### sdgecko_writeSectors

```c
s32 sdgecko_writeSectors(
    s32 drv_no,
    u32 sector_no,
    u32 num_sectors,
    const void *buf
);
```

### sdgecko_doUnmount

```c
s32 sdgecko_doUnmount(s32 drv_no);
```

### sdgecko_insertedCB

**New in libogc2**

```c
void sdgecko_insertedCB(s32 drv_no);
```

### sdgecko_ejectedCB

**New in libogc2**

```c
void sdgecko_ejectedCB(s32 drv_no);
```

### sdgecko_getDevice

**New in libogc2**

```c
u32 sdgecko_getDevice(s32 drv_no);
```

### sdgecko_setDevice

**New in libogc2**

```c
void sdgecko_setDevice(s32 drv_no, u32 dev);
```

### sdgecko_getSpeed

```c
u32 sdgecko_getSpeed(s32 drv_no);
```

### sdgecko_setSpeed

```c
void sdgecko_setSpeed(s32 drv_no, u32 freq);
```

### sdgecko_getPageSize

**New in libogc2**

```c
u32 sdgecko_getPageSize(s32 drv_no);
```

### sdgecko_setPageSize

**New in libogc2**

```c
s32 sdgecko_setPageSize(s32 drv_no, u32 size);
```

### sdgecko_getAddressingType

**Changed from libogc**

```c
u32 sdgecko_getAddressingType(s32 drv_no);
```

In libogc:

```c
card_addressing_type_t sdgecko_getAddressingType(s32 drv_no);
```

### sdgecko_getTransferMode

**New in libogc2**

```c
u32 sdgecko_getTransferMode(s32 drv_no);
```

### sdgecko_isInserted

**New in libogc2**

```c
bool sdgecko_isInserted(s32 drv_no);
```

### sdgecko_isInitialized

**New in libogc2**

```c
bool sdgecko_isInitialized(s32 drv_no);
```

## Macros

### MANUFACTURER_ID

```c
#define MANUFACTURER_ID(drv_no) ((u8)(g_CID[drv_no][0]))
```

### OEM_APPLICATION_ID

**New in libogc2**

```c
#define OEM_APPLICATION_ID(drv_no) ((char[2]){g_CID[drv_no][1],g_CID[drv_no][2]})
```

### PRODUCT_NAME

**New in libogc2**

```c
#define PRODUCT_NAME(drv_no) ((char[5]){g_CID[drv_no][3],g_CID[drv_no][4],g_CID[drv_no][5],g_CID[drv_no][6],g_CID[drv_no][7]})
```

### PRODUCT_REVISION

**New in libogc2**

```c
#define PRODUCT_REVISION(drv_no) ((u8)(g_CID[drv_no][8]))
```

### PRODUCT_SERIAL_NUMBER

**New in libogc2**

```c
#define PRODUCT_SERIAL_NUMBER(drv_no) ((u32)((g_CID[drv_no][9]<<24)|(g_CID[drv_no][10]<<16)|(g_CID[drv_no][11]<<8)|g_CID[drv_no][12]))
```

### MANUFACTURING_DATE

**New in libogc2**

```c
#define MANUFACTURING_DATE(drv_no) ((u16)(((g_CID[drv_no][13]&0x0f)<<8)|g_CID[drv_no][14]))
```

### CSD_STRUCTURE

**New in libogc2**

```c
#define CSD_STRUCTURE(drv_no) ((u8)((g_CSD[drv_no][0]>>6)&0x03))
```

### TRAN_SPEED

**New in libogc2**

```c
#define TRAN_SPEED(drv_no) ((u8)(g_CSD[drv_no][3]))
```

### CCC

**New in libogc2**

```c
#define CCC(drv_no) ((u16)((g_CSD[drv_no][4]<<4)|((g_CSD[drv_no][5]>>4)&0x0f)))
```

### READ_BL_LEN

```c
#define READ_BL_LEN(drv_no) ((u8)(g_CSD[drv_no][5]&0x0f))
```

### C_SIZE

```c
#define C_SIZE(drv_no) ((u16)(((g_CSD[drv_no][6]&0x03)<<10)|(g_CSD[drv_no][7]<<2)|((g_CSD[drv_no][8]>>6)&0x03)))
```

### C_SIZE_MULT

```c
#define C_SIZE_MULT(drv_no) ((u8)(((g_CSD[drv_no][9]&0x03)<<1)|((g_CSD[drv_no][10]>>7)&0x01)))
```

### C_SIZE1

**New in libogc2**

```c
#define C_SIZE1(drv_no) ((u32)(((g_CSD[drv_no][7]&0x3f)<<16)|(g_CSD[drv_no][8]<<8)|g_CSD[drv_no][9]))
```

### C_SIZE2

**New in libogc2**

```c
#define C_SIZE2(drv_no)
```

### WRITE_BL_LEN

```c
#define WRITE_BL_LEN(drv_no) ((u8)(((g_CSD[drv_no][12]&0x03)<<2)|((g_CSD[drv_no][13]>>6)&0x03)))
```

### PERM_WRITE_PROTECT

**New in libogc2**

```c
#define PERM_WRITE_PROTECT(drv_no) ((u8)((g_CSD[drv_no][14]>>5)&0x01))
```

### TMP_WRITE_PROTECT

**New in libogc2**

```c
#define TMP_WRITE_PROTECT(drv_no) ((u8)((g_CSD[drv_no][14]>>4)&0x01))
```

### DAT_BUS_WIDTH

**New in libogc2**

```c
#define DAT_BUS_WIDTH(drv_no) ((u8)((g_CardStatus[drv_no][0]>>6)&0x03))
```

### SECURED_MODE

**New in libogc2**

```c
#define SECURED_MODE(drv_no) ((u8)((g_CardStatus[drv_no][0]>>5)&0x01))
```

### SECURE_CMD_STATUS

**New in libogc2**

```c
#define SECURE_CMD_STATUS(drv_no) ((u8)(g_CardStatus[drv_no][1]&0x07))
```

### SD_CARD_TYPE

**New in libogc2**

```c
#define SD_CARD_TYPE(drv_no) ((u16)((g_CardStatus[drv_no][2]<<8)|g_CardStatus[drv_no][3]))
```

### SIZE_OF_PROTECTED_AREA

**New in libogc2**

```c
#define SIZE_OF_PROTECTED_AREA(drv_no)
```

### SPEED_CLASS

**New in libogc2**

```c
#define SPEED_CLASS(drv_no) ((u8)(g_CardStatus[drv_no][8]))
```

### PERFORMANCE_MOVE

**New in libogc2**

```c
#define PERFORMANCE_MOVE(drv_no) ((u8)(g_CardStatus[drv_no][9]))
```

### AU_SIZE

**New in libogc2**

```c
#define AU_SIZE(drv_no) ((u8)((g_CardStatus[drv_no][10]>>4)&0x0f))
```

### ERASE_SIZE

**New in libogc2**

```c
#define ERASE_SIZE(drv_no) ((u16)((g_CardStatus[drv_no][11]<<8)|g_CardStatus[drv_no][12]))
```

### ERASE_TIMEOUT

**New in libogc2**

```c
#define ERASE_TIMEOUT(drv_no) ((u8)((g_CardStatus[drv_no][13]>>2)&0x3f))
```

### ERASE_OFFSET

**New in libogc2**

```c
#define ERASE_OFFSET(drv_no) ((u8)(g_CardStatus[drv_no][13]&0x03))
```

### UHS_SPEED_GRADE

**New in libogc2**

```c
#define UHS_SPEED_GRADE(drv_no) ((u8)((g_CardStatus[drv_no][14]>>4)&0x0f))
```

### UHS_AU_SIZE

**New in libogc2**

```c
#define UHS_AU_SIZE(drv_no) ((u8)(g_CardStatus[drv_no][14]&0x0f))
```

### VIDEO_SPEED_CLASS

**New in libogc2**

```c
#define VIDEO_SPEED_CLASS(drv_no) ((u8)(g_CardStatus[drv_no][15]))
```

### VSC_AU_SIZE

**New in libogc2**

```c
#define VSC_AU_SIZE(drv_no) ((u16)(((g_CardStatus[drv_no][16]&0x03)<<8)|g_CardStatus[drv_no][17]))
```

### SUS_ADDR

**New in libogc2**

```c
#define SUS_ADDR(drv_no)
```

### APP_PERF_CLASS

**New in libogc2**

```c
#define APP_PERF_CLASS(drv_no) ((u8)(g_CardStatus[drv_no][21]&0x0f))
```

### PERFORMANCE_ENHANCE

**New in libogc2**

```c
#define PERFORMANCE_ENHANCE(drv_no) ((u8)(g_CardStatus[drv_no][22]))
```

### WP_UPC_SUPPORT

**New in libogc2**

```c
#define WP_UPC_SUPPORT(drv_no) ((u8)((g_CardStatus[drv_no][24]>>3)&0x01))
```

### BOOT_PARTITION_SUPPORT

**New in libogc2**

```c
#define BOOT_PARTITION_SUPPORT(drv_no) ((u8)((g_CardStatus[drv_no][24]>>2)&0x01))
```

### DISCARD_SUPPORT

**New in libogc2**

```c
#define DISCARD_SUPPORT(drv_no) ((u8)((g_CardStatus[drv_no][24]>>1)&0x01))
```

### FULE_SUPPORT

**New in libogc2**

```c
#define FULE_SUPPORT(drv_no) ((u8)(g_CardStatus[drv_no][24]&0x01))
```

## Types

### CARDIO_ADDRESSING_BYTE and others

**New in libogc2**

```c
enum {
    CARDIO_ADDRESSING_BYTE = 0,
    CARDIO_ADDRESSING_BLOCK,
};
```

### CARDIO_TRANSFER_IMM and others

**New in libogc2**

```c
enum {
    CARDIO_TRANSFER_IMM = 0,
    CARDIO_TRANSFER_DMA,
};
```

## Variables

| Name | Type | Compared |
| --- | --- | --- |
| `g_CSD` | `u8[MAX_DRIVE][16]` |  |
| `g_CID` | `u8[MAX_DRIVE][16]` |  |
| `g_CardStatus` | `u8[MAX_DRIVE][64]` | New |
| `g_mCode` | `u8[MAX_MI_NUM]` | New |
| `g_dCode` | `u16[MAX_MI_NUM][MAX_DI_NUM]` | New |

## Constants

### Other constants

| Name | Value |
| --- | --- |
| `MAX_MI_NUM` | `1` |
| `MAX_DI_NUM` | `5` |
| `PAGE_SIZE256` | `256` |
| `PAGE_SIZE512` | `512` |

## Not in libogc2

These are in libogc's `sdcard/card_io.h`, but not in libogc2.

- `card_addressing_type_t`
