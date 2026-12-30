// A test program with the examples of docs/controllers.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

int main(void)
{
	int score[PAD_CHANMAX] = { 0 };

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;

		for (int port = 0; port < PAD_CHANMAX; port++) {
			if (PAD_ButtonsDown(port) & PAD_BUTTON_A)
				score[port]++;
		}

		printf("\x1b[2;0H  Scores: %d %d %d %d\x1b[K\n", score[0], score[1], score[2], score[3]);
	}
	return 0;
}
