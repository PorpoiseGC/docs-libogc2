<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/gx.h: constants

`#include <ogc/gx.h>`

### Clipping mode

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_CLIP_ENABLE` | `0` |  |  |
| `GX_CLIP_DISABLE` | `1` |  |  |
| `GX_CLIP_REJECT_DISABLE` | `3` | Disable clipping and trivial rejection. | New |

### Color channel ID

| Name | Value | Compared |
| --- | --- | --- |
| `GX_COLOR0` | `0` |  |
| `GX_COLOR1` | `1` |  |
| `GX_ALPHA0` | `2` |  |
| `GX_ALPHA1` | `3` |  |
| `GX_COLOR0A0` | `4` |  |
| `GX_COLOR1A1` | `5` |  |
| `GX_COLOR_ZERO` | `6` | New |
| `GX_ALPHA_BUMP` | `7` |  |
| `GX_ALPHA_BUMPN` | `8` |  |
| `GX_COLOR_NULL` | `0xff` | New |
| `GX_COLORZERO` | `GX_COLOR_ZERO` | Was `6` |
| `GX_COLORNULL` | `GX_COLOR_NULL` | Was `0xff` |

### Matrix type

| Name | Value |
| --- | --- |
| `GX_MTX3x4` | `0` |
| `GX_MTX2x4` | `1` |

### Vertex format index

| Name | Value | Compared |
| --- | --- | --- |
| `GX_VTXFMT0` | `0` |  |
| `GX_VTXFMT1` | `1` |  |
| `GX_VTXFMT2` | `2` |  |
| `GX_VTXFMT3` | `3` |  |
| `GX_VTXFMT4` | `4` |  |
| `GX_VTXFMT5` | `5` |  |
| `GX_VTXFMT6` | `6` |  |
| `GX_VTXFMT7` | `7` |  |
| `GX_MAX_VTXFMT` | `8` | New |
| `GX_MAXVTXFMT` | `GX_MAX_VTXFMT` | Was `8` |

### Vertex data input type

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_NONE` | `0` | Input data is not used |
| `GX_DIRECT` | `1` | Input data is set direct |
| `GX_INDEX8` | `2` | Input data is set by a 8bit index |
| `GX_INDEX16` | `3` | Input data is set by a 16bit index |

### Number of components in an attribute

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_U8` | `0` | Unsigned 8-bit integer |
| `GX_S8` | `1` | Signed 8-bit integer |
| `GX_U16` | `2` | Unsigned 16-bit integer |
| `GX_S16` | `3` | Signed 16-bit integer |
| `GX_F32` | `4` | 32-bit floating-point |
| `GX_RGB565` | `0` | 16-bit RGB |
| `GX_RGB8` | `1` | 24-bit RGB |
| `GX_RGBX8` | `2` | 32-bit RGBX |
| `GX_RGBA4` | `3` | 16-bit RGBA |
| `GX_RGBA6` | `4` | 24-bit RGBA |
| `GX_RGBA8` | `5` | 32-bit RGBA |

### Attribute component type

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_POS_XY` | `0` | X,Y position |
| `GX_POS_XYZ` | `1` | X,Y,Z position |
| `GX_NRM_XYZ` | `0` | X,Y,Z normal |
| `GX_NRM_NBT` | `1` |  |
| `GX_NRM_NBT3` | `2` |  |
| `GX_CLR_RGB` | `0` | RGB color |
| `GX_CLR_RGBA` | `1` | RGBA color |
| `GX_TEX_S` | `0` | One texture dimension |
| `GX_TEX_ST` | `1` | Two texture dimensions |

### Vertex attribute array type

| Name | Value | Compared |
| --- | --- | --- |
| `GX_VA_PNMTXIDX` | `0` | New |
| `GX_VA_TEX0MTXIDX` | `1` |  |
| `GX_VA_TEX1MTXIDX` | `2` |  |
| `GX_VA_TEX2MTXIDX` | `3` |  |
| `GX_VA_TEX3MTXIDX` | `4` |  |
| `GX_VA_TEX4MTXIDX` | `5` |  |
| `GX_VA_TEX5MTXIDX` | `6` |  |
| `GX_VA_TEX6MTXIDX` | `7` |  |
| `GX_VA_TEX7MTXIDX` | `8` |  |
| `GX_VA_POS` | `9` |  |
| `GX_VA_NRM` | `10` |  |
| `GX_VA_CLR0` | `11` |  |
| `GX_VA_CLR1` | `12` |  |
| `GX_VA_TEX0` | `13` |  |
| `GX_VA_TEX1` | `14` |  |
| `GX_VA_TEX2` | `15` |  |
| `GX_VA_TEX3` | `16` |  |
| `GX_VA_TEX4` | `17` |  |
| `GX_VA_TEX5` | `18` |  |
| `GX_VA_TEX6` | `19` |  |
| `GX_VA_TEX7` | `20` |  |
| `GX_POSMTXARRAY` | `21` |  |
| `GX_NRMMTXARRAY` | `22` |  |
| `GX_TEXMTXARRAY` | `23` |  |
| `GX_LIGHTARRAY` | `24` |  |
| `GX_VA_NBT` | `25` |  |
| `GX_VA_MAX_ATTR` | `26` | New |
| `GX_VA_NULL` | `0xff` |  |
| `GX_VA_PTNMTXIDX` | `GX_VA_PNMTXIDX` | Was `0` |
| `GX_VA_MAXATTR` | `GX_VA_MAX_ATTR` | Was `26` |

### Primitive type

Collection of primitive types that can be drawn by the GP.

> [!NOTE]
> Which type you use depends on your needs; however, performance can increase by using triangle strips or fans instead of discrete triangles.

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_POINTS` | `0xB8` | Draws a series of points. Each vertex is a single point. |
| `GX_LINES` | `0xA8` | Draws a series of unconnected line segments. Each pair of vertices makes a line. |
| `GX_LINESTRIP` | `0xB0` | Draws a series of lines. Each vertex (besides the first) makes a line between it and the previous. |
| `GX_TRIANGLES` | `0x90` | Draws a series of unconnected triangles. Three vertices make a single triangle. |
| `GX_TRIANGLESTRIP` | `0x98` | Draws a series of triangles. Each triangle (besides the first) shares a side with the previous triangle. Each vertex (besides the first two) completes a triangle. |
| `GX_TRIANGLEFAN` | `0xA0` | Draws a single triangle fan. The first vertex is the "centerpoint". The second and third vertex complete the first triangle. Each subsequent vertex completes another triangle which shares a side with the previous triangle (except the first triangle) and has the centerpoint vertex as one of the vertices. |
| `GX_QUADS` | `0x80` | Draws a series of unconnected quads. Every four vertices completes a quad. Internally, each quad is translated into a pair of triangles. |

### Light ID

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_LIGHT0` | `0x001` | Light 0 |  |
| `GX_LIGHT1` | `0x002` | Light 2 |  |
| `GX_LIGHT2` | `0x004` | Light 3 |  |
| `GX_LIGHT3` | `0x008` | Light 4 |  |
| `GX_LIGHT4` | `0x010` | Light 5 |  |
| `GX_LIGHT5` | `0x020` | Light 6 |  |
| `GX_LIGHT6` | `0x040` | Light 7 |  |
| `GX_LIGHT7` | `0x080` | Light 8 |  |
| `GX_MAX_LIGHT` | `0x100` | All lights | New |
| `GX_LIGHT_NULL` | `0x000` | No lights | New |
| `GX_MAXLIGHT` | `GX_MAX_LIGHT` |  | Was `0x100` |
| `GX_LIGHTNULL` | `GX_LIGHT_NULL` |  | Was `0x000` |

