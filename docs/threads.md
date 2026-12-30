# Threads

Do slow work in the background while the game goes on drawing. The functions are in the references for [threads](api/lwp.md), [mutexes](api/mutex.md) and [semaphores](api/semaphore.md).

The GameCube has one processor core, so only one thread runs at a time. A thread helps when the game would otherwise stand still, such as while it saves. It does not make a calculation faster.

## Start a thread

Write a function that takes and returns a `void *`. Give its thread a lower priority than the main thread, so that it runs only while the main thread waits for the next frame:

```c
#define STACK_SIZE (32 * 1024)
#define PRIORITY   50 // below the main thread, which has 64
```

```c
if (LWP_CreateThread(&thread, count_primes, (void *)500000, NULL, STACK_SIZE, PRIORITY) != 0)
	return 1;
```

Reference: [`LWP_CreateThread`](api/lwp.md#lwp_createthread)

`500000` is the argument that `count_primes` gets. [Count in the background](sample-primes.md) is the whole program.

Check for an error with `!= 0`. libogc2 returns positive error numbers, so `< 0` misses them. A program can have 15 threads at a time, and the main thread is one of them.

## End a thread

A thread ends when its function returns. A thread cannot be stopped from outside, so give it a flag, and check the flag often:

```c
static volatile bool stop, finished;
```

```c
stop = true;
LWP_JoinThread(thread, NULL);
```

Reference: [`LWP_JoinThread`](api/lwp.md#lwp_jointhread)

`LWP_JoinThread` waits for the end, and then frees the thread and its stack. Call it for each thread. `volatile` makes the compiler read the flag again each time.

## Choose a priority

| Priority | For |
| --- | --- |
| 1 to 63 | Work that can wait: loading, saving, calculating |
| 64, `LWP_PRIO_NORMAL` | The main thread |
| 65 to 127 | Short work that cannot wait, such as filling a sound buffer |

A busy thread stops every thread with a lower priority. Threads with the same priority take turns.

## Choose a stack size

A size of 0 gives 8 KB. Use 32 KB for a thread that calls `printf` or reads files, and more for large arrays in functions. Nothing warns you when a stack is too small: the thread writes over other memory, and the program crashes later in another place.

## Share data

A thread can lose its turn in the middle of `total++`, and another thread then works with the old number. Lock a mutex around the data that two threads use:

```c
LWP_MutexLock(lock);
total++;
LWP_MutexUnlock(lock);
```

Reference: [`LWP_MutexLock`](api/mutex.md#lwp_mutexlock), [`LWP_MutexUnlock`](api/mutex.md#lwp_mutexunlock)

Make the mutex before you start the threads:

```c
LWP_MutexInit(&lock, false);
```

Reference: [`LWP_MutexInit`](api/mutex.md#lwp_mutexinit)

- **Lock for a short time.** Copy the data, unlock, and then do the slow work.
- **Unlock in the thread that locked.**
- **Pass `true` to `LWP_MutexInit`** if a function that holds the mutex calls another one that locks it again.
- **Lock two mutexes in the same order everywhere.** Otherwise two threads can wait for each other for ever.

## Give a thread jobs

A semaphore counts the jobs that wait. `LWP_SemWait` sleeps until there is one:

```c
while (true) {
	LWP_SemWait(jobs);
	if (stop)
		return NULL;
	usleep(500 * 1000); // the slow work goes here
	done++;
}
```

Reference: [`LWP_SemWait`](api/semaphore.md#lwp_semwait)

Make the semaphore with room for 100 jobs. `LWP_SemPost` adds a job, and returns an error when there is no room:

```c
LWP_SemInit(&jobs, 0, 100);
```

Reference: [`LWP_SemInit`](api/semaphore.md#lwp_seminit)

```c
if ((pressed & PAD_BUTTON_A) && LWP_SemPost(jobs) == 0)
	asked++;
```

Reference: [`LWP_SemPost`](api/semaphore.md#lwp_sempost)

To end this thread, wake it up after you set the flag:

```c
stop = true;
LWP_SemPost(jobs); // wake the thread, so that it sees `stop`
LWP_JoinThread(thread, NULL);
```

Reference: [`LWP_SemPost`](api/semaphore.md#lwp_sempost), [`LWP_JoinThread`](api/lwp.md#lwp_jointhread)

To send data with each job, use a [message queue](api/message.md).

## Wait with a time limit

`LWP_MutexTimedLock`, `LWP_SemTimedWait`, `LWP_CondTimedWait` and `LWP_TimedJoinThread` give up after a time. The time is how long to wait, not a time of day. They return `ETIMEDOUT` when it runs out. For `LWP_CondTimedWait`, add `#include <ogc/cond.h>`, because `gccore.h` leaves it out.

## Work in an interrupt callback

A callback such as the one of `VIDEO_SetPostRetraceCallback` interrupts whichever thread is running. Do not wait, lock a mutex, call `printf` or use files there. Call `LWP_SemPost`, and let a thread do the work.
