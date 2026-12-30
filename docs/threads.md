# Threads

What is different from [Threads in libogc](https://gamecube.guide/libogc/threads/): error numbers, the number of threads, and more ways to wait with a time limit.

## Check for errors

The `LWP_` functions return positive error numbers. In libogc they are negative, so a check with `< 0` compiles and misses every error. `!= 0` works with both:

```c
if (LWP_CreateThread(&thread, count_primes, (void *)500000, NULL, STACK_SIZE, PRIORITY) != 0)
	return 1;
```

Reference: [`LWP_CreateThread`](api/lwp.md#lwp_createthread)

## Wait with a time limit

libogc has only [`LWP_CondTimedWait`](api/cond.md#lwp_condtimedwait). Here a mutex, a semaphore, a message queue and the end of a thread also have a function that gives up:

```c
struct timespec limit = { .tv_sec = 1 };
if (LWP_SemTimedWait(jobs, &limit) == ETIMEDOUT)
	printf("  No job came in a second\n");
```

Reference: [`LWP_SemTimedWait`](api/semaphore.md#lwp_semtimedwait)

The others are [`LWP_MutexTimedLock`](api/mutex.md#lwp_mutextimedlock), [`LWP_TimedJoinThread`](api/lwp.md#lwp_timedjointhread), [`MQ_TimedSend`](api/message.md#mq_timedsend) and [`MQ_TimedReceive`](api/message.md#mq_timedreceive). The time is how long to wait, not a time of day. `ETIMEDOUT` is in `errno.h`.

## Other differences

| What | libogc | libogc2 |
| --- | --- | --- |
| Threads at a time | No fixed number | 15, and the main thread is one of them |
| The most jobs in [`LWP_SemInit`](api/semaphore.md#lwp_seminit) | Ignored | [`LWP_SemPost`](api/semaphore.md#lwp_sempost) returns an error above it |
| [`MQ_Send`](api/message.md#mq_send) to a full queue | Returns [`FALSE`](api/modplay-defines.md#other-constants) at once | Waits for room with [`MQ_MSG_BLOCK`](api/message.md#other-constants) |
| The main thread's priority | 64 | 64, with the name [`LWP_PRIO_NORMAL`](api/lwp.md#other-constants) |
