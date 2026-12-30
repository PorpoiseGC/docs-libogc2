// A test program with the examples of docs/discs.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"
#include <iso9660.h>

int main(void)
{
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

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
