// The program works the same with both libraries. It checks that what the docs of libogc say is also true for libogc2.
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
