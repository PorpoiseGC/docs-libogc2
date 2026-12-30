// A test program with the examples of docs/controllers.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

#define DEAD_ZONE 15

static int without_drift(int value)
{
	return value > -DEAD_ZONE && value < DEAD_ZONE ? 0 : value;
}

int main(void)
{
	int coins = 0, x = 0, y = 0;
	bool shield = false;

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;

		if (PAD_ButtonsDown(0) & PAD_BUTTON_A)
			coins++;
		shield = PAD_ButtonsHeld(0) & PAD_BUTTON_B;

		x += without_drift(PAD_StickX(0)) / 16;
		y -= without_drift(PAD_StickY(0)) / 16;

		int speed = PAD_TriggerR(0) / 32;
		if (PAD_ButtonsDown(0) & PAD_TRIGGER_R)
			printf("\x1b[9;0H  The right trigger is all the way in\n");

		printf("\x1b[2;0H  Coins: %d\x1b[K\n  Shield: %s\x1b[K\n  Position: %d, %d\x1b[K\n  Speed: %d\x1b[K\n", coins, shield ? "on" : "off", x, y, speed);
	}
	return 0;
}
