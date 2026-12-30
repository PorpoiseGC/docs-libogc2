# A counter that saves

A whole program that loads a number from the memory card in Slot A. A adds one and saves, Y deletes the file, and START leaves.

Save it as `main.c`, beside `screen.h` and the Makefile from [Getting started](getting-started.md#build-a-program). [Saving](saving.md) explains each part.

```c save.c
#include "screen.h"
#include <malloc.h>
#include <stddef.h>
#include <string.h>

#define SLOT      CARD_SLOTA
#define FILE_NAME "counter"

// The start of the file. The console's memory card screen shows the two lines of text and the icon.
typedef struct {
	char title[32];
	char comment[32];
	u16 icon[32 * 32];
	u32 count;
} Save;

static u8 work[CARD_WORKAREA] ATTRIBUTE_ALIGN(32);
static Save save;
static u8 *buffer; // the whole file
static u32 size;   // its length in bytes, a multiple of the card's sector size

static s32 mount_card(void)
{
	s32 megabits, sector, result;

	while ((result = CARD_ProbeEx(SLOT, &megabits, &sector)) == CARD_ERROR_BUSY)
		VIDEO_WaitVSync();
	if (result < 0)
		return result;

	size = (sizeof(Save) + sector - 1) / sector * sector;
	buffer = memalign(32, size);
	if (!buffer)
		return CARD_ERROR_FATAL_ERROR;

	result = CARD_Mount(SLOT, work, NULL);
	if (result < 0)
		free(buffer);
	return result;
}

static void unmount_card(void)
{
	CARD_Unmount(SLOT);
	free(buffer);
}

static s32 load_file(void)
{
	card_file file;
	s32 result = mount_card();
	if (result < 0)
		return result;

	result = CARD_Open(SLOT, FILE_NAME, &file);
	if (result >= 0) {
		result = CARD_Read(&file, buffer, size, 0);
		if (result >= 0)
			memcpy(&save, buffer, sizeof(Save));
		CARD_Close(&file);
	}
	unmount_card();
	return result;
}

static s32 describe_file(card_file *file)
{
	card_stat status;
	s32 result = CARD_GetStatus(SLOT, file->filenum, &status);
	if (result < 0)
		return result;

	status.comment_addr = offsetof(Save, title);
	status.icon_addr = offsetof(Save, icon);
	status.icon_fmt = CARD_ICON_RGB;
	status.icon_speed = CARD_SPEED_SLOW;
	status.banner_fmt = CARD_BANNER_NONE;
	return CARD_SetStatus(SLOT, file->filenum, &status);
}

static s32 save_file(void)
{
	card_file file;
	s32 result = mount_card();
	if (result < 0)
		return result;

	memset(buffer, 0, size);
	memcpy(buffer, &save, sizeof(Save));

	result = CARD_Open(SLOT, FILE_NAME, &file);
	if (result == CARD_ERROR_NOFILE)
		result = CARD_Create(SLOT, FILE_NAME, size, &file);
	if (result >= 0) {
		result = CARD_Write(&file, buffer, size, 0);
		if (result >= 0)
			result = describe_file(&file);
		CARD_Close(&file);
	}
	unmount_card();
	return result;
}

static s32 delete_file(void)
{
	s32 result = mount_card();
	if (result < 0)
		return result;
	result = CARD_Delete(SLOT, FILE_NAME);
	unmount_card();
	return result;
}

static const char *explain(s32 result)
{
	switch (result) {
	case CARD_ERROR_READY:       return "Done.";
	case CARD_ERROR_NOFILE:      return "There is no save yet.";
	case CARD_ERROR_NOCARD:      return "There is no memory card in Slot A.";
	case CARD_ERROR_WRONGDEVICE: return "Slot A holds something else.";
	case CARD_ERROR_INSSPACE:    return "The memory card is full.";
	case CARD_ERROR_BROKEN:      return "The memory card is damaged.";
	default:                     return "The memory card does not work.";
	}
}

static void new_save(void)
{
	memset(&save, 0, sizeof(Save));
	strcpy(save.title, "Counter");
	strcpy(save.comment, "How often A was pressed");
	for (int i = 0; i < 32 * 32; i++)
		save.icon[i] = 0x8000 | 12 << 10 | 8 << 5 | 24; // purple, in RGB5A3
}

int main(void)
{
	start_screen();
	PAD_Init();
	CARD_Init("DEMO", "00");

	new_save();
	s32 result = load_file();

	while (SYS_MainLoop()) {
		printf("\x1b[2;0H  Count: %-6u\n  %-40s\n", (unsigned)save.count, explain(result));

		VIDEO_WaitVSync();
		PAD_ScanPads();
		u32 pressed = PAD_ButtonsDown(0);
		if (pressed & PAD_BUTTON_START)
			break;
		if (pressed & PAD_BUTTON_A) {
			save.count++;
			printf("\x1b[3;0H  %-40s\n", "Saving. Do not remove the card.");
			result = save_file();
		}
		if (pressed & PAD_BUTTON_Y) {
			result = delete_file();
			if (result >= 0)
				new_save();
		}
	}
	return 0;
}
```

Reference: [`ATTRIBUTE_ALIGN`](api/machine-processor.md#attribute_align), [`CARD_ProbeEx`](api/card.md#card_probeex), [`VIDEO_WaitVSync`](api/video.md#video_waitvsync), [`CARD_Mount`](api/card.md#card_mount), [`CARD_Unmount`](api/card.md#card_unmount), [`CARD_Open`](api/card.md#card_open), [`CARD_Read`](api/card.md#card_read), [`CARD_Close`](api/card.md#card_close), [`CARD_GetStatus`](api/card.md#card_getstatus), [`CARD_SetStatus`](api/card.md#card_setstatus), [`CARD_Create`](api/card.md#card_create), [`CARD_Write`](api/card.md#card_write), [`CARD_Delete`](api/card.md#card_delete), [`PAD_Init`](api/pad.md#pad_init), [`CARD_Init`](api/card.md#card_init), [`SYS_MainLoop`](api/system.md#sys_mainloop), [`PAD_ScanPads`](api/pad.md#pad_scanpads), [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown)
