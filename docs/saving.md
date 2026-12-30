# Saving

What is different from [Saving in libogc](https://gamecube.guide/libogc/saving/): the name of the work area, and how to find the free space.

## Name the work area

The constant has another name:

```diff
-static u8 work[CARD_WORKAREA_SIZE] ATTRIBUTE_ALIGN(32);
+static u8 work[CARD_WORKAREA] ATTRIBUTE_ALIGN(32);
```

The name is the only change that the program [A counter that saves](https://gamecube.guide/libogc/sample-counter/) needs. Both libraries write the same file, so a save made with one works with the other.

## Find the free space

libogc2 has no [`CARD_GetFreeBlocks`](https://gamecube.guide/libogc/api/card/#card_getfreeblocks). Start with the size of the card, and subtract the size of each file:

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

Reference: [`CARD_GetBlockCount`](api/card.md#card_getblockcount), [`CARD_SLOTA`](api/card.md#memory-card-slots), [`CARD_FindFirst`](api/card.md#card_findfirst), [`CARD_FindNext`](api/card.md#card_findnext)

`blocks` is a `u16` here. In libogc, [`CARD_GetBlockCount`](api/card.md#card_getblockcount) fills in a `u32`.
