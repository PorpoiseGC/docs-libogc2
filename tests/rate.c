// A test program with the examples of docs/drawing.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

int main(void)
{
	start_screen();
	printf("\n\n");
	printf("  %d frames in a second\n", (int)(VIDEO_GetRetraceRate() + 0.5f));

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
