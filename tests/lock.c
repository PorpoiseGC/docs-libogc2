// A test program with the examples of docs/threads.md. tools/test_samples.py checks that each example there is in a program like this one.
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
