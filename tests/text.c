// A test program with the examples of docs/text.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

int main(void)
{
	int score = 0, lives = 3, columns, rows;

	start_screen();
	PAD_Init();

	printf("  Lives: %d\n", lives);
	printf("  \x1b[31;1mGame over\x1b[39m\n");

	CON_GetMetrics(&columns, &rows);
	printf("\x1b[8;0H  %d columns, %d rows\n", columns, rows);

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;

		if (PAD_ButtonsDown(0) & PAD_BUTTON_A)
			score += 5;

		printf("\x1b[4;10HScore: %d\x1b[K", score);

		if (PAD_ButtonsDown(0) & PAD_BUTTON_B)
			printf("\x1b[2J");
	}
	return 0;
}
