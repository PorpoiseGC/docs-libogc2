// A test program with the examples of docs/controllers.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

int main(void)
{
	int rumble = 0;

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;

		if (PAD_ButtonsDown(0) & PAD_BUTTON_A) {
			rumble = 20;
			PAD_ControlMotor(0, PAD_MOTOR_RUMBLE);
		} else if (rumble > 0 && --rumble == 0) {
			PAD_ControlMotor(0, PAD_MOTOR_STOP);
		}

		printf("\x1b[2;0H  Rumble: %s\x1b[K\n", rumble ? "on" : "off");
	}
	PAD_ControlMotor(0, PAD_MOTOR_STOP);
	return 0;
}
