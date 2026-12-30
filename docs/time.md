# Time

Measure how long something takes, do something every second, and read the date. The [time reference](api/timesupp.md) lists every function.

`gccore.h` leaves these functions out, so add this line:

```c
#include <ogc/lwp_watchdog.h>
```

## Measure how long something takes

`gettime` returns a number that grows by 40.5 million in each second. Subtract two of them, and convert the result:

```c
u64 start = gettime();
load_level();
u32 ms = ticks_to_millisecs(gettime() - start);
```

Reference: [`gettime`](api/timesupp.md#gettime), [`ticks_to_millisecs`](api/timesupp.md#ticks_to_millisecs)

`ticks_to_microsecs` and `ticks_to_secs` do the same for other units.

## Do something every second

Remember when the next time is:

```c
u64 next = gettime() + secs_to_ticks(1);
```

Reference: [`gettime`](api/timesupp.md#gettime), [`secs_to_ticks`](api/timesupp.md#secs_to_ticks)

Compare in each frame:

```c
if (gettime() >= next) {
	next += secs_to_ticks(1);
	seconds++;
}
```

Reference: [`gettime`](api/timesupp.md#gettime), [`secs_to_ticks`](api/timesupp.md#secs_to_ticks)

This stays right on a TV with 50 frames in a second, and when a frame takes too long.

## Wait

`usleep` waits for a number of microseconds, and lets other [threads](threads.md) run. Do not use it in the main loop, because the game stands still. Use it in a thread.

## Read the date

`time` and `localtime` are the ones from standard C, in `time.h`:

```c
time_t now = time(NULL);
struct tm *date = localtime(&now);
```

The year counts from 1900 and the month from 0, so add 1900 to `date->tm_year` and 1 to `date->tm_mon`.

The player sets this clock in the console's menu, and a battery keeps it running. The battery may be empty, so do not make the game depend on the date.