### Diffuse function

| Name | Value |
| --- | --- |
| `GX_DF_NONE` | `0` |
| `GX_DF_SIGNED` | `1` |
| `GX_DF_CLAMP` | `2` |

### Attenuation function

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_AF_SPEC` | `0` | Specular computation |
| `GX_AF_SPOT` | `1` | Spot light attenuation |
| `GX_AF_NONE` | `2` | No attenuation |

### Position-normal matrix index

| Name | Value |
| --- | --- |
| `GX_PNMTX0` | `0` |
| `GX_PNMTX1` | `3` |
| `GX_PNMTX2` | `6` |
| `GX_PNMTX3` | `9` |
| `GX_PNMTX4` | `12` |
| `GX_PNMTX5` | `15` |
| `GX_PNMTX6` | `18` |
| `GX_PNMTX7` | `21` |
| `GX_PNMTX8` | `24` |
| `GX_PNMTX9` | `27` |

### Texture matrix index

| Name | Value |
| --- | --- |
| `GX_TEXMTX0` | `30` |
| `GX_TEXMTX1` | `33` |
| `GX_TEXMTX2` | `36` |
| `GX_TEXMTX3` | `39` |
| `GX_TEXMTX4` | `42` |
| `GX_TEXMTX5` | `45` |
| `GX_TEXMTX6` | `48` |
| `GX_TEXMTX7` | `51` |
| `GX_TEXMTX8` | `54` |
| `GX_TEXMTX9` | `57` |
| `GX_IDENTITY` | `60` |

### Post-transform texture matrix index

| Name | Value |
| --- | --- |
| `GX_DTTMTX0` | `64` |
| `GX_DTTMTX1` | `67` |
| `GX_DTTMTX2` | `70` |
| `GX_DTTMTX3` | `73` |
| `GX_DTTMTX4` | `76` |
| `GX_DTTMTX5` | `79` |
| `GX_DTTMTX6` | `82` |
| `GX_DTTMTX7` | `85` |
| `GX_DTTMTX8` | `88` |
| `GX_DTTMTX9` | `91` |
| `GX_DTTMTX10` | `94` |
| `GX_DTTMTX11` | `97` |
| `GX_DTTMTX12` | `100` |
| `GX_DTTMTX13` | `103` |
| `GX_DTTMTX14` | `106` |
| `GX_DTTMTX15` | `109` |
| `GX_DTTMTX16` | `112` |
| `GX_DTTMTX17` | `115` |
| `GX_DTTMTX18` | `118` |
| `GX_DTTMTX19` | `121` |
| `GX_DTTIDENTITY` | `125` |

### texture coordinate slot

| Name | Value | Compared |
| --- | --- | --- |
| `GX_TEXCOORD0` | `0x0` |  |
| `GX_TEXCOORD1` | `0x1` |  |
| `GX_TEXCOORD2` | `0x2` |  |
| `GX_TEXCOORD3` | `0x3` |  |
| `GX_TEXCOORD4` | `0x4` |  |
| `GX_TEXCOORD5` | `0x5` |  |
| `GX_TEXCOORD6` | `0x6` |  |
| `GX_TEXCOORD7` | `0x7` |  |
| `GX_MAX_TEXCOORD` | `0x8` | New |
| `GX_TEXCOORD_NULL` | `0xff` | New |
| `GX_MAXCOORD` | `GX_MAX_TEXCOORD` | Was `0x8` |
| `GX_TEXCOORDNULL` | `GX_TEXCOORD_NULL` | Was `0xff` |

### Texture format

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_TF_I4` | `0x0` |  |  |
| `GX_TF_I8` | `0x1` |  |  |
| `GX_TF_IA4` | `0x2` |  |  |
| `GX_TF_IA8` | `0x3` |  |  |
| `GX_TF_RGB565` | `0x4` |  |  |
| `GX_TF_RGB5A3` | `0x5` |  |  |
| `GX_TF_RGBA8` | `0x6` |  |  |
| `GX_TF_CI4` | `0x8` |  |  |
| `GX_TF_CI8` | `0x9` |  |  |
| `GX_TF_CI14` | `0xA` |  | Was `0xa` |
| `GX_TF_CMPR` | `0xE` | Compressed |  |
| `GX_TL_IA8` | `0x0` |  | Was `0x00` |
| `GX_TL_RGB565` | `0x1` |  | Was `0x01` |
| `GX_TL_RGB5A3` | `0x2` |  | Was `0x02` |
| `GX_MAX_TLUTFMT` | `0x3` |  | New |
| `GX_CTF_R4` | `(0x0\|_GX_TF_CTF)` | For copying 4 bits from red |  |
| `GX_CTF_RA4` | `(0x2\|_GX_TF_CTF)` | For copying 4 bits from red, 4 bits from alpha |  |
| `GX_CTF_RA8` | `(0x3\|_GX_TF_CTF)` | For copying 8 bits from red, 8 bits from alpha |  |
| `GX_CTF_YUVA8` | `(0x6\|_GX_TF_CTF)` |  |  |
| `GX_CTF_A8` | `(0x7\|_GX_TF_CTF)` | For copying 8 bits from alpha |  |
| `GX_CTF_R8` | `(0x8\|_GX_TF_CTF)` | For copying 8 bits from red |  |
| `GX_CTF_G8` | `(0x9\|_GX_TF_CTF)` | For copying 8 bits from green |  |
| `GX_CTF_B8` | `(0xA\|_GX_TF_CTF)` | For copying 8 bits from blue |  |
| `GX_CTF_RG8` | `(0xB\|_GX_TF_CTF)` | For copying 8 bits from red, 8 bits from green |  |
| `GX_CTF_GB8` | `(0xC\|_GX_TF_CTF)` | For copying 8 bits from green, 8 bits from blue |  |
| `GX_CTF_Z4` | `(0x0\|_GX_TF_ZTF\|_GX_TF_CTF)` | For copying 4 upper bits from Z |  |
| `GX_CTF_Z8M` | `(0x9\|_GX_TF_ZTF\|_GX_TF_CTF)` | For copying the middle 8 bits of Z |  |
| `GX_CTF_Z8L` | `(0xA\|_GX_TF_ZTF\|_GX_TF_CTF)` | For copying the lower 8 bits of Z |  |
| `GX_CTF_Z16L` | `(0xC\|_GX_TF_ZTF\|_GX_TF_CTF)` | For copying the lower 16 bits of Z |  |
| `GX_TF_A8` | `GX_CTF_A8` |  |  |

### Z Texture format

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_TF_Z8` | `(0x1\|_GX_TF_ZTF)` | For texture copy, specifies upper 8 bits of Z |
| `GX_TF_Z16` | `(0x3\|_GX_TF_ZTF)` | For texture copy, specifies upper 16 bits of Z |
| `GX_TF_Z24X8` | `(0x6\|_GX_TF_ZTF)` | For texture copy, copies 24 Z bits and 0xFF |

### Z Texture operator

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_ZT_DISABLE` | `0` |  |
| `GX_ZT_ADD` | `1` | Add a Z texel to reference Z |
| `GX_ZT_REPLACE` | `2` | Replace reference Z with Z texel |
| `GX_MAX_ZTEXOP` | `3` |  |

