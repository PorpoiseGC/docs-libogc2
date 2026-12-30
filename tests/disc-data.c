// A test program with the examples of docs/discs.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

static u8 sector[2048] ATTRIBUTE_ALIGN(32);

int main(void)
{
	dvdcmdblk command;

	start_screen();
	printf("\n\n");
	DVD_Init();

	if (DVD_Mount() < 0)
		printf("  The drive gives an error\n");
	else if (DVD_ReadAbsPrio(&command, sector, sizeof sector, 0, 2) < 0)
		printf("  The disc cannot be read\n");
	else
		printf("  The game code is %.6s\n", (char *)sector);

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
