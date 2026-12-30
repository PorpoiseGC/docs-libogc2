// A test program with the examples of docs/threads.md.
#include "screen.h"
#include <errno.h>

int main(void)
{
	sem_t jobs;

	start_screen();
	LWP_SemInit(&jobs, 0, 100);
	printf("\n\n  Waiting\n");

	struct timespec limit = { .tv_sec = 1 };
	if (LWP_SemTimedWait(jobs, &limit) == ETIMEDOUT)
		printf("  No job came in a second\n");

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
