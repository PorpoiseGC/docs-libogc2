<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/wiikeyboard/wsksymdef.h . Do not edit: change the headers, or written/. -->

# wiikeyboard/wsksymdef.h

`#include <wiikeyboard/wsksymdef.h>`

**Compared with libogc:** 19 new, 201 changed, 2 [no longer there](#not-in-libogc2).

## Macros

### KS_KEYCODE

```c
#define KS_KEYCODE(v) ((v) | 0xe000)
```

### KS_GROUP

```c
#define KS_GROUP(k)
```

### KS_VALUE

```c
#define KS_VALUE(k)
```

### KB_ENCODING

```c
#define KB_ENCODING(e) ((e) & 0x0000ff00)
```

### KB_VARIANT

```c
#define KB_VARIANT(e) ((e) & 0xffff00ff)
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `KS_BackSpace` | `0x08` |  |
| `KS_Tab` | `0x09` |  |
| `KS_Linefeed` | `0x0a` |  |
| `KS_Clear` | `0x0b` |  |
| `KS_Return` | `0x0d` |  |
| `KS_Escape` | `0x1b` |  |
| `KS_space` | `0x20` |  |
| `KS_exclam` | `0x21` |  |
| `KS_quotedbl` | `0x22` |  |
| `KS_numbersign` | `0x23` |  |
| `KS_dollar` | `0x24` |  |
| `KS_percent` | `0x25` |  |
| `KS_ampersand` | `0x26` |  |
| `KS_apostrophe` | `0x27` |  |
| `KS_parenleft` | `0x28` |  |
| `KS_parenright` | `0x29` |  |
| `KS_asterisk` | `0x2a` |  |
| `KS_plus` | `0x2b` |  |
| `KS_comma` | `0x2c` |  |
| `KS_minus` | `0x2d` |  |
| `KS_period` | `0x2e` |  |
| `KS_slash` | `0x2f` |  |
| `KS_0` | `0x30` |  |
| `KS_1` | `0x31` |  |
| `KS_2` | `0x32` |  |
| `KS_3` | `0x33` |  |
| `KS_4` | `0x34` |  |
| `KS_5` | `0x35` |  |
| `KS_6` | `0x36` |  |
| `KS_7` | `0x37` |  |
| `KS_8` | `0x38` |  |
| `KS_9` | `0x39` |  |
| `KS_colon` | `0x3a` |  |
| `KS_semicolon` | `0x3b` |  |
| `KS_less` | `0x3c` |  |
| `KS_equal` | `0x3d` |  |
| `KS_greater` | `0x3e` |  |
| `KS_question` | `0x3f` |  |
| `KS_at` | `0x40` |  |
| `KS_A` | `0x41` |  |
| `KS_B` | `0x42` |  |
| `KS_C` | `0x43` |  |
| `KS_D` | `0x44` |  |
| `KS_E` | `0x45` |  |
| `KS_F` | `0x46` |  |
| `KS_G` | `0x47` |  |
| `KS_H` | `0x48` |  |
| `KS_I` | `0x49` |  |
| `KS_J` | `0x4a` |  |
| `KS_K` | `0x4b` |  |
| `KS_L` | `0x4c` |  |
| `KS_M` | `0x4d` |  |
| `KS_N` | `0x4e` |  |
| `KS_O` | `0x4f` |  |
| `KS_P` | `0x50` |  |
| `KS_Q` | `0x51` |  |
| `KS_R` | `0x52` |  |
| `KS_S` | `0x53` |  |
| `KS_T` | `0x54` |  |
| `KS_U` | `0x55` |  |
| `KS_V` | `0x56` |  |
| `KS_W` | `0x57` |  |
| `KS_X` | `0x58` |  |
| `KS_Y` | `0x59` |  |
| `KS_Z` | `0x5a` |  |
| `KS_bracketleft` | `0x5b` |  |
| `KS_backslash` | `0x5c` |  |
| `KS_bracketright` | `0x5d` |  |
| `KS_asciicircum` | `0x5e` |  |
| `KS_underscore` | `0x5f` |  |
| `KS_grave` | `0x60` |  |
| `KS_a` | `0x61` |  |
| `KS_b` | `0x62` |  |
| `KS_c` | `0x63` |  |
| `KS_d` | `0x64` |  |
| `KS_e` | `0x65` |  |
| `KS_f` | `0x66` |  |
| `KS_g` | `0x67` |  |
| `KS_h` | `0x68` |  |
| `KS_i` | `0x69` |  |
| `KS_j` | `0x6a` |  |
| `KS_k` | `0x6b` |  |
| `KS_l` | `0x6c` |  |
| `KS_m` | `0x6d` |  |
| `KS_n` | `0x6e` |  |
| `KS_o` | `0x6f` |  |
| `KS_p` | `0x70` |  |
| `KS_q` | `0x71` |  |
| `KS_r` | `0x72` |  |
| `KS_s` | `0x73` |  |
| `KS_t` | `0x74` |  |
| `KS_u` | `0x75` |  |
| `KS_v` | `0x76` |  |
| `KS_w` | `0x77` |  |
| `KS_x` | `0x78` |  |
| `KS_y` | `0x79` |  |
| `KS_z` | `0x7a` |  |
| `KS_braceleft` | `0x7b` |  |
| `KS_bar` | `0x7c` |  |
| `KS_braceright` | `0x7d` |  |
| `KS_asciitilde` | `0x7e` |  |
| `KS_Delete` | `0x7f` |  |
| `KS_nobreakspace` | `0xa0` |  |
| `KS_exclamdown` | `0xa1` |  |
| `KS_cent` | `0xa2` |  |
| `KS_sterling` | `0xa3` |  |
| `KS_currency` | `0xa4` |  |
| `KS_yen` | `0xa5` |  |
| `KS_brokenbar` | `0xa6` |  |
| `KS_section` | `0xa7` |  |
| `KS_diaeresis` | `0xa8` |  |
| `KS_copyright` | `0xa9` |  |
| `KS_ordfeminine` | `0xaa` |  |
| `KS_guillemotleft` | `0xab` |  |
| `KS_notsign` | `0xac` |  |
| `KS_hyphen` | `0xad` |  |
| `KS_registered` | `0xae` |  |
| `KS_macron` | `0xaf` |  |
| `KS_degree` | `0xb0` |  |
| `KS_plusminus` | `0xb1` |  |
| `KS_twosuperior` | `0xb2` |  |
| `KS_threesuperior` | `0xb3` |  |
| `KS_acute` | `0xb4` |  |
| `KS_mu` | `0xb5` |  |
| `KS_paragraph` | `0xb6` |  |
| `KS_periodcentered` | `0xb7` |  |
| `KS_cedilla` | `0xb8` |  |
| `KS_onesuperior` | `0xb9` |  |
| `KS_masculine` | `0xba` |  |
| `KS_guillemotright` | `0xbb` |  |
| `KS_onequarter` | `0xbc` |  |
| `KS_onehalf` | `0xbd` |  |
| `KS_threequarters` | `0xbe` |  |
| `KS_questiondown` | `0xbf` |  |
| `KS_Agrave` | `0xc0` |  |
| `KS_Aacute` | `0xc1` |  |
| `KS_Acircumflex` | `0xc2` |  |
| `KS_Atilde` | `0xc3` |  |
| `KS_Adiaeresis` | `0xc4` |  |
| `KS_Aring` | `0xc5` |  |
| `KS_AE` | `0xc6` |  |
| `KS_Ccedilla` | `0xc7` |  |
| `KS_Egrave` | `0xc8` |  |
| `KS_Eacute` | `0xc9` |  |
| `KS_Ecircumflex` | `0xca` |  |
| `KS_Ediaeresis` | `0xcb` |  |
| `KS_Igrave` | `0xcc` |  |
| `KS_Iacute` | `0xcd` |  |
| `KS_Icircumflex` | `0xce` |  |
| `KS_Idiaeresis` | `0xcf` |  |
| `KS_ETH` | `0xd0` |  |
| `KS_Ntilde` | `0xd1` |  |
| `KS_Ograve` | `0xd2` |  |
| `KS_Oacute` | `0xd3` |  |
| `KS_Ocircumflex` | `0xd4` |  |
| `KS_Otilde` | `0xd5` |  |
| `KS_Odiaeresis` | `0xd6` |  |
| `KS_multiply` | `0xd7` |  |
| `KS_Ooblique` | `0xd8` |  |
| `KS_Ugrave` | `0xd9` |  |
| `KS_Uacute` | `0xda` |  |
| `KS_Ucircumflex` | `0xdb` |  |
| `KS_Udiaeresis` | `0xdc` |  |
| `KS_Yacute` | `0xdd` |  |
| `KS_THORN` | `0xde` |  |
| `KS_ssharp` | `0xdf` |  |
| `KS_agrave` | `0xe0` |  |
| `KS_aacute` | `0xe1` |  |
| `KS_acircumflex` | `0xe2` |  |
| `KS_atilde` | `0xe3` |  |
| `KS_adiaeresis` | `0xe4` |  |
| `KS_aring` | `0xe5` |  |
| `KS_ae` | `0xe6` |  |
| `KS_ccedilla` | `0xe7` |  |
| `KS_egrave` | `0xe8` |  |
| `KS_eacute` | `0xe9` |  |
| `KS_ecircumflex` | `0xea` |  |
| `KS_ediaeresis` | `0xeb` |  |
| `KS_igrave` | `0xec` |  |
| `KS_iacute` | `0xed` |  |
| `KS_icircumflex` | `0xee` |  |
| `KS_idiaeresis` | `0xef` |  |
| `KS_eth` | `0xf0` |  |
| `KS_ntilde` | `0xf1` |  |
| `KS_ograve` | `0xf2` |  |
| `KS_oacute` | `0xf3` |  |
| `KS_ocircumflex` | `0xf4` |  |
| `KS_otilde` | `0xf5` |  |
| `KS_odiaeresis` | `0xf6` |  |
| `KS_division` | `0xf7` |  |
| `KS_oslash` | `0xf8` |  |
| `KS_ugrave` | `0xf9` |  |
| `KS_uacute` | `0xfa` |  |
| `KS_ucircumflex` | `0xfb` |  |
| `KS_udiaeresis` | `0xfc` |  |
| `KS_yacute` | `0xfd` |  |
| `KS_thorn` | `0xfe` |  |
| `KS_ydiaeresis` | `0xff` |  |
| `KS_Odoubleacute` | `0x0150` |  |
| `KS_odoubleacute` | `0x0151` |  |
| `KS_Udoubleacute` | `0x0170` |  |
| `KS_udoubleacute` | `0x0171` |  |
| `KS_dead_grave` | `0x0300` |  |
| `KS_dead_acute` | `0x0301` |  |
| `KS_dead_circumflex` | `0x0302` |  |
| `KS_dead_tilde` | `0x0303` |  |
| `KS_dead_diaeresis` | `0x0308` |  |
| `KS_dead_abovering` | `0x030a` |  |
| `KS_dead_cedilla` | `0x0327` |  |
| `KS_dead_caron` | `0x0328` | New |
| `KS_Cyrillic_YO` | `0x0401` | Was `0xb3` |
| `KS_Cyrillic_YEUKR` | `0x0404` | Was `0xb4` |
| `KS_Cyrillic_IUKR` | `0x0406` | Was `0xb6` |
| `KS_Cyrillic_YI` | `0x0407` | Was `0xb7` |
| `KS_Cyrillic_A` | `0x0410` | Was `0xe1` |
| `KS_Cyrillic_BE` | `0x0411` | Was `0xe2` |
| `KS_Cyrillic_VE` | `0x0412` | Was `0xf7` |
| `KS_Cyrillic_GE` | `0x0413` | Was `0xe7` |
| `KS_Cyrillic_DE` | `0x0414` | Was `0xe4` |
| `KS_Cyrillic_IE` | `0x0415` | Was `0xe5` |
| `KS_Cyrillic_ZHE` | `0x0416` | Was `0xf6` |
| `KS_Cyrillic_ZE` | `0x0417` | Was `0xfa` |
| `KS_Cyrillic_I` | `0x0418` | Was `0xe9` |
| `KS_Cyrillic_ISHORT` | `0x0419` | Was `0xea` |
| `KS_Cyrillic_KA` | `0x041a` | Was `0xeb` |
| `KS_Cyrillic_EL` | `0x041b` | Was `0xec` |
| `KS_Cyrillic_EM` | `0x041c` | Was `0xed` |
| `KS_Cyrillic_EN` | `0x041d` | Was `0xee` |
| `KS_Cyrillic_O` | `0x041e` | Was `0xef` |
| `KS_Cyrillic_PE` | `0x041f` | Was `0xf0` |
| `KS_Cyrillic_ER` | `0x0420` | Was `0xf2` |
| `KS_Cyrillic_ES` | `0x0421` | Was `0xf3` |
| `KS_Cyrillic_TE` | `0x0422` | Was `0xf4` |
| `KS_Cyrillic_U` | `0x0423` | Was `0xf5` |
| `KS_Cyrillic_EF` | `0x0424` | Was `0xe6` |
| `KS_Cyrillic_HA` | `0x0425` | Was `0xe8` |
| `KS_Cyrillic_TSE` | `0x0426` | Was `0xe3` |
| `KS_Cyrillic_CHE` | `0x0427` | Was `0xfe` |
| `KS_Cyrillic_SHA` | `0x0428` | Was `0xfb` |
| `KS_Cyrillic_SCHA` | `0x0429` | Was `0xfd` |
| `KS_Cyrillic_HSIGHN` | `0x042a` | Was `0xff` |
| `KS_Cyrillic_YERU` | `0x042b` | Was `0xf9` |
| `KS_Cyrillic_SSIGHN` | `0x042c` | Was `0xf8` |
| `KS_Cyrillic_E` | `0x042d` | Was `0xfc` |
| `KS_Cyrillic_YU` | `0x042e` | Was `0xe0` |
| `KS_Cyrillic_YA` | `0x042f` | Was `0xf1` |
| `KS_Cyrillic_a` | `0x0430` | Was `0xc1` |
| `KS_Cyrillic_be` | `0x0431` | Was `0xc2` |
| `KS_Cyrillic_ve` | `0x0432` | Was `0xd7` |
| `KS_Cyrillic_ge` | `0x0433` | Was `0xc7` |
| `KS_Cyrillic_de` | `0x0434` | Was `0xc4` |
| `KS_Cyrillic_ie` | `0x0435` | Was `0xc5` |
| `KS_Cyrillic_zhe` | `0x0436` | Was `0xd6` |
| `KS_Cyrillic_ze` | `0x0437` | Was `0xda` |
| `KS_Cyrillic_i` | `0x0438` | Was `0xc9` |
| `KS_Cyrillic_ishort` | `0x0439` | Was `0xca` |
| `KS_Cyrillic_ka` | `0x043a` | Was `0xcb` |
| `KS_Cyrillic_el` | `0x043b` | Was `0xcc` |
| `KS_Cyrillic_em` | `0x043c` | Was `0xcd` |
| `KS_Cyrillic_en` | `0x043d` | Was `0xce` |
| `KS_Cyrillic_o` | `0x043e` | Was `0xcf` |
| `KS_Cyrillic_pe` | `0x043f` | Was `0xd0` |
| `KS_Cyrillic_er` | `0x0440` | Was `0xd2` |
| `KS_Cyrillic_es` | `0x0441` | Was `0xd3` |
| `KS_Cyrillic_te` | `0x0442` | Was `0xd4` |
| `KS_Cyrillic_u` | `0x0443` | Was `0xd5` |
| `KS_Cyrillic_ef` | `0x0444` | Was `0xc6` |
| `KS_Cyrillic_ha` | `0x0445` | Was `0xc8` |
| `KS_Cyrillic_tse` | `0x0446` | Was `0xc3` |
| `KS_Cyrillic_che` | `0x0447` | Was `0xde` |
| `KS_Cyrillic_sha` | `0x0448` | Was `0xdb` |
| `KS_Cyrillic_scha` | `0x0449` | Was `0xdd` |
| `KS_Cyrillic_hsighn` | `0x044a` | Was `0xdf` |
| `KS_Cyrillic_yeru` | `0x044b` | Was `0xd9` |
| `KS_Cyrillic_ssighn` | `0x044c` | Was `0xd8` |
| `KS_Cyrillic_e` | `0x044d` | Was `0xdc` |
| `KS_Cyrillic_yu` | `0x044e` | Was `0xc0` |
| `KS_Cyrillic_ya` | `0x044f` | Was `0xd1` |
| `KS_Cyrillic_yo` | `0x0451` | Was `0xa3` |
| `KS_Cyrillic_yeukr` | `0x0454` | Was `0xa4` |
| `KS_Cyrillic_iukr` | `0x0456` | Was `0xa6` |
| `KS_Cyrillic_yi` | `0x0457` | Was `0xa7` |
| `KS_Cyrillic_GHEUKR` | `0x0490` | Was `0xbd` |
| `KS_Cyrillic_gheukr` | `0x0491` | Was `0xad` |
| `KS_L2_Abreve` | `0x0102` | Was `0xc3` |
| `KS_L2_abreve` | `0x0103` | Was `0xe3` |
| `KS_L2_Aogonek` | `0x0104` | Was `0xa1` |
| `KS_L2_aogonek` | `0x0105` | Was `0xb1` |
| `KS_L2_Cacute` | `0x0106` | Was `0xc6` |
| `KS_L2_cacute` | `0x0107` | Was `0xe6` |
| `KS_L2_Ccaron` | `0x010c` | Was `0xc8` |
| `KS_L2_ccaron` | `0x010d` | Was `0xe8` |
| `KS_L2_Dcaron` | `0x010e` | Was `0xcf` |
| `KS_L2_dcaron` | `0x010f` | Was `0xef` |
| `KS_L2_Dstroke` | `0x0110` | Was `0xd0` |
| `KS_L2_dstroke` | `0x0111` | Was `0xf0` |
| `KS_L2_Eogonek` | `0x0118` | Was `0xca` |
| `KS_L2_eogonek` | `0x0119` | Was `0xea` |
| `KS_L2_Ecaron` | `0x011a` | Was `0xcc` |
| `KS_L2_ecaron` | `0x011b` | Was `0xec` |
| `KS_L2_Lacute` | `0x0139` | Was `0xc5` |
| `KS_L2_lacute` | `0x013a` | Was `0xe5` |
| `KS_L2_Lcaron` | `0x013d` | Was `0xa5` |
| `KS_L2_lcaron` | `0x013e` | Was `0xb5` |
| `KS_L2_Lstroke` | `0x0141` | Was `0xa3` |
| `KS_L2_lstroke` | `0x0142` | Was `0xb3` |
| `KS_L2_Nacute` | `0x0143` | Was `0xd1` |
| `KS_L2_nacute` | `0x0144` | Was `0xf1` |
| `KS_L2_Ncaron` | `0x0147` | Was `0xd2` |
| `KS_L2_Odoubleacute` | `0x0150` | Was `0xd5` |
| `KS_L2_odoubleacute` | `0x0151` | Was `0xf5` |
| `KS_L2_Racute` | `0x0154` | Was `0xc0` |
| `KS_L2_racute` | `0x0155` | Was `0xe0` |
| `KS_L2_Rcaron` | `0x0158` | Was `0xd8` |
| `KS_L2_rcaron` | `0x0159` | Was `0xf8` |
| `KS_L2_Sacute` | `0x015a` | Was `0xa6` |
| `KS_L2_sacute` | `0x015b` | Was `0xb6` |
| `KS_L2_Scedilla` | `0x015e` | Was `0xaa` |
| `KS_L2_scedilla` | `0x015f` | Was `0xba` |
| `KS_L2_Scaron` | `0x0160` | Was `0xa9` |
| `KS_L2_scaron` | `0x0161` | Was `0xb9` |
| `KS_L2_Tcedilla` | `0x0162` | Was `0xde` |
| `KS_L2_tcedilla` | `0x0163` | Was `0xfe` |
| `KS_L2_Tcaron` | `0x0164` | Was `0xab` |
| `KS_L2_tcaron` | `0x0165` | Was `0xbb` |
| `KS_L2_Uring` | `0x016e` | Was `0xd9` |
| `KS_L2_uring` | `0x016f` | Was `0xf9` |
| `KS_L2_Udoubleacute` | `0x0170` | Was `0xdb` |
| `KS_L2_udoubleacute` | `0x0171` | Was `0xfb` |
| `KS_L2_Zacute` | `0x0179` | Was `0xac` |
| `KS_L2_zacute` | `0x017a` | Was `0xbc` |
| `KS_L2_Zdotabove` | `0x017b` | Was `0xaf` |
| `KS_L2_zdotabove` | `0x017c` | Was `0xbf` |
| `KS_L2_Zcaron` | `0x017d` | Was `0xae` |
| `KS_L2_zcaron` | `0x017e` | Was `0xbe` |
| `KS_L2_caron` | `0x02c7` | Was `0xb7` |
| `KS_L2_breve` | `0x02d8` | Was `0xa2` |
| `KS_L2_dotabove` | `0x02d9` | Was `0xff` |
| `KS_L2_ogonek` | `0x02db` | Was `0xb2` |
| `KS_L2_dblacute` | `0x02dd` | Was `0xbd` |
| `KS_L5_Gbreve` | `0x011e` | Was `0xd0` |
| `KS_L5_gbreve` | `0x011f` | Was `0xf0` |
| `KS_L5_Idotabove` | `0x0130` | Was `0xdd` |
| `KS_L5_idotless` | `0x0131` | Was `0xfd` |
| `KS_L5_Scedilla` | `0x015e` | Was `0xde` |
| `KS_L5_scedilla` | `0x015f` | Was `0xfe` |
| `KS_L7_rightdblquot` | `0x201d` | Was `0xa1` |
| `KS_L7_dbllow9quot` | `0x201e` | Was `0xa5` |
| `KS_L7_Ostroke` | `0x00d8` | Was `0xa8` |
| `KS_L7_Rcedilla` | `0x0156` | Was `0xaa` |
| `KS_L7_AE` | `0x00c0` | Was `0xaf` |
| `KS_L7_leftdblquot` | `0x201c` | Was `0xb4` |
| `KS_L7_ostroke` | `0x00f8` | Was `0xb8` |
| `KS_L7_rcedilla` | `0x0157` | Was `0xba` |
| `KS_L7_ae` | `0x00e6` | Was `0xbf` |
| `KS_L7_Aogonek` | `0x0104` | Was `0xc0` |
| `KS_L7_Iogonek` | `0x012e` | Was `0xc1` |
| `KS_L7_Amacron` | `0x0100` | Was `0xc2` |
| `KS_L7_Cacute` | `0x0106` | Was `0xc3` |
| `KS_L7_Eogonek` | `0x0118` | Was `0xc6` |
| `KS_L7_Emacron` | `0x0112` | Was `0xc7` |
| `KS_L7_Ccaron` | `0x010c` | Was `0xc8` |
| `KS_L7_Zacute` | `0x0179` | Was `0xca` |
| `KS_L7_Edot` | `0x0116` | Was `0xcb` |
| `KS_L7_Gcedilla` | `0x0122` | Was `0xcc` |
| `KS_L7_Kcedilla` | `0x0136` | Was `0xcd` |
| `KS_L7_Imacron` | `0x012a` | Was `0xce` |
| `KS_L7_Lcedilla` | `0x013b` | Was `0xcf` |
| `KS_L7_Scaron` | `0x0160` | Was `0xd0` |
| `KS_L7_Nacute` | `0x0143` | Was `0xd1` |
| `KS_L7_Ncedilla` | `0x0145` | Was `0xd2` |
| `KS_L7_Omacron` | `0x014c` | Was `0xd4` |
| `KS_L7_Uogonek` | `0x0172` | Was `0xd8` |
| `KS_L7_Lstroke` | `0x0141` | Was `0xd9` |
| `KS_L7_Sacute` | `0x015a` | Was `0xda` |
| `KS_L7_Umacron` | `0x016a` | Was `0xdb` |
| `KS_L7_Zdot` | `0x017b` | Was `0xdd` |
| `KS_L7_Zcaron` | `0x017d` | Was `0xde` |
| `KS_L7_aogonek` | `0x0105` | Was `0xe0` |
| `KS_L7_iogonek` | `0x012f` | Was `0xe1` |
| `KS_L7_amacron` | `0x0101` | Was `0xe2` |
| `KS_L7_cacute` | `0x0107` | Was `0xe3` |
| `KS_L7_eogonek` | `0x0119` | Was `0xe6` |
| `KS_L7_emacron` | `0x0113` | Was `0xe7` |
| `KS_L7_ccaron` | `0x010d` | Was `0xe8` |
| `KS_L7_zacute` | `0x017a` | Was `0xea` |
| `KS_L7_edot` | `0x0117` | Was `0xeb` |
| `KS_L7_gcedilla` | `0x0123` | Was `0xec` |
| `KS_L7_kcedilla` | `0x0137` | Was `0xed` |
| `KS_L7_imacron` | `0x012b` | Was `0xee` |
| `KS_L7_lcedilla` | `0x013c` | Was `0xef` |
| `KS_L7_scaron` | `0x0161` | Was `0xf0` |
| `KS_L7_nacute` | `0x0144` | Was `0xf1` |
| `KS_L7_ncedilla` | `0x0146` | Was `0xf2` |
| `KS_L7_omacron` | `0x014d` | Was `0xf4` |
| `KS_L7_uogonek` | `0x0173` | Was `0xf8` |
| `KS_L7_lstroke` | `0x0142` | Was `0xf9` |
| `KS_L7_sacute` | `0x015b` | Was `0xfa` |
| `KS_L7_umacron` | `0x016b` | Was `0xfb` |
| `KS_L7_zdot` | `0x017c` | Was `0xfd` |
| `KS_L7_zcaron` | `0x017e` | Was `0xfe` |
| `KS_L7_rightsnglquot` | `0x2019` | Was `0xff` |
| `KS_Shift_L` | `0xf101` |  |
| `KS_Shift_R` | `0xf102` |  |
| `KS_Control_L` | `0xf103` |  |
| `KS_Control_R` | `0xf104` |  |
| `KS_Caps_Lock` | `0xf105` |  |
| `KS_Shift_Lock` | `0xf106` |  |
| `KS_Alt_L` | `0xf107` |  |
| `KS_Alt_R` | `0xf108` |  |
| `KS_Multi_key` | `0xf109` |  |
| `KS_Mode_switch` | `0xf10a` |  |
| `KS_Num_Lock` | `0xf10b` |  |
| `KS_Hold_Screen` | `0xf10c` |  |
| `KS_Cmd` | `0xf10d` |  |
| `KS_Cmd1` | `0xf10e` |  |
| `KS_Cmd2` | `0xf10f` |  |
| `KS_Meta_L` | `0xf110` |  |
| `KS_Meta_R` | `0xf111` |  |
| `KS_Zenkaku_Hankaku` | `0xf112 /* Zenkaku/Hankaku toggle */` |  |
| `KS_Hiragana_Katakana` | `0xf113 /* Hiragana/Katakana toggle */` |  |
| `KS_Henkan_Mode` | `0xf114 /* Start/Stop Conversion */` |  |
| `KS_Henkan` | `0xf115 /* Alias for Henkan_Mode */` |  |
| `KS_Muhenkan` | `0xf116 /* Cancel Conversion */` |  |
| `KS_Mode_Lock` | `0xf117` |  |
| `KS_KP_F1` | `0xf291` |  |
| `KS_KP_F2` | `0xf292` |  |
| `KS_KP_F3` | `0xf293` |  |
| `KS_KP_F4` | `0xf294` |  |
| `KS_KP_Home` | `0xf295` |  |
| `KS_KP_Left` | `0xf296` |  |
| `KS_KP_Up` | `0xf297` |  |
| `KS_KP_Right` | `0xf298` |  |
| `KS_KP_Down` | `0xf299` |  |
| `KS_KP_Prior` | `0xf29a` |  |
| `KS_KP_Next` | `0xf29b` |  |
| `KS_KP_End` | `0xf29c` |  |
| `KS_KP_Begin` | `0xf29d` |  |
| `KS_KP_Insert` | `0xf29e` |  |
| `KS_KP_Delete` | `0xf29f` |  |
| `KS_KP_Space` | `0xf220` |  |
| `KS_KP_Tab` | `0xf209` |  |
| `KS_KP_Enter` | `0xf20d` |  |
| `KS_KP_Equal` | `0xf23d` |  |
| `KS_KP_Numbersign` | `0xf223` |  |
| `KS_KP_Multiply` | `0xf22a` |  |
| `KS_KP_Add` | `0xf22b` |  |
| `KS_KP_Separator` | `0xf22c` |  |
| `KS_KP_Subtract` | `0xf22d` |  |
| `KS_KP_Decimal` | `0xf22e` |  |
| `KS_KP_Divide` | `0xf22f` |  |
| `KS_KP_0` | `0xf230` |  |
| `KS_KP_1` | `0xf231` |  |
| `KS_KP_2` | `0xf232` |  |
| `KS_KP_3` | `0xf233` |  |
| `KS_KP_4` | `0xf234` |  |
| `KS_KP_5` | `0xf235` |  |
| `KS_KP_6` | `0xf236` |  |
| `KS_KP_7` | `0xf237` |  |
| `KS_KP_8` | `0xf238` |  |
| `KS_KP_9` | `0xf239` |  |
| `KS_f1` | `0xf300` |  |
| `KS_f2` | `0xf301` |  |
| `KS_f3` | `0xf302` |  |
| `KS_f4` | `0xf303` |  |
| `KS_f5` | `0xf304` |  |
| `KS_f6` | `0xf305` |  |
| `KS_f7` | `0xf306` |  |
| `KS_f8` | `0xf307` |  |
| `KS_f9` | `0xf308` |  |
| `KS_f10` | `0xf309` |  |
| `KS_f11` | `0xf30a` |  |
| `KS_f12` | `0xf30b` |  |
| `KS_f13` | `0xf30c` |  |
| `KS_f14` | `0xf30d` |  |
| `KS_f15` | `0xf30e` |  |
| `KS_f16` | `0xf30f` |  |
| `KS_f17` | `0xf310` |  |
| `KS_f18` | `0xf311` |  |
| `KS_f19` | `0xf312` |  |
| `KS_f20` | `0xf313` |  |
| `KS_f21` | `0xf314` | New |
| `KS_f22` | `0xf315` | New |
| `KS_f23` | `0xf316` | New |
| `KS_f24` | `0xf317` | New |
| `KS_F1` | `0xf340` |  |
| `KS_F2` | `0xf341` |  |
| `KS_F3` | `0xf342` |  |
| `KS_F4` | `0xf343` |  |
| `KS_F5` | `0xf344` |  |
| `KS_F6` | `0xf345` |  |
| `KS_F7` | `0xf346` |  |
| `KS_F8` | `0xf347` |  |
| `KS_F9` | `0xf348` |  |
| `KS_F10` | `0xf349` |  |
| `KS_F11` | `0xf34a` |  |
| `KS_F12` | `0xf34b` |  |
| `KS_F13` | `0xf34c` |  |
| `KS_F14` | `0xf34d` |  |
| `KS_F15` | `0xf34e` |  |
| `KS_F16` | `0xf34f` |  |
| `KS_F17` | `0xf350` |  |
| `KS_F18` | `0xf351` |  |
| `KS_F19` | `0xf352` |  |
| `KS_F20` | `0xf353` |  |
| `KS_F21` | `0xf354` | New |
| `KS_F22` | `0xf355` | New |
| `KS_F23` | `0xf356` | New |
| `KS_F24` | `0xf357` | New |
| `KS_Home` | `0xf381` |  |
| `KS_Prior` | `0xf382` |  |
| `KS_Next` | `0xf383` |  |
| `KS_Up` | `0xf384` |  |
| `KS_Down` | `0xf385` |  |
| `KS_Left` | `0xf386` |  |
| `KS_Right` | `0xf387` |  |
| `KS_End` | `0xf388` |  |
| `KS_Insert` | `0xf389` |  |
| `KS_Help` | `0xf38a` |  |
| `KS_Execute` | `0xf38b` |  |
| `KS_Find` | `0xf38c` |  |
| `KS_Select` | `0xf38d` |  |
| `KS_Again` | `0xf38e` |  |
| `KS_Props` | `0xf38f` |  |
| `KS_Undo` | `0xf390` |  |
| `KS_Front` | `0xf391` |  |
| `KS_Copy` | `0xf392` |  |
| `KS_Open` | `0xf393` |  |
| `KS_Paste` | `0xf394` |  |
| `KS_Cut` | `0xf395` |  |
| `KS_Backtab` | `0xf396` | New |
| `KS_Menu` | `0xf3c0` |  |
| `KS_Pause` | `0xf3c1` |  |
| `KS_Print_Screen` | `0xf3c2` |  |
| `KS_AudioMute` | `0xf3d1` |  |
| `KS_AudioLower` | `0xf3d2` |  |
| `KS_AudioRaise` | `0xf3d3` |  |
| `KS_Cmd_Screen0` | `0xf400` |  |
| `KS_Cmd_Screen1` | `0xf401` |  |
| `KS_Cmd_Screen2` | `0xf402` |  |
| `KS_Cmd_Screen3` | `0xf403` |  |
| `KS_Cmd_Screen4` | `0xf404` |  |
| `KS_Cmd_Screen5` | `0xf405` |  |
| `KS_Cmd_Screen6` | `0xf406` |  |
| `KS_Cmd_Screen7` | `0xf407` |  |
| `KS_Cmd_Screen8` | `0xf408` |  |
| `KS_Cmd_Screen9` | `0xf409` |  |
| `KS_Cmd_Screen10` | `0xf40a` |  |
| `KS_Cmd_Screen11` | `0xf40b` |  |
| `KS_Cmd_Debugger` | `0xf420` |  |
| `KS_Cmd_ResetEmul` | `0xf421` |  |
| `KS_Cmd_ResetClose` | `0xf422` |  |
| `KS_Cmd_BacklightOn` | `0xf423` |  |
| `KS_Cmd_BacklightOff` | `0xf424` |  |
| `KS_Cmd_BacklightToggle` | `0xf425` |  |
| `KS_Cmd_BrightnessUp` | `0xf426` |  |
| `KS_Cmd_BrightnessDown` | `0xf427` |  |
| `KS_Cmd_BrightnessRotate` | `0xf428` |  |
| `KS_Cmd_ContrastUp` | `0xf429` |  |
| `KS_Cmd_ContrastDown` | `0xf42a` |  |
| `KS_Cmd_ContrastRotate` | `0xf42b` |  |
| `KS_Cmd_ScrollBack` | `0xf42c` |  |
| `KS_Cmd_ScrollFwd` | `0xf42d` |  |
| `KS_Cmd_KbdReset` | `0xf42e` |  |
| `KS_Cmd_Sleep` | `0xf42f` | New |
| `KS_Cmd_KbdBacklightToggle` | `0xf430` | New |
| `KS_Cmd_KbdBacklightUp` | `0xf431` | New |
| `KS_Cmd_KbdBacklightDown` | `0xf432` | New |
| `KS_voidSymbol` | `0xf500` |  |
| `KS_GROUP_Mod` | `0xf100` |  |
| `KS_GROUP_Keypad` | `0xf200` |  |
| `KS_GROUP_Function` | `0xf300` |  |
| `KS_GROUP_Command` | `0xf400` |  |
| `KS_GROUP_Internal` | `0xf500` |  |
| `KS_GROUP_Dead` | `0xf801 /* not encoded in keysym */` |  |
| `KS_GROUP_Ascii` | `0xf802 /* not encoded in keysym */` |  |
| `KS_GROUP_Keycode` | `0xf803 /* not encoded in keysym */` |  |
| `KS_NUMKEYCODES` | `0x1000` |  |
| `KB_NONE` | `0x0000` |  |
| `KB_USER` | `0x0100` |  |
| `KB_US` | `0x0200` |  |
| `KB_DE` | `0x0300` |  |
| `KB_DK` | `0x0400` |  |
| `KB_IT` | `0x0500` |  |
| `KB_FR` | `0x0600` |  |
| `KB_UK` | `0x0700` |  |
| `KB_JP` | `0x0800` |  |
| `KB_SV` | `0x0900` |  |
| `KB_NO` | `0x0a00` |  |
| `KB_ES` | `0x0b00` |  |
| `KB_HU` | `0x0c00` |  |
| `KB_BE` | `0x0d00` |  |
| `KB_RU` | `0x0e00` |  |
| `KB_SG` | `0x0f00` |  |
| `KB_SF` | `0x1000` |  |
| `KB_PT` | `0x1100` |  |
| `KB_UA` | `0x1200` |  |
| `KB_LT` | `0x1300` |  |
| `KB_LA` | `0x1400` |  |
| `KB_BR` | `0x1500` |  |
| `KB_NL` | `0x1600` |  |
| `KB_TR` | `0x1700` |  |
| `KB_PL` | `0x1800` |  |
| `KB_SI` | `0x1900` |  |
| `KB_CF` | `0x1a00` |  |
| `KB_LV` | `0x1b00` |  |
| `KB_IS` | `0x1c00` | New |
| `KB_EE` | `0x1d00` | New |
| `KB_NODEAD` | `0x00000001 /* disable dead accents */` | Was `0x000001 /* disable dead accents */` |
| `KB_DECLK` | `0x00000002 /* DEC LKnnn layout */` | Was `0x000002 /* DEC LKnnn layout */` |
| `KB_LK401` | `0x00000004 /* DEC LK401 instead LK201 */` | Was `0x000004 /* DEC LK401 instead LK201 */` |
| `KB_SWAPCTRLCAPS` | `0x00000008 /* swap Left-Control and Caps-Lock */` | Was `0x000008 /* swap Left-Control and Caps-Lock */` |
| `KB_DVORAK` | `0x00000010 /* Dvorak layout */` | Was `0x000010 /* Dvorak layout */` |
| `KB_METAESC` | `0x00000020 /* generate ESC prefix on ALT-key */` | Was `0x000020 /* generate ESC prefix on ALT-key */` |
| `KB_NOENCODING` | `0x00000080 /* no encodings available */` | New |
| `KB_APPLE` | `0x00010000 /* Apple specific layout */` | Was `0x010000 /* Apple specific layout */` |
| `KB_COLEMAK` | `0x02000000 /* Colemak layout */` | New |
| `KB_DEFAULT` | `0x80000000 /* (attach-only) default layout */` | New |
| `KB_ENCTAB` | `{ KB_USER, "user" }, { KB_US, "us" }, { KB_DE, "de" }, { KB_DK, "dk" }, { KB_IT, "it" }…` | Was `{ KB_USER, "user" }, { KB_US, "us" }, { KB_DE, "de" }, { KB_` |
| `KB_VARTAB` | `{ KB_NODEAD, "nodead" }, { KB_DECLK, "declk" }, { KB_LK401, "lk401" }, { KB_SWAPCTRLCAP…` | Was `{ KB_NODEAD, "nodead" }, { KB_DECLK, "declk" }, { KB_LK401,` |

## Not in libogc2

These are in libogc's `wiikeyboard/wsksymdef.h`, but not in libogc2.

- `KB_IOPENER`
- `KB_MACHDEP`
