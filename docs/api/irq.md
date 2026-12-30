<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/irq.h . Do not edit: change the headers, or written/. -->

# ogc/irq.h

`#include <ogc/irq.h>`

Interrupt subsystem.

**Compared with libogc:** 33 new, 36 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### IRQ_Request

**Changed from libogc**

```c
irq_handler_t IRQ_Request(u32 nIrq, irq_handler_t pHndl);
```

In libogc:

```c
raw_irq_handler_t IRQ_Request(u32 nIrq, raw_irq_handler_t pHndl, void *pCtx);
```

Register an interrupt handler.

| Parameter | Meaning |
| --- | --- |
| `nIrq` | interrupt number to which to register the handler |
| `pHndl` | pointer to the handler callback function which to call when interrupt has triggered |

**Returns** Old interrupt handler, else NULL

### IRQ_Free

**Changed from libogc**

```c
irq_handler_t IRQ_Free(u32 nIrq);
```

In libogc:

```c
raw_irq_handler_t IRQ_Free(u32 nIrq);
```

Free an interrupt handler.

| Parameter | Meaning |
| --- | --- |
| `nIrq` | interrupt number for which to free the handler |

**Returns** Old interrupt handler, else NULL

### IRQ_GetHandler

**Changed from libogc**

```c
irq_handler_t IRQ_GetHandler(u32 nIrq);
```

In libogc:

```c
raw_irq_handler_t IRQ_GetHandler(u32 nIrq);
```

Get the handler from interrupt number.

| Parameter | Meaning |
| --- | --- |
| `nIrq` | interrupt number for which to retrieve the handler |

**Returns** interrupt handler, else NULL

### IRQ_Disable

```c
u32 IRQ_Disable(void);
```

Disable the complete IRQ subsystem. No interrupts will be served. Multithreading kernel fully disabled.

**Returns** Old state of the IRQ subsystem

### IRQ_Restore

```c
void IRQ_Restore(u32 level);
```

