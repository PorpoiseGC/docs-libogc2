// For a real console: reads hello.txt, waits while a person changes the disc, and reads it again. Not an example.
// Dolphin cannot do the second half, so its test stops at the question.
#include "screen.h"
#include <iso9660.h>

static void read_disc(void)
{
	char line[80] = "";

	printf("  Mounting...\n");
	bool mounted = ISO9660_Mount("dvd", &__io_gcdvd);
	FILE *file = mounted ? fopen("dvd:/hello.txt", "rb") : NULL;
	if (file) {
		if (!fgets(line, sizeof line, file))
			line[0] = 0;
		fclose(file);
	}
	printf("  mounted %d, file %d: %s\n", mounted, file != NULL, line);
	if (mounted)
		ISO9660_Unmount("dvd");
}

int main(void)
{
	start_screen();
	PAD_Init();
	DVD_Init();
	printf("\n\n");

	for (int disc = 1; ; disc++) {
		printf("  Disc %d\n", disc);
		read_disc();
		printf("  Change the disc, close the lid, and press A. START leaves.\n");
		for (;;) {
			if (!SYS_MainLoop())
				return 0;
			VIDEO_WaitVSync();
			PAD_ScanPads();
			u32 pressed = PAD_ButtonsDown(0);
			if (pressed & PAD_BUTTON_START)
				return 0;
			if (pressed & PAD_BUTTON_A)
				break;
		}
	}
}
