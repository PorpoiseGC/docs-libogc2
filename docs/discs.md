# Discs

What is different from [Discs in libogc](https://gamecube.guide/libogc/discs/): files need less code, the function that reads has another name, and there are many more functions for the drive.

## Read files

You do not need the functions `disc_is_in` and `read_sectors` from libogc's page. The drive works as it is:

```c
if (!ISO9660_Mount("dvd", &__io_gcdvd))
	printf("  The disc has no files that we can read\n");
else
	printf("  The disc is called %s\n", ISO9660_GetVolumeLabel("dvd"));
```

Reference: [`ISO9660_Mount`](api/iso9660.md#iso9660_mount), [`__io_gcdvd`](https://gamecube.guide/libogc/api/dvd/), [`ISO9660_GetVolumeLabel`](api/iso9660.md#iso9660_getvolumelabel)

## Read raw data

The function has another name:

```diff
-	else if (DVD_ReadPrio(&command, sector, sizeof sector, 0, 2) < 0)
+	else if (DVD_ReadAbsPrio(&command, sector, sizeof sector, 0, 2) < 0)
```

The arguments are the same. [`DVD_ReadAbs`](api/dvd.md#dvd_readabs) leaves out the priority.

## More functions

| To do this | Use |
| --- | --- |
| Play music straight from the disc | [`DVD_PrepareStreamAbs`](api/dvd.md#dvd_preparestreamabs) and [`DVD_CancelStream`](api/dvd.md#dvd_cancelstream) |
| Stop the motor | [`DVD_StopMotor`](api/dvd.md#dvd_stopmotor) |
| Cancel a read | [`DVD_CancelAsync`](api/dvd.md#dvd_cancelasync) |
| Go on after an error | [`DVD_Resume`](api/dvd.md#dvd_resume) |
| Read and write the SD card in a GC Loader | `fatInitDefault`, as in [Files on an SD card](files.md), or [`DVD_GcodeRead`](api/dvd.md#dvd_gcoderead) and [`DVD_GcodeWrite`](api/dvd.md#dvd_gcodewrite) for single sectors |
