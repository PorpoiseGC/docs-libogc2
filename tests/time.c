// A test program with the examples of docs/time.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"
#include <ogc/lwp_watchdog.h>
#include <time.h>
#include <unistd.h>

static void load_level(void) { usleep(250 * 1000); }

int main(void)
{
	start_screen();
	PAD_Init();
	printf("\n\n");

	u64 start = gettime();
	load_level();
	u32 ms = ticks_to_millisecs(gettime() - start);
	printf("  Loading took %u ms\n", (unsigned)ms);

	time_t now = time(NULL);
	struct tm *date = localtime(&now);
	printf("  %d-%02d-%02d %02d:%02d\n", date->tm_year + 1900, date->tm_mon + 1, date->tm_mday, date->tm_hour, date->tm_min);

	u64 next = gettime() + secs_to_ticks(1);
	int seconds = 0;

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;

		if (gettime() >= next) {
			next += secs_to_ticks(1);
			seconds++;
		}
		printf("\x1b[6;0H  %d seconds\x1b[K\n", seconds);
	}
	return 0;
}