Restore the IRQ subsystem with the given level. This is function should be used together with [`IRQ_Disable()`](#irq_disable)

| Parameter | Meaning |
| --- | --- |
| `level` | IRQ level to restore to. |

### __MaskIrq

```c
void __MaskIrq(u32 nMask);
```

### __UnmaskIrq

```c
void __UnmaskIrq(u32 nMask);
```

## Macros

### IRQMASK

```c
#define IRQMASK(irq) (0x80000000u>>(irq))
```

## Types

### irq_handler_t

**New in libogc2**

```c
typedef void(* irq_handler_t) (u32 irq, frame_context *ctx);
```

function pointer typedef for the interrupt handler callback

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `IM_NONE` | `(0xffffffff)` | New |
| `IRQ_MEM0` | `0` | New |
| `IRQ_MEM1` | `1` | New |
| `IRQ_MEM2` | `2` | New |
| `IRQ_MEM3` | `3` | New |
| `IRQ_MEMADDRESS` | `4` | New |
| `IRQ_DSP_AI` | `5` | New |
| `IRQ_DSP_ARAM` | `6` | New |
| `IRQ_DSP_DSP` | `7` | New |
| `IRQ_AI` | `8` | New |
| `IRQ_EXI0_EXI` | `9` | New |
| `IRQ_EXI0_TC` | `10` | New |
| `IRQ_EXI0_EXT` | `11` | New |
| `IRQ_EXI1_EXI` | `12` | New |
| `IRQ_EXI1_TC` | `13` | New |
| `IRQ_EXI1_EXT` | `14` | New |
| `IRQ_EXI2_EXI` | `15` | New |
| `IRQ_EXI2_TC` | `16` | New |
| `IRQ_PI_CP` | `17` | New |
| `IRQ_PI_PETOKEN` | `18` | New |
| `IRQ_PI_PEFINISH` | `19` | New |
| `IRQ_PI_SI` | `20` | New |
| `IRQ_PI_DI` | `21` | New |
| `IRQ_PI_RSW` | `22` | New |
| `IRQ_PI_ERROR` | `23` | New |
| `IRQ_PI_VI` | `24` | New |
| `IRQ_PI_DEBUG` | `25` | New |
| `IRQ_PI_HSP` | `26` | New |
| `IRQ_PI_ACR` | `27` | New, Wii only |
| `IRQ_MAX` | `32` | New |
| `IM_MEM0` | `IRQMASK(IRQ_MEM0)` | Was `IRQMASK(IRQ_MEM0)` |
| `IM_MEM1` | `IRQMASK(IRQ_MEM1)` | Was `IRQMASK(IRQ_MEM1)` |
| `IM_MEM2` | `IRQMASK(IRQ_MEM2)` | Was `IRQMASK(IRQ_MEM2)` |
| `IM_MEM3` | `IRQMASK(IRQ_MEM3)` | Was `IRQMASK(IRQ_MEM3)` |
| `IM_MEMADDRESS` | `IRQMASK(IRQ_MEMADDRESS)` | Was `IRQMASK(IRQ_MEMADDRESS)` |
| `IM_MEM` | `(IM_MEM0\|IM_MEM1\|IM_MEM2\|IM_MEM3\|IM_MEMADDRESS)` | Was `(IM_MEM0\|IM_MEM1\|IM_MEM2\|IM_MEM3\|IM_MEMADDRESS)` |
| `IM_DSP_AI` | `IRQMASK(IRQ_DSP_AI)` | Was `IRQMASK(IRQ_DSP_AI)` |
| `IM_DSP_ARAM` | `IRQMASK(IRQ_DSP_ARAM)` | Was `IRQMASK(IRQ_DSP_ARAM)` |
| `IM_DSP_DSP` | `IRQMASK(IRQ_DSP_DSP)` | Was `IRQMASK(IRQ_DSP_DSP)` |
| `IM_DSP` | `(IM_DSP_AI\|IM_DSP_ARAM\|IM_DSP_DSP)` | Was `(IM_DSP_AI\|IM_DSP_ARAM\|IM_DSP_DSP)` |
| `IM_AI` | `IRQMASK(IRQ_AI)` | Was `IRQMASK(IRQ_AI)` |
| `IM_EXI0_EXI` | `IRQMASK(IRQ_EXI0_EXI)` | Was `IRQMASK(IRQ_EXI0_EXI)` |
| `IM_EXI0_TC` | `IRQMASK(IRQ_EXI0_TC)` | Was `IRQMASK(IRQ_EXI0_TC)` |
| `IM_EXI0_EXT` | `IRQMASK(IRQ_EXI0_EXT)` | Was `IRQMASK(IRQ_EXI0_EXT)` |
| `IM_EXI0` | `(IM_EXI0_EXI\|IM_EXI0_TC\|IM_EXI0_EXT)` | Was `(IM_EXI0_EXI\|IM_EXI0_TC\|IM_EXI0_EXT)` |
| `IM_EXI1_EXI` | `IRQMASK(IRQ_EXI1_EXI)` | Was `IRQMASK(IRQ_EXI1_EXI)` |
| `IM_EXI1_TC` | `IRQMASK(IRQ_EXI1_TC)` | Was `IRQMASK(IRQ_EXI1_TC)` |
| `IM_EXI1_EXT` | `IRQMASK(IRQ_EXI1_EXT)` | Was `IRQMASK(IRQ_EXI1_EXT)` |
| `IM_EXI1` | `(IM_EXI1_EXI\|IM_EXI1_TC\|IM_EXI1_EXT)` | Was `(IM_EXI1_EXI\|IM_EXI1_TC\|IM_EXI1_EXT)` |
| `IM_EXI2_EXI` | `IRQMASK(IRQ_EXI2_EXI)` | Was `IRQMASK(IRQ_EXI2_EXI)` |
| `IM_EXI2_TC` | `IRQMASK(IRQ_EXI2_TC)` | Was `IRQMASK(IRQ_EXI2_TC)` |
| `IM_EXI2` | `(IM_EXI2_EXI\|IM_EXI2_TC)` | Was `(IM_EXI2_EXI\|IM_EXI2_TC)` |
| `IM_EXI` | `(IM_EXI0\|IM_EXI1\|IM_EXI2)` | Was `(IM_EXI0\|IM_EXI1\|IM_EXI2)` |
| `IM_PI_CP` | `IRQMASK(IRQ_PI_CP)` | Was `IRQMASK(IRQ_PI_CP)` |
| `IM_PI_PETOKEN` | `IRQMASK(IRQ_PI_PETOKEN)` | Was `IRQMASK(IRQ_PI_PETOKEN)` |
| `IM_PI_PEFINISH` | `IRQMASK(IRQ_PI_PEFINISH)` | Was `IRQMASK(IRQ_PI_PEFINISH)` |
| `IM_PI_SI` | `IRQMASK(IRQ_PI_SI)` | Was `IRQMASK(IRQ_PI_SI)` |
| `IM_PI_DI` | `IRQMASK(IRQ_PI_DI)` | Was `IRQMASK(IRQ_PI_DI)` |
| `IM_PI_RSW` | `IRQMASK(IRQ_PI_RSW)` | Was `IRQMASK(IRQ_PI_RSW)` |
| `IM_PI_ERROR` | `IRQMASK(IRQ_PI_ERROR)` | Was `IRQMASK(IRQ_PI_ERROR)` |
| `IM_PI_VI` | `IRQMASK(IRQ_PI_VI)` | Was `IRQMASK(IRQ_PI_VI)` |
| `IM_PI_DEBUG` | `IRQMASK(IRQ_PI_DEBUG)` | Was `IRQMASK(IRQ_PI_DEBUG)` |
| `IM_PI_HSP` | `IRQMASK(IRQ_PI_HSP)` | Was `IRQMASK(IRQ_PI_HSP)` |
| `IM_PI` | `(IM_PI_CP\|IM_PI_PETOKEN\|IM_PI_PEFINISH\|IM_PI_SI\|IM_PI_DI\|IM_PI_RSW\|IM_PI_ERROR\|IM_PI_VI…` | New |
| `IM_PI_ACR` | `IRQMASK(IRQ_PI_ACR)` | New, Wii only |

## Not in libogc2

These are in libogc's `ogc/irq.h`, but not in libogc2.

- `raw_irq_handler_t`
