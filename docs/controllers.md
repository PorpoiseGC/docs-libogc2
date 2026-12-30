# Read controllers

Read the buttons, sticks and triggers of up to four controllers, and make them rumble. The functions are in [`ogc/pad.h`](api/pad.md).

Each program on this page is a whole `main.c`. It uses `screen.h` and the Makefile from [Getting started](getting-started.md#build-a-program).

## Read the buttons and the sticks

Call `PAD_Init` once. Then call `PAD_ScanPads` once in each frame, before you ask for anything else. This program counts presses of A and shows the main stick:

```c buttons.c
#include "screen.h"

#define DEAD_ZONE 15

// A stick that nobody touches seldom reads exactly 0.
static int without_drift(int value)
{
	return value > -DEAD_ZONE && value < DEAD_ZONE ? 0 : value;
}

int main(void)
{
	int presses = 0;

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();

		u32 pressed = PAD_ButtonsDown(0);
		u32 held = PAD_ButtonsHeld(0);

		if (pressed & PAD_BUTTON_START)
			break;
		if (pressed & PAD_BUTTON_A)
			presses++;

		printf("\x1b[2;0H");
		printf("  A was pressed %d times\n", presses);
		printf("  B is %s\n", held & PAD_BUTTON_B ? "held    " : "not held");
		printf("  Stick: %4d, %4d\n", without_drift(PAD_StickX(0)), without_drift(PAD_StickY(0)));
		printf("  Left trigger: %3d\n", PAD_TriggerL(0));
	}
	return 0;
}
```

The number in each call is the port, from 0 to 3. `\x1b[2;0H` moves the text cursor to line 2, so that each frame writes over the one before.

| Function | Returns |
| --- | --- |
| `PAD_ButtonsDown` | The buttons that went down since the scan before |
| `PAD_ButtonsHeld` | The buttons that are down now |
| `PAD_ButtonsUp` | The buttons that were let go since the scan before |
| `PAD_StickX`, `PAD_StickY` | The main stick, from -128 to 127. Right and up are positive |
| `PAD_SubStickX`, `PAD_SubStickY` | The C-stick, in the same way |
| `PAD_TriggerL`, `PAD_TriggerR` | How far a trigger is pulled, from 0 to 255 |

- **Scan once in each frame.** A second `PAD_ScanPads` in the same frame clears `PAD_ButtonsDown`, and the press is lost.
- **Keep buttons in a `u32`.** The buttons above bit 15 do not fit in the `u16` that code for libogc often uses.
- **`PAD_TRIGGER_L` and `PAD_TRIGGER_R` are the clicks** at the end of the pull. Use `PAD_TriggerL` and `PAD_TriggerR` to react earlier.

## Move through a menu with the stick or the D-pad

libogc2 also reports each stick direction as a button. A push past half way counts as one press:

```c menu.c
#include "screen.h"

#define UP   (PAD_BUTTON_UP | PADEX_STICK_UP)
#define DOWN (PAD_BUTTON_DOWN | PADEX_STICK_DOWN)

int main(void)
{
	const char *items[] = { "New game", "Continue", "Options" };
	int row = 0;

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();

		u32 pressed = PAD_ButtonsDown(0);
		if (pressed & PAD_BUTTON_START)
			break;
		if ((pressed & UP) && row > 0)
			row--;
		if ((pressed & DOWN) && row < 2)
			row++;

		printf("\x1b[2;0H");
		for (int i = 0; i < 3; i++)
			printf("  %c %s\n", i == row ? '>' : ' ', items[i]);
	}
	return 0;
}
```

The C-stick has `PADEX_SUBSTICK_UP` and the other three directions. [The constants](api/pad.md#constants) list them all.

## Make a controller rumble

The motor runs from `PAD_MOTOR_RUMBLE` until you stop it, so count the frames yourself. This program rumbles for a third of a second when the player presses A:

```c rumble.c
#include "screen.h"

int main(void)
{
	int frames_left = 0;

	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		PAD_ScanPads();

		u32 pressed = PAD_ButtonsDown(0);
		if (pressed & PAD_BUTTON_START)
			break;
		if (pressed & PAD_BUTTON_A) {
			frames_left = 20;
			PAD_ControlMotor(0, PAD_MOTOR_RUMBLE);
		} else if (frames_left > 0 && --frames_left == 0) {
			PAD_ControlMotor(0, PAD_MOTOR_STOP);
		}

		printf("\x1b[2;0H  Rumble: %s\n", frames_left ? "on " : "off");
	}
	PAD_ControlMotor(0, PAD_MOTOR_STOP);
	return 0;
}
```

- **Rumble for at least 12 frames.** The motor needs time to start, and players may not feel less.
- **Stop the motor when you pause or leave.** The controller does not stop by itself.
- **A WaveBird has no motor.** `PAD_ControlMotor` does nothing for it, and nothing for an empty port.

## Find out which ports have a controller

`PAD_ScanPads` returns one bit for each port that has a controller: bit 0 for port 1, up to bit 3 for port 4. Check the bits in each frame, because players plug controllers in and out:

```c ports.c
#include "screen.h"

int main(void)
{
	start_screen();
	PAD_Init();

	while (SYS_MainLoop()) {
		VIDEO_WaitVSync();
		u32 connected = PAD_ScanPads();

		printf("\x1b[2;0H");
		for (int port = 0; port < PAD_CHANMAX; port++)
			printf("  Port %d: %s\n", port + 1, connected & (1 << port) ? "controller" : "empty     ");

		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;
	}
	return 0;
}
```

All ports read as empty in the first frames, while libogc2 asks each port what is there. Do not show "connect a controller" before about half a second has passed.

## Other things to know

- **Hold the sticks still while the program starts.** A controller takes its centre position when it is plugged in or detected. The player can set it again: hold X, Y and START for three seconds.
- **Bongos, wheels, mice and the N64 controller** also work through `PAD_ScanPads`. See the names with `Barrel`, `Mouse` and `Steering` in [`ogc/pad.h`](api/pad.md).
- **For the Wii Remote,** use [`wiiuse/wpad.h`](api/wiiuse-wpad.md).
