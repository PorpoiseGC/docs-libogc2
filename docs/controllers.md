# Controllers

What is different from [Controllers in libogc](https://gamecube.guide/libogc/controllers/): the sticks also work as buttons, and more kinds of controllers work.

## Keep buttons in a u32

[`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown), [`PAD_ButtonsHeld`](api/pad.md#pad_buttonsheld) and [`PAD_ButtonsUp`](api/pad.md#pad_buttonsup) return a `u32`. In libogc they return a `u16`. A `u16` variable compiles without a warning, and loses the stick directions below.

## Use a stick as buttons

Each direction of a stick is also a button. A push past half way counts as one press, so a menu needs no code of its own for the stick:

```c
#define UP   (PAD_BUTTON_UP | PADEX_STICK_UP)
#define DOWN (PAD_BUTTON_DOWN | PADEX_STICK_DOWN)
```

Reference: [`PAD_BUTTON_UP`](api/pad.md#other-constants), [`PADEX_STICK_UP`](api/pad.md#other-constants), [`PAD_BUTTON_DOWN`](api/pad.md#other-constants), [`PADEX_STICK_DOWN`](api/pad.md#other-constants)

```c
u32 pressed = PAD_ButtonsDown(0);
if ((pressed & UP) && row > 0)
	row--;
if ((pressed & DOWN) && row < 2)
	row++;
```

Reference: [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown)

The C-stick has [`PADEX_SUBSTICK_UP`](api/pad.md#other-constants) and the other three directions.

## A press counts once

When a controller has no new data, libogc2 clears [`PAD_ButtonsDown`](api/pad.md#pad_buttonsdown). libogc keeps the answer from the scan before, so one press can count twice there. You do not need the extra comparison that the libogc page describes.

## Use other controllers

Bongos, wheels, mice and the N64 controller also work through [`PAD_ScanPads`](api/pad.md#pad_scanpads). Look for the names with `Barrel`, `Steering` and `Mouse` in the [reference](api/pad.md).
