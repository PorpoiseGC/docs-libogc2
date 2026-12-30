# Memory

What is different from [Memory in libogc](https://gamecube.guide/libogc/memory/): a function for memory that you never give back, and support for more memory. The rules for the cache are the same.

## Get memory for good

[`SYS_AllocArenaMem1Hi`](api/system.md#sys_allocarenamem1hi) takes memory from the end of the free part, before `malloc` can use it. It cannot be given back, and leaves no gaps:

```c
void *level = SYS_AllocArenaMem1Hi(LEVEL_SIZE, 32);
```

Reference: [`SYS_AllocArenaMem1Hi`](api/system.md#sys_allocarenamem1hi)

It returns `NULL` when there is not enough. [`SYS_AllocArenaMem1Lo`](api/system.md#sys_allocarenamem1lo) takes from the start. In libogc you move the limits yourself, with [`SYS_SetArena1Hi`](api/system.md#sys_setarena1hi).

## Other differences

| What | libogc | libogc2 |
| --- | --- | --- |
| A console with more main memory | Not supported | Up to 64 MB |
| A memory expansion for the sound memory | | [`AR_GetExpansionSize`](api/aram.md#ar_getexpansionsize) returns its size |
| Check an address for the hardware | | [`SYS_IsDMAAddress`](api/system.md#sys_isdmaaddress) |