### Texture coordinate generation type

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_TG_MTX3x4` | `0` | 3x4 matrix multiply on the input attribute and generate S,T,Q coordinates; S,T are then divided by Q to produce the actual 2D texture coordinates. |
| `GX_TG_MTX2x4` | `1` | 2x4 matrix multiply on the input attribute and generate S,T texture coordinates. |
| `GX_TG_BUMP0` | `2` | Use light 0 in the bump map calculation. |
| `GX_TG_BUMP1` | `3` | Use light 1 in the bump map calculation. |
| `GX_TG_BUMP2` | `4` | Use light 2 in the bump map calculation. |
| `GX_TG_BUMP3` | `5` | Use light 3 in the bump map calculation. |
| `GX_TG_BUMP4` | `6` | Use light 4 in the bump map calculation. |
| `GX_TG_BUMP5` | `7` | Use light 5 in the bump map calculation. |
| `GX_TG_BUMP6` | `8` | Use light 6 in the bump map calculation. |
| `GX_TG_BUMP7` | `9` | Use light 7 in the bump map calculation. |
| `GX_TG_SRTG` | `10` | Coordinates generated from vertex lighting results; one of the color channel results is converted into texture coordinates. |

### Texture coordinate source

| Name | Value |
| --- | --- |
| `GX_TG_POS` | `0` |
| `GX_TG_NRM` | `1` |
| `GX_TG_BINRM` | `2` |
| `GX_TG_TANGENT` | `3` |
| `GX_TG_TEX0` | `4` |
| `GX_TG_TEX1` | `5` |
| `GX_TG_TEX2` | `6` |
| `GX_TG_TEX3` | `7` |
| `GX_TG_TEX4` | `8` |
| `GX_TG_TEX5` | `9` |
| `GX_TG_TEX6` | `10` |
| `GX_TG_TEX7` | `11` |
| `GX_TG_TEXCOORD0` | `12` |
| `GX_TG_TEXCOORD1` | `13` |
| `GX_TG_TEXCOORD2` | `14` |
| `GX_TG_TEXCOORD3` | `15` |
| `GX_TG_TEXCOORD4` | `16` |
| `GX_TG_TEXCOORD5` | `17` |
| `GX_TG_TEXCOORD6` | `18` |
| `GX_TG_COLOR0` | `19` |
| `GX_TG_COLOR1` | `20` |

### Compare type

| Name | Value |
| --- | --- |
| `GX_NEVER` | `0` |
| `GX_LESS` | `1` |
| `GX_EQUAL` | `2` |
| `GX_LEQUAL` | `3` |
| `GX_GREATER` | `4` |
| `GX_NEQUAL` | `5` |
| `GX_GEQUAL` | `6` |
| `GX_ALWAYS` | `7` |

### Blending type

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_BM_NONE` | `0` | Write input directly to EFB |
| `GX_BM_BLEND` | `1` | Blend using blending equation |
| `GX_BM_LOGIC` | `2` | Blend using bitwise operation |
| `GX_BM_SUBTRACT` | `3` | Input subtracts from existing pixel |
| `GX_MAX_BLENDMODE` | `4` |  |

### Blending control

Each pixel (source or destination) is multiplied by any of these controls.

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_BL_ZERO` | `0` | 0.0 |
| `GX_BL_ONE` | `1` | 1.0 |
| `GX_BL_SRCCLR` | `2` | source color |
| `GX_BL_INVSRCCLR` | `3` | 1.0 - (source color) |
| `GX_BL_SRCALPHA` | `4` | source alpha |
| `GX_BL_INVSRCALPHA` | `5` | 1.0 - (source alpha) |
| `GX_BL_DSTALPHA` | `6` | framebuffer alpha |
| `GX_BL_INVDSTALPHA` | `7` | 1.0 - (FB alpha) |
| `GX_BL_DSTCLR` | `GX_BL_SRCCLR` |  |
| `GX_BL_INVDSTCLR` | `GX_BL_INVSRCCLR` |  |

### Logical operation type

Destination (dst) acquires the value of one of these operations, given in C syntax.

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_LO_CLEAR` | `0` | 0 |
| `GX_LO_AND` | `1` | src & dst |
| `GX_LO_REVAND` | `2` | src & ~dst |
| `GX_LO_COPY` | `3` | src |
| `GX_LO_INVAND` | `4` | ~src & dst |
| `GX_LO_NOOP` | `5` | dst |
| `GX_LO_XOR` | `6` | src ^ dst |
| `GX_LO_OR` | `7` | src \| dst |
| `GX_LO_NOR` | `8` | ~(src \| dst) |
| `GX_LO_EQUIV` | `9` | ~(src ^ dst) |
| `GX_LO_INV` | `10` | ~dst |
| `GX_LO_REVOR` | `11` | src \| ~dst |
| `GX_LO_INVCOPY` | `12` | ~src |
| `GX_LO_INVOR` | `13` | ~src \| dst |
| `GX_LO_NAND` | `14` | ~(src & dst) |
| `GX_LO_SET` | `15` | 1 |

### Texture offset value

Used for texturing points or lines.

| Name | Value |
| --- | --- |
| `GX_TO_ZERO` | `0` |
| `GX_TO_SIXTEENTH` | `1` |
| `GX_TO_EIGHTH` | `2` |
| `GX_TO_FOURTH` | `3` |
| `GX_TO_HALF` | `4` |
| `GX_TO_ONE` | `5` |
| `GX_MAX_TEXOFFSET` | `6` |

### TEV combiner operation

