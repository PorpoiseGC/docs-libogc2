# Drawing

What is different from [Drawing](https://gamecube.guide/libogc/drawing/) and [3D](https://gamecube.guide/libogc/3d/) in libogc: more video modes, and a few more questions that you can ask. The programs there also work here without a change.

## Ask about the video mode

libogc2 can tell you how many frames the TV shows in a second, so you do not have to work it out from the mode:

```c
printf("  %d frames in a second\n", (int)(VIDEO_GetRetraceRate() + 0.5f));
```

Reference: [`VIDEO_GetRetraceRate`](api/video.md#video_getretracerate)

[`VIDEO_GetAspectRatio`](api/video.md#video_getaspectratio) returns the width of the image divided by its height, for [`guPerspective`](api/gu.md#guperspective).

## Use a low resolution

libogc2 has more modes with half the lines, for games with large pixels, such as `TVNtsc240DsVf` and `TVPal288DsScale`. The [reference](api/video_types.md) lists them all. The player can also [choose one in Swiss](swiss.md#use-the-video-mode-that-the-player-chose).

Names that end in `DsVf` draw 480 lines and combine every two into one, which gives softer edges.

Dolphin does not combine the lines. A GX program in a `DsVf` mode then writes past the end of the framebuffer, so try it on a console. [`TVNtsc240Ds`](https://gamecube.guide/libogc/api/video_types/) works in Dolphin.

## Wait for a new mode

After [`VIDEO_Configure`](api/video.md#video_configure) and [`VIDEO_Flush`](api/video.md#video_flush), call [`VIDEO_WaitForFlush`](api/video.md#video_waitforflush). It returns when the TV has the new settings.

## Other differences

| What | libogc | libogc2 |
| --- | --- | --- |
| [`guVecNormalize`](api/gu.md#other-constants) | Changes the vector you give it | Takes a source and a result |
| Progressive RGB modes | [`TVRgb480Prog`](https://gamecube.guide/libogc/api/video_types/) and two more | Not there |
| Matrices with 4 rows, for projections | Only [`guMtx44Concat`](api/gu.md#gumtx44concat) | Also move, scale and turn, such as [`guMtx44Trans`](api/gu.md#gumtx44trans) |
