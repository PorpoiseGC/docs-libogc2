# Text

What is different from [Text in libogc](https://gamecube.guide/libogc/text/): where rows and columns start, how to reset a color, and what clearing needs.

## Put text in one place

Rows and columns count from 0. In libogc they count from 1, so the same code writes one row lower and one column further right here:

```c
printf("\x1b[4;10HScore: %d\x1b[K", score);
```

## Reset the color

Use `\x1b[39m` to go back to white. It works in both libraries, and `\x1b[0m` only in libogc:

```diff
-	printf("  \x1b[31;1mGame over\x1b[0m\n");
+	printf("  \x1b[31;1mGame over\x1b[39m\n");
```

## Clear text

Make the text area as wide as the framebuffer, as in [Getting started](getting-started.md#change-screenh). `\x1b[K` and `\x1b[2J` expect that width. In libogc any width works.
