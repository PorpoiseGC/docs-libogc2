# Controllers

Read buttons, sticks and triggers, make a controller rumble, and support up to four players. The [controller reference](api/pad.md) lists every function.

Call `PAD_Init` once when the program starts, and `PAD_ScanPads` once in each frame, as in [The main loop](main-loop.md). The number in the calls below is the port. Ports count from 0, so port 1 on the console is 0.

## React to a button

`PAD_ButtonsDown` has the buttons that went down since the frame before. `PAD_ButtonsHeld` has the buttons that are down now:

```c
if (PAD_ButtonsDown(0) & PAD_BUTTON_A)
	coins++;
shield = PAD_ButtonsHeld(0) & PAD_BUTTON_B;
```

Reference: [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown), [`PAD_ButtonsHeld`](api/pad.md#pad_buttonsheld)

The buttons are `PAD_BUTTON_A`, `B`, `X`, `Y` and `START`, and `PAD_TRIGGER_Z`, `L` and `R`. The D-pad is `PAD_BUTTON_UP`, `DOWN`, `LEFT` and `RIGHT`.

To keep the buttons in a variable, use a `u32`. A `u16` loses the [stick directions](#move-through-a-menu).

## Move with a stick

`PAD_StickX` and `PAD_StickY` return a number from -128 to 127. Right and up are positive. A stick that nobody touches seldom returns exactly 0, so ignore small numbers:

```c
#define DEAD_ZONE 15

static int without_drift(int value)
{
	return value > -DEAD_ZONE && value < DEAD_ZONE ? 0 : value;
}
```

On the screen `y` grows downwards, so subtract it:

```c
x += without_drift(PAD_StickX(0)) / 16;
y -= without_drift(PAD_StickY(0)) / 16;
```

Reference: [`PAD_StickX`](api/pad.md#pad_stickx), [`PAD_StickY`](api/pad.md#pad_sticky)

`PAD_SubStickX` and `PAD_SubStickY` do the same for the yellow C-stick.

## Read a trigger

A trigger has two parts. `PAD_TriggerL` and `PAD_TriggerR` return how far it is pulled, from 0 to 255. `PAD_TRIGGER_L` and `PAD_TRIGGER_R` are the clicks at the end:

```c
int speed = PAD_TriggerR(0) / 32;
if (PAD_ButtonsDown(0) & PAD_TRIGGER_R)
	printf("\x1b[9;0H  The right trigger is all the way in\n");
```

Reference: [`PAD_TriggerR`](api/pad.md#pad_triggerr), [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown)

## Move through a menu

libogc2 also reports each direction of a stick as a button. A push past half way counts as one press, so the stick and the D-pad work in the same way:

```c
#define UP   (PAD_BUTTON_UP | PADEX_STICK_UP)
#define DOWN (PAD_BUTTON_DOWN | PADEX_STICK_DOWN)
```

```c
u32 pressed = PAD_ButtonsDown(0);
if ((pressed & UP) && row > 0)
	row--;
if ((pressed & DOWN) && row < 2)
	row++;
```

Reference: [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown)

The C-stick has `PADEX_SUBSTICK_UP` and the other three directions.

## Make a controller rumble

The motor runs until you stop it, so count the frames. `rumble` is an `int` that keeps its value between frames:

```c
if (PAD_ButtonsDown(0) & PAD_BUTTON_A) {
	rumble = 20;
	PAD_ControlMotor(0, PAD_MOTOR_RUMBLE);
} else if (rumble > 0 && --rumble == 0) {
	PAD_ControlMotor(0, PAD_MOTOR_STOP);
}
```

Reference: [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown), [`PAD_ControlMotor`](api/pad.md#pad_controlmotor)

A motor needs time to start, so players may not feel less than 12 frames. Also stop the motor when the game pauses and before the program ends.

`PAD_ControlMotor` does nothing for a WaveBird, which has no motor, and nothing for an empty port.

## Support more players

Call the same functions with another port:

```c
for (int port = 0; port < PAD_CHANMAX; port++) {
	if (PAD_ButtonsDown(port) & PAD_BUTTON_A)
		score[port]++;
}
```

Reference: [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown)

An empty port has no buttons down, so you do not have to check it first.

## Ask for a missing controller

`PAD_ScanPads` returns one bit for each port that has a controller. Bit 0 is port 1. Show the message only after half a second, because all ports are empty in the first frames, while libogc2 asks each one what is there:

```c
u32 connected = PAD_ScanPads();
missing = connected & 1 ? 0 : missing + 1;
if (missing > 30)
	printf("\x1b[2;0H  Plug a controller into port 1\x1b[K\n");
```

Reference: [`PAD_ScanPads`](api/pad.md#pad_scanpads)

`missing` is an `int` that counts frames and keeps its value between them.

## Use other controllers

Bongos, wheels, mice and the N64 controller also work through `PAD_ScanPads`. Look for the names with `Barrel`, `Steering` and `Mouse` in the [reference](api/pad.md). For the Wii Remote, use [`wiiuse/wpad.h`](api/wiiuse-wpad.md).

## If a press gets lost

- **`PAD_ScanPads` runs twice in a frame.** The second call clears `PAD_ButtonsDown`. Call it in one place only.
- **The program waits for something else,** such as a memory card. A press that begins and ends in that time is not seen. Do slow work in [a thread](threads.md).

## If a stick pulls to one side

A controller takes its center from where the stick is when the console finds it. Let go of the stick, and hold X, Y and START for three seconds to set the center again.
