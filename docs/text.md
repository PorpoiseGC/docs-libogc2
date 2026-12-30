# Text

Write text on the TV with `printf`, put it where you want it, and color it. Use this for tools, tests and messages while you develop. The [console reference](api/consol.md) lists every function.

`start_screen` in [`screen.h`](getting-started.md#build-a-program) connects `printf` to the TV.

## Write a line

`printf` works as on a computer. The text continues below the line before, and scrolls when the screen is full:

```c
printf("  Lives: %d\n", lives);
```

## Put text in one place

`\x1b[4;10H` moves the cursor to row 4 and column 10. Both count from 0. To update a number in each frame, move the cursor, write the text, and clear the rest of the line with `\x1b[K`:

```c
printf("\x1b[4;10HScore: %d\x1b[K", score);
```

Without `\x1b[K`, a shorter text leaves the end of the longer one on the screen.

## Change the color

Write a color code before the text, and `\x1b[39m` after it to go back to white:

```c
printf("  \x1b[31;1mGame over\x1b[39m\n");
```

| Color | Code |
| --- | --- |
| Red | `\x1b[31;1m` |
| Green | `\x1b[32;1m` |
| Yellow | `\x1b[33;1m` |
| Blue | `\x1b[34;1m` |
| Magenta | `\x1b[35;1m` |
| Cyan | `\x1b[36;1m` |

libogc2 ignores `\x1b[0m`, the usual code to reset a color.

## Clear the screen

```c
printf("\x1b[2J");
```

## Fit text on the screen

Each character is 8 pixels wide and 16 pixels high. Ask how many fit:

```c
CON_GetMetrics(&columns, &rows);
```

Reference: [`CON_GetMetrics`](api/consol.md#con_getmetrics)

## Text in a game

`printf` draws straight into the picture that the TV shows. It has one font and one size, and drawing with the graphics chip covers it. For text in a game, put the letters in a [texture](https://gamecube.guide/handbook/hardware/textures/) and draw a rectangle for each one.
