// The examples of libogc's docs/sound.md: they must work with libogc2 too. Not an example here.
#include "screen.h"
#include <asndlib.h>
#include <math.h>
#include <string.h>

#define RATE 48000

static s16 tone[RATE / 2] ATTRIBUTE_ALIGN(32); // half a second
static s16 blocks[2][4096] ATTRIBUTE_ALIGN(32);
static int now;

static void play(void *samples, int bytes, int left, int right)
{
	s32 voice = ASND_GetFirstUnusedVoice();
	if (voice >= 0)
		ASND_SetVoice(voice, VOICE_MONO_16BIT, RATE, 0, samples, bytes, left, right, NULL);
}

static void fill(s16 *block) { memcpy(block, tone, sizeof blocks[0]); }

static void next_block(s32 voice)
{
	if (ASND_AddVoice(voice, blocks[now], sizeof blocks[now]) == SND_OK)
		now ^= 1;
}

int main(void)
{
	start_screen();
	PAD_Init();
	printf("\n\n  A: beep   B: hum   X: stop the hum\n");

	ASND_Init();
	ASND_Pause(0);

	for (int i = 0; i < RATE / 2; i++)
		tone[i] = 8000 * sinf(2 * M_PI * 440 * i / RATE);

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		u32 pressed = PAD_ButtonsDown(0);
		if (pressed & PAD_BUTTON_START)
			break;
		if (pressed & PAD_BUTTON_A)
			play(tone, sizeof tone, MID_VOLUME, MID_VOLUME);
		if (pressed & PAD_BUTTON_B) {
			fill(blocks[0]);
			fill(blocks[1]);
			ASND_SetVoice(0, VOICE_MONO_16BIT, RATE, 0, blocks[0], sizeof blocks[0], MID_VOLUME, MID_VOLUME, next_block);
			now = 1;
		}
		if (pressed & PAD_BUTTON_X)
			ASND_StopVoice(0);
	}
	ASND_End();
	return 0;
}
