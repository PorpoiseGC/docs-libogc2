// A test program with the examples of docs/controllers.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

int main(void)
{
	int missing = 0; // frames

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();

		u32 connected = PAD_ScanPads();
		missing = connected & 1 ? 0 : missing + 1;
		if (missing > 30)
			printf("\x1b[2;0H  Plug a controller into port 1\x1b[K\n");
		else
			printf("\x1b[2;0H\x1b[K");

		printf("\x1b[4;0H  Connected: %d %d %d %d\n", !!(connected & 1), !!(connected & 2), !!(connected & 4), !!(connected & 8));
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;
	}
	return 0;
}
