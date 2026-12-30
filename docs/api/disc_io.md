<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/disc_io.h . Do not edit: change the headers, or written/. -->

# ogc/disc_io.h

`#include <ogc/disc_io.h>`

**Compared with libogc:** 7 new, 12 changed, 1 [no longer there](#not-in-libogc2).

## Structures

### DISC_INTERFACE

**Changed from libogc**

```c
struct DISC_INTERFACE_STRUCT {
    DISC_INTERFACE_CONST uint32_t ioType;
    DISC_INTERFACE_CONST uint32_t features;
    DISC_INTERFACE_CONST FN_MEDIUM_STARTUP startup;
    DISC_INTERFACE_CONST FN_MEDIUM_ISINSERTED isInserted;
    DISC_INTERFACE_CONST FN_MEDIUM_READSECTORS readSectors;
    DISC_INTERFACE_CONST FN_MEDIUM_WRITESECTORS writeSectors;
    DISC_INTERFACE_CONST FN_MEDIUM_ERASESECTORS eraseSectors;
    DISC_INTERFACE_CONST FN_MEDIUM_FLUSH flush;
    DISC_INTERFACE_CONST FN_MEDIUM_SHUTDOWN shutdown;
    DISC_INTERFACE_CONST sec_t numberOfSectors;
    DISC_INTERFACE_CONST uint32_t sectorsPerBlock;
    DISC_INTERFACE_CONST uint32_t bytesPerSector;
};
typedef struct DISC_INTERFACE_STRUCT DISC_INTERFACE;
```

In libogc:

```c
struct DISC_INTERFACE_STRUCT {
    unsigned long ioType;
    unsigned long features;
    FN_MEDIUM_STARTUP startup;
    FN_MEDIUM_ISINSERTED isInserted;
    FN_MEDIUM_READSECTORS readSectors;
    FN_MEDIUM_WRITESECTORS writeSectors;
    FN_MEDIUM_CLEARSTATUS clearStatus;
    FN_MEDIUM_SHUTDOWN shutdown;
};
typedef struct DISC_INTERFACE_STRUCT DISC_INTERFACE;
```

## Types

### sec_t

**Changed from libogc**

```c
typedef uint64_t sec_t;
```

In libogc:

```c
typedef uint32_t sec_t;
```

### FN_MEDIUM_STARTUP

**Changed from libogc**

```c
typedef bool(* FN_MEDIUM_STARTUP) (DISC_INTERFACE *disc);
```

In libogc:

```c
typedef bool(* FN_MEDIUM_STARTUP) (void);
```

### FN_MEDIUM_ISINSERTED

**Changed from libogc**

```c
typedef bool(* FN_MEDIUM_ISINSERTED) (DISC_INTERFACE *disc);
```

In libogc:

```c
typedef bool(* FN_MEDIUM_ISINSERTED) (void);
```

### FN_MEDIUM_READSECTORS

**Changed from libogc**

```c
typedef bool(* FN_MEDIUM_READSECTORS) (DISC_INTERFACE *disc, sec_t sector, sec_t numSectors, void *buffer);
```

In libogc:

```c
typedef bool(* FN_MEDIUM_READSECTORS) (sec_t sector, sec_t numSectors, void *buffer);
```

### FN_MEDIUM_WRITESECTORS

**Changed from libogc**

```c
typedef bool(* FN_MEDIUM_WRITESECTORS) (DISC_INTERFACE *disc, sec_t sector, sec_t numSectors, const void *buffer);
```

In libogc:

```c
typedef bool(* FN_MEDIUM_WRITESECTORS) (sec_t sector, sec_t numSectors, const void *buffer);
```

### FN_MEDIUM_ERASESECTORS

**New in libogc2**

```c
typedef bool(* FN_MEDIUM_ERASESECTORS) (DISC_INTERFACE *disc, sec_t sector, sec_t numSectors);
```

### FN_MEDIUM_FLUSH

**New in libogc2**

```c
typedef bool(* FN_MEDIUM_FLUSH) (DISC_INTERFACE *disc);
```

### FN_MEDIUM_SHUTDOWN

**Changed from libogc**

```c
typedef bool(* FN_MEDIUM_SHUTDOWN) (DISC_INTERFACE *disc);
```

In libogc:

```c
typedef bool(* FN_MEDIUM_SHUTDOWN) (void);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `FEATURE_MEDIUM_CANREAD` | `0x00000001` |  |
| `FEATURE_MEDIUM_CANWRITE` | `0x00000002` |  |
| `FEATURE_MEDIUM_CANERASE` | `0x00000004` | New |
| `FEATURE_MEDIUM_CANFORMAT` | `0x00000008` | New |
| `FEATURE_GAMECUBE_SLOTA` | `0x00000010` |  |
| `FEATURE_GAMECUBE_SLOTB` | `0x00000020` |  |
| `FEATURE_GAMECUBE_PORT2` | `0x00000040` | Was `0x00000080` |
| `FEATURE_GAMECUBE_PORT1` | `0x00000080` | New |
| `FEATURE_GAMECUBE_DVD` | `0x00000100` | Was `0x00000040` |
| `FEATURE_GAMECUBE_HSP` | `0x00000200` | New |
| `FEATURE_WII_SD` | `0x00001000` | Was `0x00000100` |
| `FEATURE_WII_USB` | `0x00002000` | Was `0x00000200` |
| `FEATURE_WII_DVD` | `0x00004000` | Was `0x00000400` |
| `DISC_INTERFACE_CONST` | `const` | New |

## Not in libogc2

These are in libogc's `ogc/disc_io.h`, but not in libogc2.

- `FN_MEDIUM_CLEARSTATUS`
