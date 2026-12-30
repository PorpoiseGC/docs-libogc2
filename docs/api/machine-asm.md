<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/machine/asm.h

`#include <ogc/machine/asm.h>`

**Compared with libogc:** 156 new, 16 changed.

## Macros

### THRM1_THRESHOLD

**New in libogc2**

```c
#define THRM1_THRESHOLD(n)
```

### THRM2_THRESHOLD

**New in libogc2**

```c
#define THRM2_THRESHOLD(n)
```

### THRM3_CALIBRATION

**New in libogc2**

```c
#define THRM3_CALIBRATION(x)
```

### THRM3_SITV

**New in libogc2**

```c
#define THRM3_SITV(n)
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `SPRG0` | `272` |  |
| `SPRG1` | `273` |  |
| `SPRG2` | `274` |  |
| `SPRG3` | `275` |  |
| `EAR` | `282` |  |
| `DABR` | `1013` |  |
| `IABR` | `1010` |  |
| `PMC1` | `953` |  |
| `PMC2` | `954` |  |
| `PMC3` | `957` |  |
| `PMC4` | `958` |  |
| `MMCR0` | `952` |  |
| `MMCR1` | `956` |  |
| `THRM1` | `1020` |  |
| `THRM2` | `1021` |  |
| `THRM3` | `1022` |  |
| `LINK_REGISTER_CALLEE_UPDATE_ROOM` | `4` | New |
| `EXCEPTION_NUMBER` | `8` | New |
| `SRR0_OFFSET` | `12` | New |
| `SRR1_OFFSET` | `16` | New |
| `GPR0_OFFSET` | `20` | New |
| `GPR1_OFFSET` | `24` | New |
| `GPR2_OFFSET` | `28` | New |
| `GPR3_OFFSET` | `32` | New |
| `GPR4_OFFSET` | `36` | New |
| `GPR5_OFFSET` | `40` | New |
| `GPR6_OFFSET` | `44` | New |
| `GPR7_OFFSET` | `48` | New |
| `GPR8_OFFSET` | `52` | New |
| `GPR9_OFFSET` | `56` | New |
| `GPR10_OFFSET` | `60` | New |
| `GPR11_OFFSET` | `64` | New |
| `GPR12_OFFSET` | `68` | New |
| `GPR13_OFFSET` | `72` | New |
| `GPR14_OFFSET` | `76` | New |
| `GPR15_OFFSET` | `80` | New |
| `GPR16_OFFSET` | `84` | New |
| `GPR17_OFFSET` | `88` | New |
| `GPR18_OFFSET` | `92` | New |
| `GPR19_OFFSET` | `96` | New |
| `GPR20_OFFSET` | `100` | New |
| `GPR21_OFFSET` | `104` | New |
| `GPR22_OFFSET` | `108` | New |
| `GPR23_OFFSET` | `112` | New |
| `GPR24_OFFSET` | `116` | New |
| `GPR25_OFFSET` | `120` | New |
| `GPR26_OFFSET` | `124` | New |
| `GPR27_OFFSET` | `128` | New |
| `GPR28_OFFSET` | `132` | New |
| `GPR29_OFFSET` | `136` | New |
| `GPR30_OFFSET` | `140` | New |
| `GPR31_OFFSET` | `144` | New |
| `GQR0_OFFSET` | `148` | New |
| `GQR1_OFFSET` | `152` | New |
| `GQR2_OFFSET` | `156` | New |
| `GQR3_OFFSET` | `160` | New |
| `GQR4_OFFSET` | `164` | New |
| `GQR5_OFFSET` | `168` | New |
| `GQR6_OFFSET` | `172` | New |
| `GQR7_OFFSET` | `176` | New |
| `CR_OFFSET` | `180` | New |
| `LR_OFFSET` | `184` | New |
| `CTR_OFFSET` | `188` | New |
| `XER_OFFSET` | `192` | New |
| `MSR_OFFSET` | `196` | New |
| `DABR_OFFSET` | `200` | New |
| `STATE_OFFSET` | `204` | New |
| `MODE_OFFSET` | `206` | New |
| `FPR0_OFFSET` | `208` | New |
| `FPR1_OFFSET` | `216` | New |
| `FPR2_OFFSET` | `224` | New |
| `FPR3_OFFSET` | `232` | New |
| `FPR4_OFFSET` | `240` | New |
| `FPR5_OFFSET` | `248` | New |
| `FPR6_OFFSET` | `256` | New |
| `FPR7_OFFSET` | `264` | New |
| `FPR8_OFFSET` | `272` | New |
| `FPR9_OFFSET` | `280` | New |
| `FPR10_OFFSET` | `288` | New |
| `FPR11_OFFSET` | `296` | New |
| `FPR12_OFFSET` | `304` | New |
| `FPR13_OFFSET` | `312` | New |
| `FPR14_OFFSET` | `320` | New |
| `FPR15_OFFSET` | `328` | New |
| `FPR16_OFFSET` | `336` | New |
| `FPR17_OFFSET` | `344` | New |
| `FPR18_OFFSET` | `352` | New |
| `FPR19_OFFSET` | `360` | New |
| `FPR20_OFFSET` | `368` | New |
| `FPR21_OFFSET` | `376` | New |
| `FPR22_OFFSET` | `384` | New |
| `FPR23_OFFSET` | `392` | New |
| `FPR24_OFFSET` | `400` | New |
| `FPR25_OFFSET` | `408` | New |
| `FPR26_OFFSET` | `416` | New |
| `FPR27_OFFSET` | `424` | New |
| `FPR28_OFFSET` | `432` | New |
| `FPR29_OFFSET` | `440` | New |
| `FPR30_OFFSET` | `448` | New |
| `FPR31_OFFSET` | `456` | New |
| `FPSCR_OFFSET` | `464` | New |
| `PSFPR0_OFFSET` | `472` | New |
| `PSFPR1_OFFSET` | `480` | New |
| `PSFPR2_OFFSET` | `488` | New |
| `PSFPR3_OFFSET` | `496` | New |
| `PSFPR4_OFFSET` | `504` | New |
| `PSFPR5_OFFSET` | `512` | New |
| `PSFPR6_OFFSET` | `520` | New |
| `PSFPR7_OFFSET` | `528` | New |
| `PSFPR8_OFFSET` | `536` | New |
| `PSFPR9_OFFSET` | `544` | New |
| `PSFPR10_OFFSET` | `552` | New |
| `PSFPR11_OFFSET` | `560` | New |
| `PSFPR12_OFFSET` | `568` | New |
| `PSFPR13_OFFSET` | `576` | New |
| `PSFPR14_OFFSET` | `584` | New |
| `PSFPR15_OFFSET` | `592` | New |
| `PSFPR16_OFFSET` | `600` | New |
| `PSFPR17_OFFSET` | `608` | New |
| `PSFPR18_OFFSET` | `616` | New |
| `PSFPR19_OFFSET` | `624` | New |
| `PSFPR20_OFFSET` | `632` | New |
| `PSFPR21_OFFSET` | `640` | New |
| `PSFPR22_OFFSET` | `648` | New |
| `PSFPR23_OFFSET` | `656` | New |
| `PSFPR24_OFFSET` | `664` | New |
| `PSFPR25_OFFSET` | `672` | New |
| `PSFPR26_OFFSET` | `680` | New |
| `PSFPR27_OFFSET` | `688` | New |
| `PSFPR28_OFFSET` | `696` | New |
| `PSFPR29_OFFSET` | `704` | New |
| `PSFPR30_OFFSET` | `712` | New |
| `PSFPR31_OFFSET` | `720` | New |
| `EXCEPTION_FRAME_END` | `728` | New |
| `IBAT0U` | `528` |  |
| `IBAT0L` | `529` |  |
| `IBAT1U` | `530` |  |
| `IBAT1L` | `531` |  |
| `IBAT2U` | `532` |  |
| `IBAT2L` | `533` |  |
| `IBAT3U` | `534` |  |
| `IBAT3L` | `535` |  |
| `IBAT4U` | `560` |  |
| `IBAT4L` | `561` |  |
| `IBAT5U` | `562` |  |
| `IBAT5L` | `563` |  |
| `IBAT6U` | `564` |  |
| `IBAT6L` | `565` |  |
| `IBAT7U` | `566` |  |
| `IBAT7L` | `567` |  |
| `DBAT0U` | `536` |  |
| `DBAT0L` | `537` |  |
| `DBAT1U` | `538` |  |
| `DBAT1L` | `539` |  |
| `DBAT2U` | `540` |  |
| `DBAT2L` | `541` |  |
| `DBAT3U` | `542` |  |
| `DBAT3L` | `543` |  |
| `DBAT4U` | `568` |  |
| `DBAT4L` | `569` |  |
| `DBAT5U` | `570` |  |
| `DBAT5L` | `571` |  |
| `DBAT6U` | `572` |  |
| `DBAT6L` | `573` |  |
| `DBAT7U` | `574` |  |
| `DBAT7L` | `575` |  |
| `HID0` | `1008` |  |
| `HID1` | `1009` |  |
| `HID2` | `920` |  |
| `HID4` | `1011` |  |
| `GQR0` | `912` |  |
| `GQR1` | `913` |  |
| `GQR2` | `914` |  |
| `GQR3` | `915` |  |
| `GQR4` | `916` |  |
| `GQR5` | `917` |  |
| `GQR6` | `918` |  |
| `GQR7` | `919` |  |
| `L2CR` | `1017` |  |
| `WPAR` | `921` |  |
| `DMAU` | `922` |  |
| `DMAL` | `923` |  |
| `ECID0` | `924` | New |
| `ECID1` | `925` | New |
| `ECID2` | `926` | New |
| `ECID3` | `927` | New |
| `MSR_POW` | `0x00040000` | Was `PPCBIT(13)` |
| `MSR_ILE` | `0x00010000` | Was `PPCBIT(15)` |
| `MSR_EE` | `0x00008000` | Was `PPCBIT(16)` |
| `MSR_PR` | `0x00004000` | Was `PPCBIT(17)` |
| `MSR_FP` | `0x00002000` | Was `PPCBIT(18)` |
| `MSR_ME` | `0x00001000` | Was `PPCBIT(19)` |
| `MSR_FE0` | `0x00000800` | Was `PPCBIT(20)` |
| `MSR_SE` | `0x00000400` | Was `PPCBIT(21)` |
| `MSR_BE` | `0x00000200` | Was `PPCBIT(22)` |
| `MSR_FE1` | `0x00000100` | Was `PPCBIT(23)` |
| `MSR_IP` | `0x00000040` | Was `PPCBIT(25)` |
| `MSR_IR` | `0x00000020` | Was `PPCBIT(26)` |
| `MSR_DR` | `0x00000010` | Was `PPCBIT(27)` |
| `MSR_PM` | `0x00000004` | Was `PPCBIT(29)` |
| `MSR_RI` | `0x00000002` | Was `PPCBIT(30)` |
| `MSR_LE` | `0x00000001` | Was `PPCBIT(31)` |
| `DSISR_NOHPTE` | `0x40000000` | New |
| `DSISR_ST` | `0x02000000` | New |
| `DSISR_DABR` | `0x00400000` | New |
| `DSISR_EAR` | `0x00100000` | New |
| `SRR1_DMA` | `0x00200000` | New |
| `SRR1_L2DP` | `0x00100000` | New |
| `SRR1_MCPIN` | `0x00080000` | New |
| `SRR1_TEA` | `0x00040000` | New |
| `SRR1_DP` | `0x00020000` | New |
| `SRR1_AP` | `0x00010000` | New |
| `SRR1_ISI_NOHPTE` | `0x40000000` | New |
| `SRR1_PRG_FPE` | `0x00100000` | New |
| `SRR1_PRG_ILL` | `0x00080000` | New |
| `SRR1_PRG_PRIV` | `0x00040000` | New |
| `SRR1_PRG_TRAP` | `0x00020000` | New |
| `THRM1_TIN` | `0x80000000` | New |
| `THRM1_TIV` | `0x40000000` | New |
| `THRM1_THRESHOLD_MASK` | `0x3F800000` | New |
| `THRM1_TID` | `0x00000004` | New |
| `THRM1_TIE` | `0x00000002` | New |
| `THRM1_V` | `0x00000001` | New |
| `THRM2_TIN` | `THRM1_TIN` | New |
| `THRM2_TIV` | `THRM1_TIV` | New |
| `THRM2_THRESHOLD_MASK` | `THRM1_THRESHOLD_MASK` | New |
| `THRM2_TID` | `THRM1_TID` | New |
| `THRM2_TIE` | `THRM1_TIE` | New |
| `THRM2_V` | `THRM1_V` | New |
| `THRM3_CALIBRATION_MASK` | `0x3E000000` | New |
| `THRM3_SITV_MASK` | `0x00003FFE` | New |
| `THRM3_E` | `0x00000001` | New |
| `PPC_ALIGNMENT` | `8` |  |
| `PPC_CACHE_ALIGNMENT` | `32` |  |
