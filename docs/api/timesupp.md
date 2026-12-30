<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/timesupp.h

`#include <ogc/timesupp.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### gettick

**Changed from libogc**

```c
u32 gettick(void);
```

In libogc:

```c
MK_INLINE u32 gettick(void);
```

### gettime

**Changed from libogc**

```c
u64 gettime(void);
```

In libogc:

```c
MK_INLINE u64 gettime(void);
```

### settime

```c
void settime(u64 time);
```

### __SYS_SetTime

**New in libogc2**

```c
void __SYS_SetTime(s64 time);
```

### __SYS_SetPosixTime

**New in libogc2**

```c
void __SYS_SetPosixTime(s64 time);
```

### __SYS_AdjustPosixTime

**New in libogc2**

```c
void __SYS_AdjustPosixTime(s64 diff);
```

### __SYS_GetPosixTime

**New in libogc2**

```c
s64 __SYS_GetPosixTime(void);
```

### __SYS_GetSystemTime

**New in libogc2**

```c
s64 __SYS_GetSystemTime(void);
```

### SYS_GetSystemTime

**New in libogc2**

```c
s64 SYS_GetSystemTime(void);
```

### diff_sec

**Changed from libogc**

```c
u32 diff_sec(u64 start, u64 end);
```

In libogc:

```c
MK_INLINE u32 diff_sec(u64 start, u64 end);
```

### diff_msec

**Changed from libogc**

```c
u32 diff_msec(u64 start, u64 end);
```

In libogc:

```c
MK_INLINE u32 diff_msec(u64 start, u64 end);
```

### diff_usec

**Changed from libogc**

```c
u32 diff_usec(u64 start, u64 end);
```

In libogc:

```c
MK_INLINE u32 diff_usec(u64 start, u64 end);
```

### diff_nsec

**Changed from libogc**

```c
u32 diff_nsec(u64 start, u64 end);
```

In libogc:

```c
MK_INLINE u32 diff_nsec(u64 start, u64 end);
```

### udelay

**Changed from libogc**

```c
void udelay(u32 usec);
```

In libogc:

```c
MK_INLINE void udelay(unsigned us);
```

## Macros

### ticks_to_cycles

```c
#define ticks_to_cycles(ticks)
```

### ticks_to_secs

```c
#define ticks_to_secs(ticks)
```

### ticks_to_millisecs

```c
#define ticks_to_millisecs(ticks)
```

### ticks_to_microsecs

```c
#define ticks_to_microsecs(ticks)
```

### ticks_to_nanosecs

```c
#define ticks_to_nanosecs(ticks)
```

### tick_microsecs

```c
#define tick_microsecs(ticks)
```

### tick_nanosecs

```c
#define tick_nanosecs(ticks)
```

### secs_to_ticks

```c
#define secs_to_ticks(sec)
```

### millisecs_to_ticks

```c
#define millisecs_to_ticks(msec)
```

### microsecs_to_ticks

```c
#define microsecs_to_ticks(usec)
```

### nanosecs_to_ticks

```c
#define nanosecs_to_ticks(nsec)
```

### diff_ticks

```c
#define diff_ticks(tick0, tick1)
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `DIFF_SEC_1970_2000` | `946684800u` | New |
