<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/machine/processor.h . Do not edit: change the headers, or written/. -->

# ogc/machine/processor.h

`#include <ogc/machine/processor.h>`

**Compared with libogc:** 27 new, 4 changed.

## Functions

### bswap16

```c
u16 bswap16(u16 val);
```

### bswap32

```c
u32 bswap32(u32 val);
```

### bswap64

```c
u64 bswap64(u64 val);
```

### cntlzw

```c
u32 cntlzw(u32 val);
```

### cntlzd

**New in libogc2**

```c
u32 cntlzd(u64 val);
```

### read32

```c
u32 read32(u32 addr);
```

### write32

```c
void write32(u32 addr, u32 x);
```

### mask32

```c
void mask32(u32 addr, u32 clear, u32 set);
```

### read16

```c
u16 read16(u32 addr);
```

### write16

```c
void write16(u32 addr, u16 x);
```

### read8

```c
u8 read8(u32 addr);
```

### write8

```c
void write8(u32 addr, u8 x);
```

### writef32

**New in libogc2**

```c
void writef32(u32 addr, f32 x);
```

## Macros

### __stringify

```c
#define __stringify(rn) #rn
```

### ATTRIBUTE_ALIGN

```c
#define ATTRIBUTE_ALIGN(v) __attribute__((aligned(v)))
```

### STACK_ALIGN

```c
#define STACK_ALIGN(type, name, cnt, alignment)
```

### _sync

```c
#define _sync() __asm__ __volatile__("sync")
```

### _isync

**New in libogc2**

```c
#define _isync() __asm__ __volatile__("isync")
```

### _nop

```c
#define _nop() __asm__ __volatile__("nop")
```

### ppcsync

```c
#define ppcsync() __asm__ __volatile__("sc" : : : "r9", "r10")
```

### ppchalt

**New in libogc2**

```c
#define ppchalt()
```

### mfpvr

```c
#define mfpvr()
```

### mfdcr

```c
#define mfdcr(_rn)
```

### mtdcr

```c
#define mtdcr(rn, val) __asm__ __volatile__("mtdcr " __stringify(rn) ",%0" : : "r" (val))
```

### mfmsr

**New in libogc2**

```c
#define mfmsr()
```

### mtmsr

**New in libogc2**

```c
#define mtmsr(val) __asm__ __volatile__("mtmsr %0" : : "r" (val))
```

### mfdec

```c
#define mfdec()
```

### mtdec

```c
#define mtdec(_val) __asm__ __volatile__("mtdec %0" : : "r" (_val))
```

### mfspr

**New in libogc2**

```c
#define mfspr(_rn)
```

### mtspr

**New in libogc2**

```c
#define mtspr(_rn, _val) __asm__ __volatile__("mtspr " __stringify(_rn) ",%0" : : "r" (_val))
```

### mfwpar

```c
#define mfwpar() mfspr(WPAR)
```

### mtwpar

```c
#define mtwpar(_val) mtspr(WPAR,_val)
```

### mfmmcr0

```c
#define mfmmcr0() mfspr(MMCR0)
```

### mtmmcr0

```c
#define mtmmcr0(_val) mtspr(MMCR0,_val)
```

### mfmmcr1

```c
#define mfmmcr1() mfspr(MMCR1)
```

### mtmmcr1

```c
#define mtmmcr1(_val) mtspr(MMCR1,_val)
```

### mfpmc1

```c
#define mfpmc1() mfspr(PMC1)
```

### mtpmc1

```c
#define mtpmc1(_val) mtspr(PMC1,_val)
```

### mfpmc2

```c
#define mfpmc2() mfspr(PMC2)
```

### mtpmc2

```c
#define mtpmc2(_val) mtspr(PMC2,_val)
```

### mfpmc3

```c
#define mfpmc3() mfspr(PMC3)
```

### mtpmc3

```c
#define mtpmc3(_val) mtspr(PMC3,_val)
```

### mfpmc4

```c
#define mfpmc4() mfspr(PMC4)
```

### mtpmc4

```c
#define mtpmc4(_val) mtspr(PMC4,_val)
```

### mfhid0

```c
#define mfhid0() mfspr(HID0)
```

### mthid0

```c
#define mthid0(_val) mtspr(HID0,_val)
```

