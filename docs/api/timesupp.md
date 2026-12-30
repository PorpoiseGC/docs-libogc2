<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/timesupp.h . Do not edit: change the headers, or written/. -->

# ogc/timesupp.h

`#include <ogc/timesupp.h>`

**Compared with libogc:** this header is not in libogc.

## Functions

### gettick

```c
u32 gettick(void);
```

### gettime

```c
u64 gettime(void);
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

```c
u32 diff_sec(u64 start, u64 end);
```

### diff_msec

```c
u32 diff_msec(u64 start, u64 end);
```

### diff_usec

```c
u32 diff_usec(u64 start, u64 end);
```

### diff_nsec

```c
u32 diff_nsec(u64 start, u64 end);
```

### udelay

**Changed from libogc**

```c
void udelay(u32 usec);
```

In libogc:

```c
void udelay(unsigned us);
```

## Macros

### ticks_to_cycles

```c
#define ticks_to_cycles(ticks) (((u64)(ticks)*(u64)((TB_CORE_CLOCK*2)/(TB_TIMER_CLOCK*1000)))/2)
```

### ticks_to_secs

```c
#define ticks_to_secs(ticks) ((u64)(ticks)/(u64)(TB_TIMER_CLOCK*1000))
```

### ticks_to_millisecs

```c
#define ticks_to_millisecs(ticks) ((u64)(ticks)/(u64)(TB_TIMER_CLOCK))
```

### ticks_to_microsecs

```c
#define ticks_to_microsecs(ticks) (((u64)(ticks)*8)/(u64)(TB_TIMER_CLOCK/125))
```

### ticks_to_nanosecs

```c
#define ticks_to_nanosecs(ticks) (((u64)(ticks)*8000)/(u64)(TB_TIMER_CLOCK/125))
```

### tick_microsecs

```c
#define tick_microsecs(ticks) ((((u64)(ticks)%(TB_TIMER_CLOCK*1000))*8)/(TB_TIMER_CLOCK/125))
```

### tick_nanosecs

```c
#define tick_nanosecs(ticks) ((((u64)(ticks)%(TB_TIMER_CLOCK*1000))*8000)/(TB_TIMER_CLOCK/125))
```

### secs_to_ticks

```c
#define secs_to_ticks(sec) ((u64)(sec)*(TB_TIMER_CLOCK*1000))
```

### millisecs_to_ticks

```c
#define millisecs_to_ticks(msec) ((u64)(msec)*(TB_TIMER_CLOCK))
```

### microsecs_to_ticks

```c
#define microsecs_to_ticks(usec) (((u64)(usec)*(TB_TIMER_CLOCK/125))/8)
```

### nanosecs_to_ticks

```c
#define nanosecs_to_ticks(nsec) (((u64)(nsec)*(TB_TIMER_CLOCK/125))/8000)
```

### diff_ticks

```c
#define diff_ticks(tick0, tick1) (((u64)(tick1)<(u64)(tick0))?((u64)-1-(u64)(tick0)+(u64)(tick1)):((u64)(tick1)-(u64)(tick0)))
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `DIFF_SEC_1970_2000` | `946684800u` | New |
