<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogcsys.h . Do not edit: change the headers, or written/. -->

# ogcsys.h

`#include <ogcsys.h>`

**Compared with libogc:** 2 new, 2 changed, 1 [no longer there](#not-in-libogc2).

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `TB_BUS_CLOCK` | `162000000u` | Was `PPC_BUS_CLOCK` |
| `TB_CORE_CLOCK` | `486000000u` | Was `PPC_CORE_CLOCK` |
| `TB_TIMER_CLOCK` | `(TB_BUS_CLOCK/4000)` |  |
| `TB_MSPERSEC` | `1000` |  |
| `TB_USPERSEC` | `1000000` |  |
| `TB_NSPERSEC` | `1000000000` |  |
| `TB_NSPERMS` | `1000000` |  |
| `TB_NSPERUS` | `1000` |  |
| `TB_USPERTICK` | `10000` |  |
| `TB_SECSPERMIN` | `60` |  |
| `TB_MINSPERHR` | `60` |  |
| `TB_MONSPERYR` | `12` |  |
| `TB_DAYSPERYR` | `365` |  |
| `TB_HRSPERDAY` | `24` |  |
| `TB_SECSPERHR` | `(TB_SECSPERMIN*TB_MINSPERHR)` | New |
| `TB_SECSPERDAY` | `(TB_SECSPERHR*TB_HRSPERDAY)` |  |
| `TB_SECSPERYR` | `(TB_SECSPERDAY*TB_DAYSPERYR)` | New |

## Not in libogc2

These are in libogc's `ogcsys.h`, but not in libogc2.

- `TB_SECSPERNYR`
