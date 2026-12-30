# Text

What is different from [Text in libogc](https://gamecube.guide/libogc/text/): where rows and columns start, how to reset a color, and what clearing needs.

## Put text in one place

Rows and columns count from 0. In libogc they count from 1, so the same code writes one row lower and one column further right here:

```c
printf("\x1b[4;10HScore: %d\x1b[K", score);
```

## Reset the color

libogc2 ignores `\x1b[0m`. Go back to white with `\x1b[39m`, which works in both:

```diff
-	printf("  \x1b[31;1mGame over\x1b[0m\n");
+	printf("  \x1b[31;1mGame over\x1b[39m\n");
```

## Clear text

`\x1b[K` and `\x1b[2J` clear the wrong place when the text area is narrower than the framebuffer. Give `CON_Init` the whole width, as in [Getting started](getting-started.md#change-screenh). In libogc any width works.
