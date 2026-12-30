// A test program with the examples of docs/discs.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"
#include <iso9660.h>

static u8 sector[2048] ATTRIBUTE_ALIGN(32);

int main(void)
{
	dvdcmdblk command;

	start_screen();
	printf("\n\n");
	DVD_Init();

	if (!ISO9660_Mount("dvd", &__io_gcdvd))
		printf("  The disc has no files that we can read\n");
	else
		printf("  The disc is called %s\n", ISO9660_GetVolumeLabel("dvd"));

	FILE *file = fopen("dvd:/hello.txt", "rb");
	if (file) {
		char line[80];
		if (fgets(line, sizeof line, file))
			printf("  %s\n", line);
		fclose(file);
	}
	ISO9660_Unmount("dvd");

	if (DVD_Mount() < 0)
		printf("  There is no disc\n");
	else if (DVD_ReadAbsPrio(&command, sector, sizeof sector, 0, 2) < 0)
		printf("  The disc cannot be read\n");
	else
		printf("  The game code is %.6s\n", (char *)sector);

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
