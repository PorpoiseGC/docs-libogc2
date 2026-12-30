// A test program with the examples of docs/main-loop.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"
#include <stdlib.h>

static int updates;
static void update(void) { updates++; }
static void draw(void) { printf("\x1b[5;0H  Updates: %d\n", updates); }

int main(void)
{
	start_screen();
	PAD_Init();

	GXRModeObj *mode = VIDEO_GetPreferredMode(NULL);
	int frames_per_second = mode->viTVMode >> 2 == VI_PAL ? 50 : 60;
	printf("\n\n  %d frames in a second\n", frames_per_second);

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;

		update();
		draw();
	}
	exit(0);
}
