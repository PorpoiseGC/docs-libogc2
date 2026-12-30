# Run threads

Do slow work in the background while the game goes on drawing, and share data safely. The functions are in [`ogc/lwp.h`](api/lwp.md), [`ogc/mutex.h`](api/mutex.md) and [`ogc/semaphore.h`](api/semaphore.md).

Each program on this page is a whole `main.c`. It uses `screen.h` and the Makefile from [Getting started](getting-started.md#build-a-program).

The GameCube has one processor core, so only one thread runs at a time. A thread helps when the game would otherwise stand still, such as while it loads a file. It does not make a calculation faster.

## Do slow work in the background

This program counts prime numbers in a thread. The main thread goes on drawing, and shows how many frames passed:

```c worker.c
#include "screen.h"

#define STACK_SIZE (32 * 1024)
#define PRIORITY   50 // below the main thread, which has 64

static volatile bool stop, finished;
static int primes;

static void *count_primes(void *limit)
{
	for (int n = 2; n < (int)limit && !stop; n++) {
		bool prime = true;
		for (int i = 2; i * i <= n && prime; i++)
			prime = n % i != 0;
		primes += prime;
	}
	finished = true;
	return NULL;
}

int main(void)
{
	lwp_t thread;
	int frames = 0;

	start_screen();
	PAD_Init();

	if (LWP_CreateThread(&thread, count_primes, (void *)500000, NULL, STACK_SIZE, PRIORITY) != 0) {
		printf("\n\n  The thread did not start\n");
		return 1;
	}

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;

		if (!finished)
			printf("\x1b[2;0H  Working. %d frames so far\n", ++frames);
		else
			printf("\x1b[3;0H  There are %d primes below 500000\n", primes);
	}

	stop = true;
	LWP_JoinThread(thread, NULL);
	return 0;
}
```

- **Give the worker a lower priority than the main thread.** The worker then runs only while the main thread waits, for example in `VIDEO_WaitVSync`. A busy thread with a higher priority stops everything below it.
- **End each thread with `LWP_JoinThread`.** It waits until the thread function returns, and then frees the thread and its stack. A thread cannot be stopped from outside, so give it a flag such as `stop`.
- **Mark a flag that another thread changes as `volatile`.** Without it, the compiler may read the flag only once.
- **Check for an error with `!= 0`.** libogc2 returns positive error numbers, so `< 0` misses them.

### Choose a priority

| Priority | Use |
| --- | --- |
| 1 to 63 | Work that can wait: loading, saving, calculating |
| 64, `LWP_PRIO_NORMAL` | The main thread |
| 65 to 127 | Short work that cannot wait, such as filling a sound buffer |

Threads with the same priority take turns.

### Choose a stack size

A size of 0 gives 8 KB. Use 32 KB for a thread that calls `printf` or reads files, and more for large local arrays. Nothing warns you when a stack is too small: the thread writes over other memory, and the program crashes later in another place.

A program can have 15 threads at a time with libogc2, and the main thread is one of them. `LWP_CreateThread` returns an error for more.

## Share data between threads

A thread can lose its turn in the middle of `total++`, and the other thread then works with the old number. A mutex lets only one thread at a time past `LWP_MutexLock`. In this program two threads count together, and the total is always 200000:

```c lock.c
#include "screen.h"

static mutex_t lock;
static int total;

static void *add(void *times)
{
	for (int i = 0; i < (int)times; i++) {
		LWP_MutexLock(lock);
		total++;
		LWP_MutexUnlock(lock);
	}
	return NULL;
}

int main(void)
{
	lwp_t threads[2];
	int started = 0;

	start_screen();
	PAD_Init();
	LWP_MutexInit(&lock, false);

	while (started < 2 && LWP_CreateThread(&threads[started], add, (void *)100000, NULL, 0, 50) == 0)
		started++;
	for (int i = 0; i < started; i++)
		LWP_JoinThread(threads[i], NULL);
	LWP_MutexDestroy(lock);

	printf("\n\n  %d threads counted to %d\n", started, total);

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;
	}
	return 0;
}
```

- **Lock for a short time.** Copy the data, unlock, and then do the slow work.
- **Unlock in the thread that locked.**
- **Pass `true` to `LWP_MutexInit`** if a function that holds the mutex calls another one that locks it again.
- **With two mutexes, lock them in the same order everywhere.** Otherwise two threads can wait for each other for ever.

## Give a thread jobs to do

A semaphore counts the jobs that wait. `LWP_SemWait` sleeps until there is one, and `LWP_SemPost` adds one. The thread uses no processor time while it sleeps. In this program each press of A is a job that takes half a second:

```c jobs.c
#include "screen.h"
#include <unistd.h>

static sem_t jobs;
static volatile bool stop;
static volatile int done;

static void *worker(void *unused)
{
	while (true) {
		LWP_SemWait(jobs);
		if (stop)
			return NULL;
		usleep(500 * 1000); // the slow work goes here
		done++;
	}
}

int main(void)
{
	lwp_t thread;
	int asked = 0;

	start_screen();
	PAD_Init();
	LWP_SemInit(&jobs, 0, 100);
	if (LWP_CreateThread(&thread, worker, NULL, NULL, 32 * 1024, 50) != 0)
		return 1;

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		u32 pressed = PAD_ButtonsDown(0);
		if (pressed & PAD_BUTTON_START)
			break;
		if ((pressed & PAD_BUTTON_A) && LWP_SemPost(jobs) == 0)
			asked++;

		printf("\x1b[2;0H  Jobs asked for: %d\n  Jobs done: %d\n", asked, done);
	}

	stop = true;
	LWP_SemPost(jobs); // wake the thread, so that it sees `stop`
	LWP_JoinThread(thread, NULL);
	LWP_SemDestroy(jobs);
	return 0;
}
```

The last number in `LWP_SemInit` is the most jobs that can wait. `LWP_SemPost` returns an error when there are more.

To send data with each job, use a message queue: `MQ_Send` and `MQ_Receive` in [`ogc/message.h`](api/message.md).

## Wait with a time limit

`LWP_MutexTimedLock`, `LWP_SemTimedWait`, `LWP_CondTimedWait` and `LWP_TimedJoinThread` give up after a time. The time is how long to wait, not a time of day. They return `ETIMEDOUT` when it runs out. For `LWP_CondTimedWait`, add `#include <ogc/cond.h>`, because `gccore.h` leaves it out.

## What an interrupt callback may do

A callback such as the one of `VIDEO_SetPostRetraceCallback` interrupts whichever thread is running. Do not wait, lock a mutex, call `printf` or use files there. Call `LWP_SemPost`, and let a thread do the work.
