# Saving

Keep progress and options on a memory card. The [memory card reference](api/card.md) lists every function.

Most examples are parts of one program, [A counter that saves](sample-counter.md). Copy that program to start your own. [Memory cards](https://gamecube.guide/handbook/hardware/memory-cards/) in the Handbook explains how a card works.

## Name the game

Call `CARD_Init` once, with a game code of four characters and a maker code of two. A program finds only its own files, which have the same codes:

```c
CARD_Init("DEMO", "00");
```

Reference: [`CARD_Init`](api/card.md#card_init)

## Decide what to save

Put everything in one structure. The first 64 bytes are two lines of text, which the console shows in its memory card screen. The icon comes next, and then your own data:

```c
typedef struct {
	char title[32];
	char comment[32];
	u16 icon[32 * 32];
	u32 count;
} Save;
```

If you may change the data later, add a version number. A file cannot grow, so leave some room.

## Open the card

Open the card before each use, and close it after. The player can then change the card in between. `CARD_ProbeEx` returns `CARD_ERROR_BUSY` until the card is ready:

```c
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
```

Reference: [`CARD_ProbeEx`](api/card.md#card_probeex), [`VIDEO_WaitVSync`](api/video.md#video_waitvsync), [`CARD_Mount`](api/card.md#card_mount), [`CARD_Unmount`](api/card.md#card_unmount)

The hardware writes into `work` and `buffer` directly, so both are aligned to 32 bytes:

```c
static u8 work[CARD_WORKAREA] ATTRIBUTE_ALIGN(32);
static Save save;
static u8 *buffer; // the whole file
static u32 size;   // its length in bytes, a multiple of the card's sector size
```

Reference: [`ATTRIBUTE_ALIGN`](api/machine-processor.md#attribute_align)

## Load

```c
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
```

Reference: [`CARD_Open`](api/card.md#card_open), [`CARD_Read`](api/card.md#card_read), [`CARD_Close`](api/card.md#card_close)

`CARD_Read` reads a multiple of 512 bytes. It returns `CARD_ERROR_FATAL_ERROR` for another length.

## Save

Make the file if it is not there, and then write it. `CARD_Write` writes whole sectors only:

```c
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
```

Reference: [`CARD_Open`](api/card.md#card_open), [`CARD_Create`](api/card.md#card_create), [`CARD_Write`](api/card.md#card_write), [`CARD_Close`](api/card.md#card_close)

Show "Do not remove the card" while you save. The program stands still until the card is done. To go on drawing, save in [a thread](threads.md) with a lower priority. Use the card from one thread at a time, because a second call returns `CARD_ERROR_BUSY`.

## Show a title and an icon

After you write the file, say where in it the text and the icon are. `save_file` above calls this function:

```c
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
```

Reference: [`CARD_GetStatus`](api/card.md#card_getstatus), [`CARD_SetStatus`](api/card.md#card_setstatus)

The icon has 32×32 pixels in the format RGB5A3, stored in [tiles](https://gamecube.guide/handbook/hardware/textures/). Set `icon_speed` as above, because an icon with speed 0 does not show. Do not use the macro `CARD_SetIconSpeed`: it calculates the speed from the wrong field.

## When the card is missing or full

Every function returns a number below 0 when it fails. Tell the player what to do:

| Error | Tell the player |
| --- | --- |
| `CARD_ERROR_NOFILE` | Nothing. There is no save yet |
| `CARD_ERROR_NOCARD` | There is no memory card in the slot |
| `CARD_ERROR_WRONGDEVICE` | The slot holds something else, such as an SD card adapter |
| `CARD_ERROR_INSSPACE` | The card is full, and how many blocks the game needs |
| `CARD_ERROR_BROKEN` | The card is damaged. Never format it without asking |

Always let the player go on without saving.

## When the power fails

If the power goes off during `CARD_Write`, the file can be ruined. For a game that people play for hours, [keep two copies](https://gamecube.guide/handbook/hardware/memory-cards/#being-careful-with-saves) and write them in turn.

## Delete a file

Open the card first, as for loading:

```c
result = CARD_Delete(SLOT, FILE_NAME);
```

Reference: [`CARD_Delete`](api/card.md#card_delete)

## List the files on a card

`CARD_FindFirst` and `CARD_FindNext` go through the files. With `true` they find the files of every game. libogc2 has no function for the free space, so subtract the size of each file:

```c
CARD_GetBlockCount(CARD_SLOTA, &blocks);
int free_blocks = blocks - 5; // the card keeps five for itself

result = CARD_FindFirst(CARD_SLOTA, &entry, true);
while (result >= 0) {
	int used = entry.filelen / sector;
	printf("  %.4s  %-32.32s %4d blocks\n", (char *)entry.gamecode, (char *)entry.filename, used);
	free_blocks -= used;
	result = CARD_FindNext(&entry);
}
```

Reference: [`CARD_GetBlockCount`](api/card.md#card_getblockcount), [`CARD_FindFirst`](api/card.md#card_findfirst), [`CARD_FindNext`](api/card.md#card_findnext)

A name of 32 characters has no zero at its end, so print names with `%.32s`. At the end of the list, `CARD_FindNext` returns `CARD_ERROR_NOFILE`.
