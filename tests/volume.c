// A volume above the maximum of libogc. Not an example.
#include "screen.h"
#include <asndlib.h>
#include <ogc/libversion.h>
#ifdef _LIBOGC2_REVISION_
#define MAX_SND_VOICES MAX_VOICES
#endif
static s16 wave[4800] ATTRIBUTE_ALIGN(32);
int main(void)
{
	start_screen(); for (int i = 0; i < 4800; i++) wave[i] = (i / 50) % 2 ? 8000 : -8000;
	printf("\n");
	ASND_Init(); ASND_Pause(0); ASND_SetInfiniteVoice(0, VOICE_MONO_16BIT, 48000, 0, wave, sizeof wave, 256, 256);
	printf("  playing\n"); while (1) VIDEO_WaitVSync(); return 0;
}
