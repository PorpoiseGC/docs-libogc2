// What Swiss gives to a program: arguments, a folder, a video mode, and settings in libogc2.
#include "screen.h"
#include <fat.h>
#include <stdlib.h>
#include <sys/param.h>
#include <unistd.h>

int main(int argc, char **argv)
{
	start_screen();
	PAD_Init();

	printf("\n\n  Arguments: %d\n", argc);
	for (int i = 0; i < argc; i++)
		printf("  %s\n", argv[i]);

	char *language = getenv("LANG");
	char *sound = getenv("AUDIO_SOUND_MODE");
	printf("  Language: %s\n", language ? language : "not set");
	printf("  Sound: %s\n", sound ? sound : "not set");

	char folder[MAXPATHLEN];
	if (fatInitDefault() && getcwd(folder, sizeof folder))
		printf("  Folder: %s\n", folder);
	FILE *level = fopen("data/level1.txt", "r");
	printf("  Level: %s\n", level ? "found" : "not found");

	GXRModeObj *mode = VIDEO_GetPreferredMode(NULL);
	bool progressive = (mode->viTVMode & 3) == VI_PROGRESSIVE;
	printf("  Mode: %d%s, component cable: %s\n", mode->xfbHeight, progressive ? "p" : mode->xfbMode == VI_XFBMODE_SF ? "p, low resolution" : "i", VIDEO_HaveComponentCable() ? "yes" : "no");

	while (SYS_MainLoop()) {
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START) break;
		VIDEO_WaitVSync();
	}
	return 0;
}
