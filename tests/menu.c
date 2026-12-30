// A test program with the examples of docs/controllers.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

#define UP   (PAD_BUTTON_UP | PADEX_STICK_UP)
#define DOWN (PAD_BUTTON_DOWN | PADEX_STICK_DOWN)

int main(void)
{
	const char *items[] = { "New game", "Continue", "Options" };
	int row = 0;

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();

		u32 pressed = PAD_ButtonsDown(0);
		if ((pressed & UP) && row > 0)
			row--;
		if ((pressed & DOWN) && row < 2)
			row++;
		if (pressed & PAD_BUTTON_START)
			break;

		printf("\x1b[2;0H");
		for (int i = 0; i < 3; i++)
			printf("  %c %s\n", i == row ? '>' : ' ', items[i]);
	}
	return 0;
}
