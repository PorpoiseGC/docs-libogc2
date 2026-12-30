// The program works the same with both libraries. It checks that what the docs of libogc say is also true for libogc2.
#include "screen.h"

int main(void)
{
	start_screen();
	PAD_Init();
	printf("\n\n  Hello, GameCube! Press START to leave.\n");

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;
	}
	return 0;
}