Color/Alpha combiner modes for [`GX_SetTevOp()`](gx.md#gx_settevop).

For these equations, *Cv* is the output color for the stage, *Cr* is the output color of previous stage, and *Ct* is the texture color. *Av* is the output alpha for a stage, *Ar* is the output alpha of previous stage, and *At* is the texture alpha. As a special case, rasterized color (`GX_CC_RASC`) is used as *Cr* and rasterized alpha (`GX_CA_RASA`) is used as *Ar* at the first TEV stage because there is no previous stage.

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_MODULATE` | `0` | *Cv*=*CrCt*; *Av*=*ArAt* |
| `GX_DECAL` | `1` | *Cv*=(1-*At*)*Cr* + *AtCt*; *Av*=*Ar* |
| `GX_BLEND` | `2` | *Cv=(1-Ct)Cr + Ct; Av=AtAr* |
| `GX_REPLACE` | `3` | *Cv=Ct; Ar=At* |
| `GX_PASSCLR` | `4` | *Cv=Cr; Av=Ar* |

### TEV color combiner input

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_CC_CPREV` | `0` | Use the color value from previous TEV stage |  |
| `GX_CC_APREV` | `1` | Use the alpha value from previous TEV stage |  |
| `GX_CC_C0` | `2` | Use the color value from the color/output register 0 |  |
| `GX_CC_A0` | `3` | Use the alpha value from the color/output register 0 |  |
| `GX_CC_C1` | `4` | Use the color value from the color/output register 1 |  |
| `GX_CC_A1` | `5` | Use the alpha value from the color/output register 1 |  |
| `GX_CC_C2` | `6` | Use the color value from the color/output register 2 |  |
| `GX_CC_A2` | `7` | Use the alpha value from the color/output register 2 |  |
| `GX_CC_TEXC` | `8` | Use the color value from texture |  |
| `GX_CC_TEXA` | `9` | Use the alpha value from texture |  |
| `GX_CC_RASC` | `10` | Use the color value from rasterizer |  |
| `GX_CC_RASA` | `11` | Use the alpha value from rasterizer |  |
| `GX_CC_ONE` | `12` |  |  |
| `GX_CC_HALF` | `13` |  |  |
| `GX_CC_KONST` | `14` |  |  |
| `GX_CC_ZERO` | `15` | Use to pass zero value |  |
| `GX_CC_QUARTER` | `GX_CC_KONST` |  | New |

### TEV alpha combiner input

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_CA_APREV` | `0` | Use the alpha value from previous TEV stage |  |
| `GX_CA_A0` | `1` | Use the alpha value from the color/output register 0 |  |
| `GX_CA_A1` | `2` | Use the alpha value from the color/output register 1 |  |
| `GX_CA_A2` | `3` | Use the alpha value from the color/output register 2 |  |
| `GX_CA_TEXA` | `4` | Use the alpha value from texture |  |
| `GX_CA_RASA` | `5` | Use the alpha value from rasterizer |  |
| `GX_CA_KONST` | `6` |  |  |
| `GX_CA_ZERO` | `7` | Use to pass zero value |  |
| `GX_CA_ONE` | `GX_CA_KONST` |  | New |

### TEV stage

The GameCube's Graphics Processor (GP) can use up to 16 stages to compute a texel for a particular surface. By default, each texture will use two stages, but it can be configured through various functions calls.

> [!NOTE]
> This is different from [texture map slot](#texture-map-slot) s, where textures are loaded into.

| Name | Value |
| --- | --- |
| `GX_TEVSTAGE0` | `0` |
| `GX_TEVSTAGE1` | `1` |
| `GX_TEVSTAGE2` | `2` |
| `GX_TEVSTAGE3` | `3` |
| `GX_TEVSTAGE4` | `4` |
| `GX_TEVSTAGE5` | `5` |
| `GX_TEVSTAGE6` | `6` |
| `GX_TEVSTAGE7` | `7` |
| `GX_TEVSTAGE8` | `8` |
| `GX_TEVSTAGE9` | `9` |
| `GX_TEVSTAGE10` | `10` |
| `GX_TEVSTAGE11` | `11` |
| `GX_TEVSTAGE12` | `12` |
| `GX_TEVSTAGE13` | `13` |
| `GX_TEVSTAGE14` | `14` |
| `GX_TEVSTAGE15` | `15` |
| `GX_MAX_TEVSTAGE` | `16` |

### TEV combiner operator

| Name | Value |
| --- | --- |
| `GX_TEV_ADD` | `0` |
| `GX_TEV_SUB` | `1` |
| `GX_TEV_COMP_R8_GT` | `8` |
| `GX_TEV_COMP_R8_EQ` | `9` |
| `GX_TEV_COMP_GR16_GT` | `10` |
| `GX_TEV_COMP_GR16_EQ` | `11` |
| `GX_TEV_COMP_BGR24_GT` | `12` |
| `GX_TEV_COMP_BGR24_EQ` | `13` |
| `GX_TEV_COMP_RGB8_GT` | `14` |
| `GX_TEV_COMP_RGB8_EQ` | `15` |
| `GX_TEV_COMP_A8_GT` | `GX_TEV_COMP_RGB8_GT` |
| `GX_TEV_COMP_A8_EQ` | `GX_TEV_COMP_RGB8_EQ` |

### TEV bias value

| Name | Value |
| --- | --- |
| `GX_TB_ZERO` | `0` |
| `GX_TB_ADDHALF` | `1` |
| `GX_TB_SUBHALF` | `2` |
| `GX_MAX_TEVBIAS` | `3` |

### TEV clamping mode

> [!NOTE]
> These modes are used for a function which is not implementable on production (i.e. retail) GameCube hardware.

| Name | Value |
| --- | --- |
| `GX_TC_LINEAR` | `0` |
| `GX_TC_GE` | `1` |
| `GX_TC_EQ` | `2` |
| `GX_TC_LE` | `3` |
| `GX_MAX_TEVCLAMPMODE` | `4` |

### TEV scale value

| Name | Value |
| --- | --- |
| `GX_CS_SCALE_1` | `0` |
| `GX_CS_SCALE_2` | `1` |
| `GX_CS_SCALE_4` | `2` |
| `GX_CS_DIVIDE_2` | `3` |
| `GX_MAX_TEVSCALE` | `4` |

### TEV color/output register

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_TEVPREV` | `0` | Default register for passing results from one stage to another. |
| `GX_TEVREG0` | `1` |  |
| `GX_TEVREG1` | `2` |  |
| `GX_TEVREG2` | `3` |  |
| `GX_MAX_TEVREG` | `4` |  |

### Backface culling mode

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_CULL_NONE` | `0` | Do not cull any primitives. |
| `GX_CULL_FRONT` | `1` | Cull front-facing primitives. |
| `GX_CULL_BACK` | `2` | Cull back-facing primitives. |
| `GX_CULL_ALL` | `3` | Cull all primitives. |

### texture map slot

Texture map slots to hold textures in.

The GameCube's Graphics Processor (GP) can apply up to eight textures to a single surface. Those textures are assigned one of these slots. Various operations used on or with a particular texture will also take one of these items, including operations regarding texture coordinate generation (although not necessarily on the same slot).

> [!NOTE]
> This is different from [TEV stage](#tev-stage) s, which are the actual quanta for work with textures.

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_TEXMAP0` | `0` | Texture map slot 0 |
| `GX_TEXMAP1` | `1` | Texture map slot 1 |
| `GX_TEXMAP2` | `2` | Texture map slot 2 |
| `GX_TEXMAP3` | `3` | Texture map slot 3 |
| `GX_TEXMAP4` | `4` | Texture map slot 4 |
| `GX_TEXMAP5` | `5` | Texture map slot 5 |
| `GX_TEXMAP6` | `6` | Texture map slot 6 |
| `GX_TEXMAP7` | `7` | Texture map slot 7 |
| `GX_MAX_TEXMAP` | `8` |  |
| `GX_TEXMAP_NULL` | `0xff` | No texmap |
| `GX_TEXMAP_DISABLE` | `0x100` | Disable texmap lookup for this texmap slot (use bitwise OR with a texture map slot). |
| `GX_TEXMAPNULL` | `GX_TEXMAP_NULL` |  |

### Alpha combine control

| Name | Value |
| --- | --- |
| `GX_AOP_AND` | `0` |
| `GX_AOP_OR` | `1` |
| `GX_AOP_XOR` | `2` |
| `GX_AOP_XNOR` | `3` |
| `GX_MAX_ALPHAOP` | `4` |

### TEV constant color register

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_KCOLOR0` | `0` | Constant register 0 |  |
| `GX_KCOLOR1` | `1` | Constant register 1 |  |
| `GX_KCOLOR2` | `2` | Constant register 2 |  |
| `GX_KCOLOR3` | `3` | Constant register 3 |  |
| `GX_MAX_KCOLOR` | `4` |  | New |
| `GX_KCOLOR_MAX` | `GX_MAX_KCOLOR` |  | Was `4` |

### TEV constant color selection

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_TEV_KCSEL_8_8` | `0x00` | constant 1.0 | New |
| `GX_TEV_KCSEL_7_8` | `0x01` | constant 7/8 |  |
| `GX_TEV_KCSEL_6_8` | `0x02` | constant 3/4 | New |
| `GX_TEV_KCSEL_5_8` | `0x03` | constant 5/8 |  |
| `GX_TEV_KCSEL_4_8` | `0x04` | constant 1/2 | New |
| `GX_TEV_KCSEL_3_8` | `0x05` | constant 3/8 |  |
| `GX_TEV_KCSEL_2_8` | `0x06` | constant 1/4 | New |
| `GX_TEV_KCSEL_1_8` | `0x07` | constant 1/8 |  |
| `GX_TEV_KCSEL_1` | `GX_TEV_KCSEL_8_8` |  | Was `0x00` |
| `GX_TEV_KCSEL_3_4` | `GX_TEV_KCSEL_6_8` |  | Was `0x02` |
| `GX_TEV_KCSEL_1_2` | `GX_TEV_KCSEL_4_8` |  | Was `0x04` |
| `GX_TEV_KCSEL_1_4` | `GX_TEV_KCSEL_2_8` |  | Was `0x06` |
| `GX_TEV_KCSEL_K0` | `0x0C` | K0\[RGB\] register |  |
| `GX_TEV_KCSEL_K1` | `0x0D` | K1\[RGB\] register |  |
| `GX_TEV_KCSEL_K2` | `0x0E` | K2\[RGB\] register |  |
| `GX_TEV_KCSEL_K3` | `0x0F` | K3\[RGB\] register |  |
| `GX_TEV_KCSEL_K0_R` | `0x10` | K0\[RRR\] register |  |
| `GX_TEV_KCSEL_K1_R` | `0x11` | K1\[RRR\] register |  |
| `GX_TEV_KCSEL_K2_R` | `0x12` | K2\[RRR\] register |  |
| `GX_TEV_KCSEL_K3_R` | `0x13` | K3\[RRR\] register |  |
| `GX_TEV_KCSEL_K0_G` | `0x14` | K0\[GGG\] register |  |
| `GX_TEV_KCSEL_K1_G` | `0x15` | K1\[GGG\] register |  |
| `GX_TEV_KCSEL_K2_G` | `0x16` | K2\[GGG\] register |  |
| `GX_TEV_KCSEL_K3_G` | `0x17` | K3\[GGG\] register |  |
| `GX_TEV_KCSEL_K0_B` | `0x18` | K0\[BBB\] register |  |
| `GX_TEV_KCSEL_K1_B` | `0x19` | K1\[BBB\] register |  |
| `GX_TEV_KCSEL_K2_B` | `0x1A` | K2\[BBB\] register |  |
| `GX_TEV_KCSEL_K3_B` | `0x1B` | K3\[RBB\] register |  |
| `GX_TEV_KCSEL_K0_A` | `0x1C` | K0\[AAA\] register |  |
| `GX_TEV_KCSEL_K1_A` | `0x1D` | K1\[AAA\] register |  |
| `GX_TEV_KCSEL_K2_A` | `0x1E` | K2\[AAA\] register |  |
| `GX_TEV_KCSEL_K3_A` | `0x1F` | K3\[AAA\] register |  |

### TEV constant alpha selection

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_TEV_KASEL_8_8` | `0x00` | constant 1.0 | New |
| `GX_TEV_KASEL_7_8` | `0x01` | constant 7/8 |  |
| `GX_TEV_KASEL_6_8` | `0x02` | constant 3/4 | New |
| `GX_TEV_KASEL_5_8` | `0x03` | constant 5/8 |  |
| `GX_TEV_KASEL_4_8` | `0x04` | constant 1/2 | New |
| `GX_TEV_KASEL_3_8` | `0x05` | constant 3/8 |  |
| `GX_TEV_KASEL_2_8` | `0x06` | constant 1/4 | New |
| `GX_TEV_KASEL_1_8` | `0x07` | constant 1/8 |  |
| `GX_TEV_KASEL_1` | `GX_TEV_KASEL_8_8` |  | Was `0x00` |
| `GX_TEV_KASEL_3_4` | `GX_TEV_KASEL_6_8` |  | Was `0x02` |
| `GX_TEV_KASEL_1_2` | `GX_TEV_KASEL_4_8` |  | Was `0x04` |
| `GX_TEV_KASEL_1_4` | `GX_TEV_KASEL_2_8` |  | Was `0x06` |
| `GX_TEV_KASEL_K0_R` | `0x10` | K0\[R\] register |  |
| `GX_TEV_KASEL_K1_R` | `0x11` | K1\[R\] register |  |
| `GX_TEV_KASEL_K2_R` | `0x12` | K2\[R\] register |  |
| `GX_TEV_KASEL_K3_R` | `0x13` | K3\[R\] register |  |
| `GX_TEV_KASEL_K0_G` | `0x14` | K0\[G\] register |  |
| `GX_TEV_KASEL_K1_G` | `0x15` | K1\[G\] register |  |
| `GX_TEV_KASEL_K2_G` | `0x16` | K2\[G\] register |  |
| `GX_TEV_KASEL_K3_G` | `0x17` | K3\[G\] register |  |
| `GX_TEV_KASEL_K0_B` | `0x18` | K0\[B\] register |  |
| `GX_TEV_KASEL_K1_B` | `0x19` | K1\[B\] register |  |
| `GX_TEV_KASEL_K2_B` | `0x1A` | K2\[B\] register |  |
| `GX_TEV_KASEL_K3_B` | `0x1B` | K3\[B\] register |  |
| `GX_TEV_KASEL_K0_A` | `0x1C` | K0\[A\] register |  |
| `GX_TEV_KASEL_K1_A` | `0x1D` | K1\[A\] register |  |
| `GX_TEV_KASEL_K2_A` | `0x1E` | K2\[A\] register |  |
| `GX_TEV_KASEL_K3_A` | `0x1F` | K3\[A\] register |  |

### TEV color swap table entry

| Name | Value |
| --- | --- |
| `GX_TEV_SWAP0` | `0` |
| `GX_TEV_SWAP1` | `1` |
| `GX_TEV_SWAP2` | `2` |
| `GX_TEV_SWAP3` | `3` |
| `GX_MAX_TEVSWAP` | `4` |

### Indirect texture stage

| Name | Value |
| --- | --- |
| `GX_INDTEXSTAGE0` | `0` |
| `GX_INDTEXSTAGE1` | `1` |
| `GX_INDTEXSTAGE2` | `2` |
| `GX_INDTEXSTAGE3` | `3` |
| `GX_MAX_INDTEXSTAGE` | `4` |

### Indirect texture format

Bits for the indirect offsets are extracted from the high end of each component byte. Bits for the bump alpha are extraced off the low end of the byte. For `GX_ITF_8`, the byte is duplicated for the offset and the bump alpha.

| Name | Value |
| --- | --- |
| `GX_ITF_8` | `0` |
| `GX_ITF_5` | `1` |
| `GX_ITF_4` | `2` |
| `GX_ITF_3` | `3` |
| `GX_MAX_ITFORMAT` | `4` |

### Indirect texture bias select

Indicates which components of the indirect offset should receive a bias value.

The bias is fixed at -128 for `GX_ITF_8` and +1 for the other formats. The bias happens prior to the indirect matrix multiply.

| Name | Value |
| --- | --- |
| `GX_ITB_NONE` | `0` |
| `GX_ITB_S` | `1` |
| `GX_ITB_T` | `2` |
| `GX_ITB_ST` | `3` |
| `GX_ITB_U` | `4` |
| `GX_ITB_SU` | `5` |
| `GX_ITB_TU` | `6` |
| `GX_ITB_STU` | `7` |
| `GX_MAX_ITBIAS` | `8` |

### Indirect texture matrix

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_ITM_OFF` | `0` | Specifies a matrix of all zeroes. |
| `GX_ITM_0` | `1` | Specifies indirect matrix 0, indirect scale 0. |
| `GX_ITM_1` | `2` | Specifies indirect matrix 1, indirect scale 1. |
| `GX_ITM_2` | `3` | Specifies indirect matrix 2, indirect scale 2. |
| `GX_ITM_S0` | `5` | Specifies dynamic S-type matrix, indirect scale 0. |
| `GX_ITM_S1` | `6` | Specifies dynamic S-type matrix, indirect scale 1. |
| `GX_ITM_S2` | `7` | Specifies dynamic S-type matrix, indirect scale 2. |
| `GX_ITM_T0` | `9` | Specifies dynamic T-type matrix, indirect scale 0. |
| `GX_ITM_T1` | `10` | Specifies dynamic T-type matrix, indirect scale 1. |
| `GX_ITM_T2` | `11` | Specifies dynamic T-type matrix, indirect scale 2. |

### Indirect texture wrap value

Indicates whether the regular texture coordinate should be wrapped before being added to the offset.

`GX_ITW_OFF` specifies no wrapping. `GX_ITW_0` will zero out the regular texture coordinate.

| Name | Value |
| --- | --- |
| `GX_ITW_OFF` | `0` |
| `GX_ITW_256` | `1` |
| `GX_ITW_128` | `2` |
| `GX_ITW_64` | `3` |
| `GX_ITW_32` | `4` |
| `GX_ITW_16` | `5` |
| `GX_ITW_0` | `6` |
| `GX_MAX_ITWRAP` | `7` |

### Indirect texture bump alpha select

Indicates which offset component should provide the "bump" alpha output for the given TEV stage.

> [!NOTE]
> Bump alpha is not available for TEV stage 0.

| Name | Value |
| --- | --- |
| `GX_ITBA_OFF` | `0` |
| `GX_ITBA_S` | `1` |
| `GX_ITBA_T` | `2` |
| `GX_ITBA_U` | `3` |
| `GX_MAX_ITBALPHA` | `4` |

### Indirect texture scale

Specifies an additional scale value that may be applied to the texcoord used for an indirect initial lookup (not a TEV stage regular lookup).

The scale value is a fraction; thus `GX_ITS_32` means to divide the texture coordinate values by 32.

| Name | Value |
| --- | --- |
| `GX_ITS_1` | `0` |
| `GX_ITS_2` | `1` |
| `GX_ITS_4` | `2` |
| `GX_ITS_8` | `3` |
| `GX_ITS_16` | `4` |
| `GX_ITS_32` | `5` |
| `GX_ITS_64` | `6` |
| `GX_ITS_128` | `7` |
| `GX_ITS_256` | `8` |
| `GX_MAX_ITSCALE` | `9` |

### Fog equation control

| Name | Value |
| --- | --- |
| `GX_FOG_NONE` | `0` |
| `GX_FOG_PERSP_LIN` | `2` |
| `GX_FOG_PERSP_EXP` | `4` |
| `GX_FOG_PERSP_EXP2` | `5` |
| `GX_FOG_PERSP_REVEXP` | `6` |
| `GX_FOG_PERSP_REVEXP2` | `7` |
| `GX_FOG_ORTHO_LIN` | `10` |
| `GX_FOG_ORTHO_EXP` | `12` |
| `GX_FOG_ORTHO_EXP2` | `13` |
| `GX_FOG_ORTHO_REVEXP` | `14` |
| `GX_FOG_ORTHO_REVEXP2` | `15` |
| `GX_FOG_LIN` | `GX_FOG_PERSP_LIN` |
| `GX_FOG_EXP` | `GX_FOG_PERSP_EXP` |
| `GX_FOG_EXP2` | `GX_FOG_PERSP_EXP2` |
| `GX_FOG_REVEXP` | `GX_FOG_PERSP_REVEXP` |
| `GX_FOG_REVEXP2` | `GX_FOG_PERSP_REVEXP2` |

### Compressed Z format

| Name | Value |
| --- | --- |
| `GX_ZC_LINEAR` | `0` |
| `GX_ZC_NEAR` | `1` |
| `GX_ZC_MID` | `2` |
| `GX_ZC_FAR` | `3` |

### XFB clamp modes

| Name | Value |
| --- | --- |
| `GX_CLAMP_NONE` | `0` |
| `GX_CLAMP_TOP` | `1` |
| `GX_CLAMP_BOTTOM` | `2` |

### Gamma values

| Name | Value |
| --- | --- |
| `GX_GM_1_0` | `0` |
| `GX_GM_1_7` | `1` |
| `GX_GM_2_2` | `2` |

### EFB copy mode

Controls whether all lines, no lines, only even lines, or only odd lines are copied from the EFB.

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_COPY_PROGRESSIVE` | `0` |  |  |
| `GX_COPY_MIPMAP` | `1` | Only for texture copies. | New |
| `GX_COPY_NONE` | `1` | Only for display copies. | New |
| `GX_COPY_INTLC_EVEN` | `2` |  |  |
| `GX_COPY_INTLC_ODD` | `3` |  |  |
| `GX_COPY_INTERLACED` | `3` | XOR with [`VIDEO_GetNextField()`](video.md#video_getnextfield). | New |

### Alpha read mode

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_READ_00` | `0` | Always read 0x00. |
| `GX_READ_FF` | `1` | Always read 0xFF. |
| `GX_READ_NONE` | `2` | Always read the real alpha value. |

### Texture cache size

Size of texture cache regions.

| Name | Value |
| --- | --- |
| `GX_TEXCACHE_32K` | `0` |
| `GX_TEXCACHE_128K` | `1` |
| `GX_TEXCACHE_512K` | `2` |
| `GX_TEXCACHE_NONE` | `3` |

### Brightness decreasing function

Type of the brightness decreasing function by distance.

| Name | Value |
| --- | --- |
| `GX_DA_OFF` | `0` |
| `GX_DA_GENTLE` | `1` |
| `GX_DA_MEDIUM` | `2` |
| `GX_DA_STEEP` | `3` |

### Spot illumination distribution function

| Name | Value |
| --- | --- |
| `GX_SP_OFF` | `0` |
| `GX_SP_FLAT` | `1` |
| `GX_SP_COS` | `2` |
| `GX_SP_COS2` | `3` |
| `GX_SP_SHARP` | `4` |
| `GX_SP_RING1` | `5` |
| `GX_SP_RING2` | `6` |

### Texture filter types

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_NEAR` | `0` | Point sampling, no mipmap |
| `GX_LINEAR` | `1` | Bilinear filtering, no mipmap |
| `GX_NEAR_MIP_NEAR` | `2` | Point sampling, discrete mipmap |
| `GX_LIN_MIP_NEAR` | `3` | Bilinear filtering, discrete mipmap |
| `GX_NEAR_MIP_LIN` | `4` | Point sampling, linear mipmap |
| `GX_LIN_MIP_LIN` | `5` | Trilinear filtering |

### Maximum anisotropy filter control

| Name | Value |
| --- | --- |
| `GX_ANISO_1` | `0` |
| `GX_ANISO_2` | `1` |
| `GX_ANISO_4` | `2` |
| `GX_MAX_ANISOTROPY` | `3` |

### Vertex cache performance counter

| Name | Value |
| --- | --- |
| `GX_VC_POS` | `0` |
| `GX_VC_NRM` | `1` |
| `GX_VC_CLR0` | `2` |
| `GX_VC_CLR1` | `3` |
| `GX_VC_TEX0` | `4` |
| `GX_VC_TEX1` | `5` |
| `GX_VC_TEX2` | `6` |
| `GX_VC_TEX3` | `7` |
| `GX_VC_TEX4` | `8` |
| `GX_VC_TEX5` | `9` |
| `GX_VC_TEX6` | `10` |
| `GX_VC_TEX7` | `11` |
| `GX_VC_ALL` | `15` |

### Performance counter 0 metric

Performance counter 0 is used to measure attributes dealing with geometry and primitives, such as triangle counts and clipping ratios.

> [!NOTE]
> `GX_PERF0_XF_*` measure how many GP cycles are spent in each stage of the XF.

> [!NOTE]
> The triangle metrics (`GX_PERF0_TRIANGLES_*`) allow counting triangles under specific conditions or with specific attributes.

> [!NOTE]
> `GX_PERF0_TRIANGLES_*TEX` count triangles based on the number of texture coordinates supplied; `GX_PERF0_TRIANGLES_*CLR` count triangles based on the number of colors supplied.

> [!NOTE]
> The quad metrics allow you to count the number of quads (2x2 pixels) the GP processes. The term *coverage* is used to indicate how many pixels in the quad are actually part of the triangle being rasterized. For example, a coverage of 4 means all pixels in the quad intersect the triangle. A coverage of 1 indicates that only 1 pixel in the quad intersected the triangle.

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_PERF0_VERTICES` | `0` | Number of vertices processed by the GP. |
| `GX_PERF0_CLIP_VTX` | `1` | Number of vertices that were clipped by the GP. |
| `GX_PERF0_CLIP_CLKS` | `2` | Number of GP clocks spent clipping. |
| `GX_PERF0_XF_WAIT_IN` | `3` | Number of cycles the XF is waiting on input. If the XF is waiting a large percentage of the total time, it may indicate that the CPU is not supplying data fast enough to keep the GP busy. |
| `GX_PERF0_XF_WAIT_OUT` | `4` | Number of cycles the XF waits to send its output to the rest of the GP pipeline. If the XF cannot output, it may indicate that the GP is currently fill-rate limited. |
| `GX_PERF0_XF_XFRM_CLKS` | `5` | Number of cycles the transform engine is busy. |
| `GX_PERF0_XF_LIT_CLKS` | `6` | Number of cycles the lighting engine is busy. |
| `GX_PERF0_XF_BOT_CLKS` | `7` | Number of cycles the bottom of the pipe (result combiner) is busy. |
| `GX_PERF0_XF_REGLD_CLKS` | `8` | Number of cycles are spent loading XF state registers. |
| `GX_PERF0_XF_REGRD_CLKS` | `9` | Number of cycles the XF reads the state registers. |
| `GX_PERF0_CLIP_RATIO` | `10` |  |
| `GX_PERF0_TRIANGLES` | `11` | Number of triangles. |
| `GX_PERF0_TRIANGLES_CULLED` | `12` | Number of triangles that *failed* the front-face/back-face culling test. |
| `GX_PERF0_TRIANGLES_PASSED` | `13` | Number of triangles that *passed* the front-face/back-face culling test. |
| `GX_PERF0_TRIANGLES_SCISSORED` | `14` | Number of triangles that are scissored. |
| `GX_PERF0_TRIANGLES_0TEX` | `15` |  |
| `GX_PERF0_TRIANGLES_1TEX` | `16` |  |
| `GX_PERF0_TRIANGLES_2TEX` | `17` |  |
| `GX_PERF0_TRIANGLES_3TEX` | `18` |  |
| `GX_PERF0_TRIANGLES_4TEX` | `19` |  |
| `GX_PERF0_TRIANGLES_5TEX` | `20` |  |
| `GX_PERF0_TRIANGLES_6TEX` | `21` |  |
| `GX_PERF0_TRIANGLES_7TEX` | `22` |  |
| `GX_PERF0_TRIANGLES_8TEX` | `23` |  |
| `GX_PERF0_TRIANGLES_0CLR` | `24` |  |
| `GX_PERF0_TRIANGLES_1CLR` | `25` |  |
| `GX_PERF0_TRIANGLES_2CLR` | `26` |  |
| `GX_PERF0_QUAD_0CVG` | `27` | Number of quads having zero coverage. |
| `GX_PERF0_QUAD_NON0CVG` | `28` | Number of quads having coverage greater than zero. |
| `GX_PERF0_QUAD_1CVG` | `29` | Number of quads with 1 pixel coverage. |
| `GX_PERF0_QUAD_2CVG` | `30` | Number of quads with 2 pixel coverage. |
| `GX_PERF0_QUAD_3CVG` | `31` | Number of quads with 3 pixel coverage. |
| `GX_PERF0_QUAD_4CVG` | `32` | Number of quads with 4 pixel coverage. |
| `GX_PERF0_AVG_QUAD_CNT` | `33` | Average quad count; average based on what is unknown |
| `GX_PERF0_CLOCKS` | `34` | Number of GP clocks that have elapsed since the previous call to GX_ReadGP0Metric(). |
| `GX_PERF0_NONE` | `35` | Disables performance measurement for perf0 and resets the counter. |

### Performance counter 1 metric

Performance counter 1 is used for measuring texturing and caching performance as well as FIFO performance.

> [!NOTE]
> `GX_PERF1_TC_*` can be used to compute the texture cache (TC) miss rate. The `TC_CHECK*` parameters count how many texture cache lines are accessed for each pixel. In the worst case, for a mipmap, up to 8 cache lines may be accessed to produce one textured pixel. `GX_PERF1_TC_MISS` counts how many of those accesses missed the texture cache. To compute the miss rate, divide `GX_PERF1_TC_MISS` by the sum of all four `GX_PERF1_TC_CHECK*` values.

> [!NOTE]
> `GX_PERF1_VC_*` count different vertex cache stall conditions.

| Name | Value | Meaning |
| --- | --- | --- |
| `GX_PERF1_TEXELS` | `0` | Number of texels processed by the GP. |
| `GX_PERF1_TX_IDLE` | `1` | Number of clocks that the texture unit (TX) is idle. |
| `GX_PERF1_TX_REGS` | `2` | Number of GP clocks spent writing to state registers in the TX unit. |
| `GX_PERF1_TX_MEMSTALL` | `3` | Number of GP clocks the TX unit is stalled waiting for main memory. |
| `GX_PERF1_TC_CHECK1_2` | `4` |  |
| `GX_PERF1_TC_CHECK3_4` | `5` |  |
| `GX_PERF1_TC_CHECK5_6` | `6` |  |
| `GX_PERF1_TC_CHECK7_8` | `7` |  |
| `GX_PERF1_TC_MISS` | `8` | Number of texture cache misses in total? |
| `GX_PERF1_VC_ELEMQ_FULL` | `9` |  |
| `GX_PERF1_VC_MISSQ_FULL` | `10` |  |
| `GX_PERF1_VC_MEMREQ_FULL` | `11` |  |
| `GX_PERF1_VC_STATUS7` | `12` |  |
| `GX_PERF1_VC_MISSREP_FULL` | `13` |  |
| `GX_PERF1_VC_STREAMBUF_LOW` | `14` |  |
| `GX_PERF1_VC_ALL_STALLS` | `15` |  |
| `GX_PERF1_VERTICES` | `16` | Number of vertices processed by the GP. |
| `GX_PERF1_FIFO_REQ` | `17` | Number of lines (32B) read from the GP FIFO. |
| `GX_PERF1_CALL_REQ` | `18` | Number of lines (32B) read from called display lists. |
| `GX_PERF1_VC_MISS_REQ` | `19` | Number vertex cache miss request. Each miss requests a 32B transfer from main memory. |
| `GX_PERF1_CP_ALL_REQ` | `20` | Counts all requests (32B/request) from the GP Command Processor (CP). It should be equal to the sum of counts returned by `GX_PERF1_FIFO_REQ`, `GX_PERF1_CALL_REQ`, and `GX_PERF1_VC_MISS_REQ`. |
| `GX_PERF1_CLOCKS` | `21` | Number of GP clocks that have elapsed since the last call to GX_ReadGP1Metric(). |
| `GX_PERF1_NONE` | `22` | Disables performance measurement for perf1 and resets the counter. |

### TLUT name

Name of Texture Look-Up Table (TLUT) in texture memory.

Each table `GX_TLUT0`-`GX_TLUT15` contains 256 entries,16b per entry. `GX_BIGTLUT0`-`3` contains 1024 entries, 16b per entry. Used for configuring texture memory in [`GX_Init()`](gx.md#gx_init).

| Name | Value |
| --- | --- |
| `GX_TLUT0` | `0` |
| `GX_TLUT1` | `1` |
| `GX_TLUT2` | `2` |
| `GX_TLUT3` | `3` |
| `GX_TLUT4` | `4` |
| `GX_TLUT5` | `5` |
| `GX_TLUT6` | `6` |
| `GX_TLUT7` | `7` |
| `GX_TLUT8` | `8` |
| `GX_TLUT9` | `9` |
| `GX_TLUT10` | `10` |
| `GX_TLUT11` | `11` |
| `GX_TLUT12` | `12` |
| `GX_TLUT13` | `13` |
| `GX_TLUT14` | `14` |
| `GX_TLUT15` | `15` |
| `GX_BIGTLUT0` | `16` |
| `GX_BIGTLUT1` | `17` |
| `GX_BIGTLUT2` | `18` |
| `GX_BIGTLUT3` | `19` |

### Other constants

| Name | Value | Meaning | Compared |
| --- | --- | --- | --- |
| `GX_FALSE` | `0` |  |  |
| `GX_TRUE` | `1` |  |  |
| `GX_DISABLE` | `0` |  |  |
| `GX_ENABLE` | `1` |  |  |
| `GX_FIFO_MINSIZE` | `(64*1024)` | Smallest usable graphics FIFO size. |  |
| `GX_FIFO_HIWATERMARK` | `(16*1024)` | Default hi watermark for FIFO buffer control. |  |
| `GX_FIFO_OBJSIZE` | `128` |  |  |
| `GX_PERSPECTIVE` | `0` |  |  |
| `GX_ORTHOGRAPHIC` | `1` |  |  |
| `GX_MT_NULL` | `0` |  |  |
| `GX_MT_XF_FLUSH` | `1` |  |  |
| `GX_MT_DL_SAVE_CTX` | `2` |  |  |
| `GX_XF_FLUSH_NONE` | `0` |  |  |
| `GX_XF_FLUSH_SAFE` | `1` |  |  |
| `GX_SRC_REG` | `0` |  |  |
| `GX_SRC_VTX` | `1` |  |  |
| `_GX_TF_ZTF` | `0x10` |  |  |
| `_GX_TF_CTF` | `0x20` |  |  |
| `GX_TLUT_16` | `1` |  |  |
| `GX_TLUT_32` | `2` |  |  |
| `GX_TLUT_64` | `4` |  |  |
| `GX_TLUT_128` | `8` |  |  |
| `GX_TLUT_256` | `16` |  |  |
| `GX_TLUT_512` | `32` |  |  |
| `GX_TLUT_1K` | `64` |  |  |
| `GX_TLUT_2K` | `128` |  |  |
| `GX_TLUT_4K` | `256` |  |  |
| `GX_TLUT_8K` | `512` |  |  |
| `GX_TLUT_16K` | `1024` |  |  |
| `GX_CLAMP` | `0` |  |  |
| `GX_REPEAT` | `1` |  |  |
| `GX_MIRROR` | `2` |  |  |
| `GX_MAX_TEXWRAPMODE` | `3` |  | New |
| `GX_MAXTEXWRAPMODE` | `GX_MAX_TEXWRAPMODE` |  | Was `3` |
| `GX_CH_RED` | `0` |  |  |
| `GX_CH_GREEN` | `1` |  |  |
| `GX_CH_BLUE` | `2` |  |  |
| `GX_CH_ALPHA` | `3` |  |  |
| `GX_PF_RGB8_Z24` | `0` |  |  |
| `GX_PF_RGBA6_Z24` | `1` |  |  |
| `GX_PF_RGB565_Z16` | `2` |  |  |
| `GX_PF_Z24` | `3` |  |  |
| `GX_PF_Y8` | `4` |  |  |
| `GX_PF_U8` | `5` |  |  |
| `GX_PF_V8` | `6` |  |  |
| `GX_PF_YUV420` | `7` |  |  |
| `GX_MAX_VTXDESC` | `GX_VA_MAX_ATTR` |  | Was `GX_VA_MAXATTR` |
| `GX_MAX_VTXDESC_LISTSIZE` | `(GX_MAX_VTXDESC+1)` |  | Was `(GX_VA_MAXATTR+1)` |
| `GX_MAX_VTXATTRFMT` | `GX_VA_MAX_ATTR` |  | Was `GX_VA_MAXATTR` |
| `GX_MAX_VTXATTRFMT_LISTSIZE` | `(GX_MAX_VTXATTRFMT+1)` |  | Was `(GX_VA_MAXATTR+1)` |
| `GX_MAX_Z24` | `0x00ffffff` |  |  |
