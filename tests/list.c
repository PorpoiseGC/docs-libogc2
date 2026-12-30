// A test program with the examples of docs/saving.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

static u8 work[CARD_WORKAREA] ATTRIBUTE_ALIGN(32);

static s32 list_files(void)
{
	s32 megabits, sector, result;
	u16 blocks;
	card_dir entry;

	while ((result = CARD_ProbeEx(CARD_SLOTA, &megabits, &sector)) == CARD_ERROR_BUSY)
		VIDEO_WaitVSync();
	if (result < 0)
		return result;
	if ((result = CARD_Mount(CARD_SLOTA, work, NULL)) < 0)
		return result;

	CARD_GetBlockCount(CARD_SLOTA, &blocks);
	int free_blocks = blocks - 5; // the card keeps five for itself

	result = CARD_FindFirst(CARD_SLOTA, &entry, true);
	while (result >= 0) {
		int used = entry.filelen / sector;
		printf("  %.4s  %-32.32s %4d blocks\n", (char *)entry.gamecode, (char *)entry.filename, used);
		free_blocks -= used;
		result = CARD_FindNext(&entry);
	}
	printf("\n  %d blocks are free\n", free_blocks);

	CARD_Unmount(CARD_SLOTA);
	return result == CARD_ERROR_NOFILE ? CARD_ERROR_READY : result;
}

int main(void)
{
	start_screen();
	PAD_Init();
	CARD_Init("DEMO", "00");

	printf("\n\n");
	s32 result = list_files();
	if (result < 0)
		printf("  The card in Slot A gives error %d\n", (int)result);

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;
	}
	return 0;
}
