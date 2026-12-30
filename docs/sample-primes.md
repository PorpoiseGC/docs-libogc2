# Count in the background

A whole program that counts prime numbers in a thread. The main thread goes on drawing, and shows how many frames have passed. START leaves, also while the thread still works.

Save it as `main.c`, beside `screen.h` and the Makefile from [Getting started](getting-started.md#build-a-program). [Threads](threads.md) explains each part.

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

	if (LWP_CreateThread(&thread, count_primes, (void *)500000, NULL, STACK_SIZE, PRIORITY) != 0)
		return 1;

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

Reference: [`PAD_Init`](api/pad.md#pad_init), [`LWP_CreateThread`](api/lwp.md#lwp_createthread), [`SYS_MainLoop`](api/system.md#sys_mainloop), [`VIDEO_WaitVSync`](api/video.md#video_waitvsync), [`PAD_ScanPads`](api/pad.md#pad_scanpads), [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown), [`LWP_JoinThread`](api/lwp.md#lwp_jointhread)
