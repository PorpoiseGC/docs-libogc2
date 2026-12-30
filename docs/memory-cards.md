# Save on a memory card

Load, save and delete your game's file on a memory card, and list what is on the card. The functions are in [`ogc/card.h`](api/card.md).

Each program on this page is a whole `main.c`. It uses `screen.h` and the Makefile from [Getting started](getting-started.md#build-a-program). [Memory cards](https://gamecube.guide/handbook/hardware/memory-cards/) in the Handbook explains blocks, sectors and what each error means to the player.

## Load, save and delete a file

This program loads a number from the card in Slot A. A adds one and saves, and Y deletes the file:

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

static s32 save_file(void)
{
	card_file file;
	card_stat status;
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

		// Say where in the file the text and the icon are.
		if (result >= 0)
			result = CARD_GetStatus(SLOT, file.filenum, &status);
		if (result >= 0) {
			status.comment_addr = offsetof(Save, title);
			status.icon_addr = offsetof(Save, icon);
			status.icon_fmt = CARD_ICON_RGB;
			status.icon_speed = CARD_SPEED_SLOW;
			status.banner_fmt = CARD_BANNER_NONE;
			result = CARD_SetStatus(SLOT, file.filenum, &status);
		}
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

Change these for your own game:

- **`CARD_Init("DEMO", "00")`:** a game code of four characters and a maker code of two. `CARD_Open` finds only files with the same two codes. The first call counts, and later calls do nothing.
- **`FILE_NAME`:** at most 32 characters.
- **`Save`:** add your data after the icon. If you change its layout later, put a version number in it, so that you can recognize old files.

The rules that the program follows:

- **Try again while `CARD_ProbeEx` returns `CARD_ERROR_BUSY`.** That is normal just after the console starts or a card goes in.
- **Read a multiple of 512 bytes, and write whole sectors.** Another length returns `CARD_ERROR_FATAL_ERROR`. The offset has the same rule.
- **Align the buffer and the work area to 32 bytes.** The hardware reads and writes them directly.
- **Choose the size when you create the file.** A file cannot grow.
- **Unmount after each use,** so that the player can change the card.
- **Set `icon_speed` yourself.** The macro `CARD_SetIconSpeed` calculates it from the wrong field, and an icon with speed 0 does not show.

> [!CAUTION]
> If the power goes off during `CARD_Write`, the file can be ruined. For a game that people play for hours, [keep two copies](https://gamecube.guide/handbook/hardware/memory-cards/#being-careful-with-saves) and write them in turn.

## List the files and the free space

`CARD_FindFirst` and `CARD_FindNext` go through the files. With `true` they show the files of every game, and with `false` only those with your codes:

```c list.c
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
```

- **Print names with `%.32s`.** A name of 32 characters has no zero at the end.
- **`CARD_ERROR_NOFILE` ends the list.** It is also the answer for an empty card.
- **libogc2 has no `CARD_GetFreeBlocks`.** Count the blocks of the files, as above.

## Keep the game running while it saves

`CARD_Write` returns only when the card is done, and a sector takes a noticeable part of a second. Call your save function from [a thread with a lower priority](threads.md#do-slow-work-in-the-background), and the game goes on drawing.

Use the card from one thread at a time. A second call returns `CARD_ERROR_BUSY` while the first one works.
