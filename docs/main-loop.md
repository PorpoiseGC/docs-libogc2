# The main loop

Do the work of each frame at the right time, keep the same speed on every TV, and leave the program.

## Write the loop

A program starts the video and the controllers once, and then repeats the same steps for each frame:

```c
while (SYS_MainLoop()) {
	VIDEO_WaitVSync();
	PAD_ScanPads();
	if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
		break;

	update();
	draw();
}
```

Reference: [`SYS_MainLoop`](api/system.md#sys_mainloop), [`VIDEO_WaitVSync`](api/video.md#video_waitvsync), [`PAD_ScanPads`](api/pad.md#pad_scanpads), [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown)

- `SYS_MainLoop` returns `false` after the player presses Reset. The loop then ends.
- `VIDEO_WaitVSync` waits until the TV starts the next frame. Other [threads](threads.md) run in that time.
- `update` and `draw` are functions of your own. Move things in one, and show them in the other.

[Getting started](getting-started.md#build-a-program) has a whole program around this loop.

## Keep the same speed on every TV

Most TVs show 60 frames in a second. A European console can use a video mode with 50, and a game that counts frames is then slower. Ask which one it is:

```c
GXRModeObj *mode = VIDEO_GetPreferredMode(NULL);
int frames_per_second = mode->viTVMode >> 2 == VI_PAL ? 50 : 60;
```

Reference: [`VIDEO_GetPreferredMode`](api/video.md#video_getpreferredmode)

Use the number for speeds and waiting times. To measure real time, see [Time](time.md).

## If the game is too slow

When the work of a frame takes longer than one frame, `VIDEO_WaitVSync` waits for the frame after that. A game of 60 frames in a second then drops to 30 at once. [Performance](https://gamecube.guide/handbook/making/performance/) in the Handbook shows how to find what is slow.

## Leave the program

Return from `main`, or call `exit(0)` from any function. The console goes back to the program that started yours, such as Swiss. If there is none, the console restarts.

Before you leave, [save](saving.md) what the player did, stop the [rumble](controllers.md#make-a-controller-rumble) and end your [threads](threads.md).