### mfhid1

```c
#define mfhid1() mfspr(HID1)
```

### mthid1

```c
#define mthid1(_val) mtspr(HID1,_val)
```

### mfhid2

```c
#define mfhid2() mfspr(HID2)
```

### mthid2

```c
#define mthid2(_val) mtspr(HID2,_val)
```

### mfhid4

```c
#define mfhid4() mfspr(HID4)
```

### mthid4

```c
#define mthid4(_val) mtspr(HID4,_val)
```

### mfthrm1

**New in libogc2**

```c
#define mfthrm1() mfspr(THRM1)
```

### mtthrm1

**New in libogc2**

```c
#define mtthrm1(_val) mtspr(THRM1,_val)
```

### mfthrm2

**New in libogc2**

```c
#define mfthrm2() mfspr(THRM2)
```

### mtthrm2

**New in libogc2**

```c
#define mtthrm2(_val) mtspr(THRM2,_val)
```

### mfthrm3

**New in libogc2**

```c
#define mfthrm3() mfspr(THRM3)
```

### mtthrm3

**New in libogc2**

```c
#define mtthrm3(_val) mtspr(THRM3,_val)
```

### __lhbrx

**Changed from libogc**

```c
#define __lhbrx(base, index)
```

In libogc:

```c
u16 __lhbrx(const void *base, unsigned index);
```

### __lwbrx

**Changed from libogc**

```c
#define __lwbrx(base, index)
```

In libogc:

```c
u32 __lwbrx(const void *base, unsigned index);
```

### __lswi

**New in libogc2**

```c
#define __lswi(base, bytes)
```

### __lsdi

**New in libogc2**

```c
#define __lsdi(base, bytes)
```

### __lswx

**New in libogc2**

```c
#define __lswx(base, bytes)
```

### __lsdx

**New in libogc2**

```c
#define __lsdx(base, bytes)
```

### __sthbrx

**Changed from libogc**

```c
#define __sthbrx(base, index, value) __asm__ __volatile__ ("sthbrx	%0,%1,%2" : : "r"((u16)(value)), "Ob"(index), "r"(base) : "memory")
```

In libogc:

```c
void __sthbrx(void *base, unsigned index, u16 value);
```

### __stwbrx

**Changed from libogc**

```c
#define __stwbrx(base, index, value) __asm__ __volatile__ ("stwbrx	%0,%1,%2" : : "r"((u32)(value)), "Ob"(index), "r"(base) : "memory")
```

In libogc:

```c
void __stwbrx(void *base, unsigned index, u32 value);
```

### __stswi

**New in libogc2**

```c
#define __stswi(base, bytes, value) __asm__ __volatile__ ("stswi	%1,%P0,%2" : "=Q"(*(u32*)(base)) : "r"((u32)(value)), "i"(bytes))
```

### __stsdi

**New in libogc2**

```c
#define __stsdi(base, bytes, value) __asm__ __volatile__ ("stswi	%1,%P0,%2" : "=Q"(*(u64*)(base)) : "r"((u64)(value)), "i"(bytes))
```

### __stswx

**New in libogc2**

```c
#define __stswx(base, bytes, value)
```

### __stsdx

**New in libogc2**

```c
#define __stsdx(base, bytes, value)
```

### _CPU_MSR_GET

**New in libogc2**

```c
#define _CPU_MSR_GET(_msr_value)
```

### _CPU_MSR_SET

**New in libogc2**

```c
#define _CPU_MSR_SET(_msr_value) { __asm__ __volatile__ ("mtmsr %0" : "=&r" ((_msr_value)) : "0" ((_msr_value))); }
```

### _CPU_ISR_Enable

**New in libogc2**

```c
#define _CPU_ISR_Enable()
```

### _CPU_ISR_Disable

```c
#define _CPU_ISR_Disable(_isr_cookie)
```

### _CPU_ISR_Restore

```c
#define _CPU_ISR_Restore(_isr_cookie)
```

### _CPU_ISR_Flash

```c
#define _CPU_ISR_Flash(_isr_cookie)
```

### _CPU_FPR_Enable

**New in libogc2**

```c
#define _CPU_FPR_Enable()
```

### _CPU_FPR_Disable

**New in libogc2**

```c
#define _CPU_FPR_Disable()
```
