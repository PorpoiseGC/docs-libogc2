<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# ogc/gu.h

`#include <ogc/gu.h>`

GU/Matrix subsystem.

The GU/Matrix subsystem is used for many matrix- , vector- and quaternion-related operations.

The matrix functions are coupled tightly with GX (GX will take [`Mtx`](#mtx) for many of its own matrix-related functions, for example). This library supports 3x3, 3x4, 4x3 and 4x4 matrices.

This library has functions for manipulating vectors as well; some of its functions are for transforming matrices using vectors.

It also includes functions for using and converting between quaternions. Although quaternions are not used natively in libogc, they work well with rotation functions as they aren't susceptible to "gimbal lock". You can use the appropriate functions to freely convert between quaternions and matrices.

> [!NOTE]
> Many of the functions come in two flavors: C and "paired single". Both perform the same exact operations, but with a key difference: the C versions are written in pure C and are slightly more accurate, while the PS versions are hand-written assembly routines utilizing the Gekko's "paired-single" extension, which is much faster for almost every operation but slightly less accurate. When building for the GameCube or Wii (which is probably always), the library is configured to automatically use the paired-single tuned versions, as the speed difference is worth the accuracy hit. If you want to use the C routine and take the performance hit instead, prefix the function with "c\_". You are not limited to using only one or the other collection; you can use both in your code if you wish.

> [!WARNING]
> Some functions (notably [`guFrustum()`](#gufrustum) and related) take a 4x4 matrix, while the rest work only on 4x3 matrices. Make sure you are passing the correct matrix type to each function, as passing the wrong one can create subtle bugs.

**Compared with libogc:** 18 new, 10 changed, 2 [no longer there](#not-in-libogc2).

## Functions

### guFrustum

```c
void guFrustum(Mtx44 mt, f32 t, f32 b, f32 l, f32 r, f32 n, f32 f);
```

Sets a 4x4 perspective projection matrix from viewing volume dimensions.

This matrix is used by the GX API to transform points to screen space.

For normal perspective projection, the axis of projection is the -z axis, so *t* = positive, *b* = -*t*, *r* = positive, *l* = -*r*. *n* and *f* must both be given as positive distances.

> [!NOTE]
> *m* negates a point's 'z' values, so pre-transformed points should have negative 'z' values in eye space in order to be visible after projection.

| Parameter | Meaning |
| --- | --- |
| `mt` | *Written to.* New projection matrix. |
| `t` | Top edge of view volume at the near clipping plane. |
| `b` | Bottom edge of view volume at the near clipping plane. |
| `l` | Left edge of view volume at the near clipping plane. |
| `r` | Right edge of view volume at the near clipping plane. |
| `n` | Positive distance to the near clipping plane. |
| `f` | Positive distance to the far clipping plane. |

### guPerspective

```c
void guPerspective(Mtx44 mt, f32 fovy, f32 aspect, f32 n, f32 f);
```

Sets a 4x4 perspective projection matrix from field of view and aspect ratio parameters.

This matrix is used by the GX API to transform points to screen space.

This function generates a projection matrix equivalent to that created by [`guFrustum()`](#gufrustum) with the axis of projection centered around Z. It is included to provide an alternative method of specifying view volume dimensions.

The field of view (*fovy*) is the total field of view in degrees in the Y-Z plane. *aspect* is the ratio (width/height) of the view window in screen space. *n* and *f* must both be given as positive distances.

> [!NOTE]
> *m* negates a point's 'z' values, so pre-transformed points should have negative 'z' values in eye space in order to be visible after projection.

| Parameter | Meaning |
| --- | --- |
| `mt` | *Written to.* New perspective projection matrix. |
| `fovy` | Total field of view in the Y-Z plane measured in degrees. |
| `aspect` | View window aspect ratio (width/height) |
| `n` | Positive distance to near clipping plane. |
| `f` | Positive distance to far clipping plane. |

### guOrtho

```c
void guOrtho(Mtx44 mt, f32 t, f32 b, f32 l, f32 r, f32 n, f32 f);
```

Sets a 4x4 matrix for orthographic projection.

This matrix is used by the GX API to transform points from eye space to screen space.

For normal parallel projections, the axis of projection is the -z axis, so *t* = positive, *b* = -*t*, *r* = positive, *l* = -*r*. *n* and *f* must both be given as positive distances.

> [!NOTE]
> *m* negates *a* point's 'z' values, so pre-transformed points should have negative 'z' values in eye space in order to be visible after projection.

| Parameter | Meaning |
| --- | --- |
| `mt` | *Written to.* New parallel projection matrix. |
| `t` | Top edge of view volume. |
| `b` | Bottom edge of view volume. |
| `l` | Left edge of view volume. |
| `r` | Right edge of view volume. |
| `n` | Positive distance to the near clipping plane. |
| `f` | Positive distance to the far clipping plane. |

### guLightPerspective

```c
void guLightPerspective(Mtx mt, f32 fovY, f32 aspect, f32 scaleS, f32 scaleT, f32 transS, f32 transT);
```

Sets a 3x4 perspective projection matrix from field of view and aspect ratio parameters, two scale values, and two translation values.

This matrix is used to project points into texture space and yield texture coordinates.

This function generates a projection matrix, equivalent to that created by [`guLightFrustum()`](#gulightfrustum), with the axis of projection centered around Z. This function is included to provide an alternative method of specifying texture projection volume dimensions.

The field of view (*fovy*) is the total field of view in degrees in the YZ plane. *aspect* is the ratio (width / height) of the view window in screen space.

Standard projection yields values ranging from -1.0 to 1.0 in both dimensions of the front clipping plane. Since texture coordinates should usually be within the range of 0.0 to 1.0, we have added a scale and translation value for both S and T. The most common way to use these values is to set all of them to 0.5 (so that points in the range of -1.0 to 1.0 are first scaled by 0.5) to be in the range of -0.5 to 0.5. Then they are translated by 0.5 to be in the range of 0.0 to 1.0. Other values can be used for translation and scale to yield different effects.

| Parameter | Meaning |
| --- | --- |
| `mt` | *Written to.* New projection matrix. |
| `fovy` | Total field of view in the YZ plane measured in degrees. |
| `aspect` | View window aspect ratio (width / height) |
| `scaleS` | Scale in the S direction for projected coordinates (usually 0.5). |
| `scaleT` | Scale in the T direction for projected coordinates (usually 0.5). |
| `transS` | Translate in the S direction for projected coordinates (usually 0.5). |
| `transT` | Translate in the T direction for projected coordinates (usually 0.5). |

### guLightOrtho

```c
void guLightOrtho(Mtx mt, f32 t, f32 b, f32 l, f32 r, f32 scaleS, f32 scaleT, f32 transS, f32 transT);
```

Sets a 3x4 matrix for orthographic projection.

Use this matrix to project points into texture space and yield texture coordinates.

For normal parallel projections, the axis of projection is the -z axis, so *t* = positive, *b* = -*t*, *r* = positive, *l* = -*r*.

Standard projection yields values ranging from -1.0 to 1.0 in both dimensions of the front clipping plane. Since texture coordinates should usually be within the range of 0.0 to 1.0, we have added a scale and translation value for both S and T. The most common way to use these values is to set all of them to 0.5 so that points in the range of -1.0 to 1.0 are first scaled by 0.5 (to be in the range of -0.5 to 0.5). Then they are translated by 0.5 to be in the range of 0.0 to 1.0. Other values can be used for translation and scale to yield different effects.

| Parameter | Meaning |
| --- | --- |
| `mt` | *Written to.* New parallel projection matrix. |
| `t` | Top edge of view volume. |
| `b` | Bottom edge of view volume. |
| `l` | Left edge of view volume. |
| `r` | Right edge of view volume. |
| `scaleS` | Scale in the S direction for projected coordinates (usually 0.5). |
| `scaleT` | Scale in the T direction for projected coordinates (usually 0.5). |
| `transS` | Translate in the S direction for projected coordinates (usually 0.5). |
| `transT` | Translate in the T direction for projected coordinates (usually 0.5). |

### guLightFrustum

```c
void guLightFrustum(Mtx mt, f32 t, f32 b, f32 l, f32 r, f32 n, f32 scaleS, f32 scaleT, f32 transS, f32 transT);
```

Sets a 3x4 perspective projection matrix from viewing volume dimensions, two scale values, and two translation values.

This matrix is used to project points into texture space and yield texture coordinates.

For normal perspective projection, the axis of projection is the -z axis, so *t* = positive, *b* = -*t*, *r* = positive, *l* = -*r*. *n* must be given as a positive distance.

Standard projection yields values ranging from -1.0 to 1.0 in both dimensions of the front clipping plane. Since texture coordinates usually should be within the range of 0.0 to 1.0, we have added a scale and translation value for both S and T. The most common usage of these values is to set all of them to 0.5 so that points in the range of -1.0 to 1.0 are first scaled by 0.5 to be in the range of -0.5 to 0.5, and are then translated by 0.5 to be in the range of 0.0 to 1.0. Other values can be used for translation and scale to yield different effects.

| Parameter | Meaning |
| --- | --- |
| `mt` | *Written to.* New projection matrix. |
| `t` | Top edge of view volume at the near clipping plane. |
| `b` | Bottom edge of view volume at the near clipping plane. |
| `l` | Left edge of view volume at the near clipping plane. |
| `r` | Right edge of view volume at the near clipping plane. |
| `n` | Positive distance to the near clipping plane. |
| `scaleS` | Scale in the S direction for projected coordinates (usually 0.5). |
| `scaleT` | Scale in the T direction for projected coordinates (usually 0.5). |
| `transS` | Translate in the S direction for projected coordinates (usually 0.5). |
| `transT` | Translate in the T direction for projected coordinates (usually 0.5). |

### guLookAt

```c
void guLookAt(Mtx mt, const guVector *camPos, const guVector *camUp, const guVector *target);
```

Sets a world-space to camera-space transformation matrix.

Create the matrix *m* by specifying a camera position (*camPos*), a camera "up" direction (*camUp*), and a target position (*target*).

The camera's reference viewing direction is the -z axis. The camera's reference 'up' direction is the +y axis.

This function is especially convenient for creating a tethered camera, aiming at an object, panning, or specifying an arbitrary view.

| Parameter | Meaning |
| --- | --- |
| `mt` | *Written to.* New viewing matrix. |
| `camPos` | Vector giving 3D camera position in world space. |
| `camUp` | Vector containing camera "up" vector; does not have to be a unit vector. |
| `target` | Vector giving 3D target position in world space. |

### guVecHalfAngle

```c
void guVecHalfAngle(const guVector *a, const guVector *b, guVector *half);
```

Computes a vector that lies halfway between *a* and *b*.

The halfway vector is useful in specular reflection calculations. It is interpreted as pointing from the reflecting surface to the general viewing direction.

*a* and *b* do not have to be unit vectors. Both of these vectors are assumed to be pointing towards the surface from the light or viewer, respectively. Local copies of these vectors are negated, normalized and added head to tail.

*half* is computed as a unit vector that points from the surface to halfway between the light and the viewing direction.

| Parameter | Meaning |
| --- | --- |
| `a` | Pointer to incident vector. Must point from the light source to the surface. |
| `b` | Pointer to viewing vector. Must point from the viewer to the surface. |
| `half` | *Written to.* Pointer to resultant half-angle unit vector; points from the surface to halfway between the light and the viewing direction. |

### c_guVecAdd

```c
void c_guVecAdd(const guVector *a, const guVector *b, guVector *ab);
```

### c_guVecSub

```c
void c_guVecSub(const guVector *a, const guVector *b, guVector *ab);
```

### c_guVecScale

```c
void c_guVecScale(const guVector *src, guVector *dst, f32 scale);
```

### c_guVecNormalize

**Changed from libogc**

```c
void c_guVecNormalize(const guVector *src, guVector *unit);
```

In libogc:

```c
void c_guVecNormalize(guVector *v);
```

### c_guVecCross

```c
void c_guVecCross(const guVector *a, const guVector *b, guVector *axb);
```

### c_guVecDotProduct

```c
f32 c_guVecDotProduct(const guVector *a, const guVector *b);
```

### c_guVecMultiply

```c
void c_guVecMultiply(const Mtx mt, const guVector *src, guVector *dst);
```

### c_guVecMultiplySR

```c
void c_guVecMultiplySR(const Mtx mt, const guVector *src, guVector *dst);
```

### ps_guVecAdd

```c
void ps_guVecAdd(const guVector *a, const guVector *b, guVector *ab);
```

### ps_guVecSub

```c
void ps_guVecSub(const guVector *a, const guVector *b, guVector *ab);
```

### ps_guVecScale

```c
void ps_guVecScale(const guVector *src, guVector *dst, f32 scale);
```

### ps_guVecNormalize

**Changed from libogc**

```c
void ps_guVecNormalize(const guVector *src, guVector *unit);
```

In libogc:

```c
void ps_guVecNormalize(guVector *v);
```

### ps_guVecCross

```c
void ps_guVecCross(const guVector *a, const guVector *b, guVector *axb);
```

### ps_guVecDotProduct

```c
f32 ps_guVecDotProduct(const guVector *a, const guVector *b);
```

### ps_guVecMultiply

```c
void ps_guVecMultiply(const Mtx mt, const guVector *src, guVector *dst);
```

### ps_guVecMultiplySR

```c
void ps_guVecMultiplySR(const Mtx mt, const guVector *src, guVector *dst);
```

### c_guQuatAdd

```c
void c_guQuatAdd(const guQuaternion *a, const guQuaternion *b, guQuaternion *ab);
```

### c_guQuatSub

```c
void c_guQuatSub(const guQuaternion *a, const guQuaternion *b, guQuaternion *ab);
```

### c_guQuatMultiply

```c
void c_guQuatMultiply(const guQuaternion *a, const guQuaternion *b, guQuaternion *ab);
```

### c_guQuatScale

**New in libogc2**

```c
void c_guQuatScale(const guQuaternion *src, guQuaternion *dst, f32 scale);
```

### c_guQuatDotProduct

**New in libogc2**

```c
f32 c_guQuatDotProduct(const guQuaternion *a, const guQuaternion *b);
```

### c_guQuatNormalize

```c
void c_guQuatNormalize(const guQuaternion *a, guQuaternion *d);
```

### c_guQuatInverse

```c
void c_guQuatInverse(const guQuaternion *a, guQuaternion *d);
```

### c_guQuatMtx

```c
void c_guQuatMtx(guQuaternion *a, const Mtx m);
```

### ps_guQuatAdd

```c
void ps_guQuatAdd(const guQuaternion *a, const guQuaternion *b, guQuaternion *ab);
```

### ps_guQuatSub

```c
void ps_guQuatSub(const guQuaternion *a, const guQuaternion *b, guQuaternion *ab);
```

### ps_guQuatMultiply

```c
void ps_guQuatMultiply(const guQuaternion *a, const guQuaternion *b, guQuaternion *ab);
```

### ps_guQuatScale

**New in libogc2**

```c
void ps_guQuatScale(const guQuaternion *src, guQuaternion *dst, f32 scale);
```

### ps_guQuatDotProduct

**New in libogc2**

```c
f32 ps_guQuatDotProduct(const guQuaternion *a, const guQuaternion *b);
```

### ps_guQuatNormalize

```c
void ps_guQuatNormalize(const guQuaternion *a, guQuaternion *d);
```

### ps_guQuatInverse

```c
void ps_guQuatInverse(const guQuaternion *a, guQuaternion *d);
```

### c_guMtxIdentity

```c
void c_guMtxIdentity(Mtx mt);
```

### c_guMtxCopy

```c
void c_guMtxCopy(const Mtx src, Mtx dst);
```

### c_guMtxConcat

```c
void c_guMtxConcat(const Mtx a, const Mtx b, Mtx ab);
```

### c_guMtxScale

```c
void c_guMtxScale(Mtx mt, f32 xS, f32 yS, f32 zS);
```

### c_guMtxScaleApply

```c
void c_guMtxScaleApply(const Mtx src, Mtx dst, f32 xS, f32 yS, f32 zS);
```

### c_guMtxApplyScale

```c
void c_guMtxApplyScale(const Mtx src, Mtx dst, f32 xS, f32 yS, f32 zS);
```

### c_guMtxTrans

```c
void c_guMtxTrans(Mtx mt, f32 xT, f32 yT, f32 zT);
```

### c_guMtxTransApply

```c
void c_guMtxTransApply(const Mtx src, Mtx dst, f32 xT, f32 yT, f32 zT);
```

### c_guMtxApplyTrans

```c
void c_guMtxApplyTrans(const Mtx src, Mtx dst, f32 xT, f32 yT, f32 zT);
```

### c_guMtxInverse

```c
u32 c_guMtxInverse(const Mtx src, Mtx inv);
```

### c_guMtxInvXpose

```c
u32 c_guMtxInvXpose(const Mtx src, Mtx xPose);
```

### c_guMtxTranspose

```c
void c_guMtxTranspose(const Mtx src, Mtx xPose);
```

### c_guMtxRotRad

**Changed from libogc**

```c
void c_guMtxRotRad(Mtx mt, char axis, f32 rad);
```

In libogc:

```c
void c_guMtxRotRad(Mtx mt, const char axis, f32 rad);
```

### c_guMtxRotTrig

**Changed from libogc**

```c
void c_guMtxRotTrig(Mtx mt, char axis, f32 sinA, f32 cosA);
```

In libogc:

```c
void c_guMtxRotTrig(Mtx mt, const char axis, f32 sinA, f32 cosA);
```

### c_guMtxRotAxisRad

**Changed from libogc**

```c
void c_guMtxRotAxisRad(Mtx mt, const guVector *axis, f32 rad);
```

In libogc:

```c
void c_guMtxRotAxisRad(Mtx mt, guVector *axis, f32 rad);
```

### c_guMtxReflect

```c
void c_guMtxReflect(Mtx m, const guVector *p, const guVector *n);
```

### c_guMtxQuat

```c
void c_guMtxQuat(Mtx m, const guQuaternion *a);
```

### ps_guMtxIdentity

```c
void ps_guMtxIdentity(Mtx mt);
```

### ps_guMtxCopy

```c
void ps_guMtxCopy(const Mtx src, Mtx dst);
```

### ps_guMtxConcat

```c
void ps_guMtxConcat(const Mtx a, const Mtx b, Mtx ab);
```

### ps_guMtxTranspose

```c
void ps_guMtxTranspose(const Mtx src, Mtx xPose);
```

### ps_guMtxInverse

```c
u32 ps_guMtxInverse(const Mtx src, Mtx inv);
```

### ps_guMtxInvXpose

```c
u32 ps_guMtxInvXpose(const Mtx src, Mtx xPose);
```

### ps_guMtxScale

```c
void ps_guMtxScale(Mtx mt, f32 xS, f32 yS, f32 zS);
```

### ps_guMtxScaleApply

```c
void ps_guMtxScaleApply(const Mtx src, Mtx dst, f32 xS, f32 yS, f32 zS);
```

### ps_guMtxApplyScale

```c
void ps_guMtxApplyScale(const Mtx src, Mtx dst, f32 xS, f32 yS, f32 zS);
```

### ps_guMtxTrans

```c
void ps_guMtxTrans(Mtx mt, f32 xT, f32 yT, f32 zT);
```

### ps_guMtxTransApply

```c
void ps_guMtxTransApply(const Mtx src, Mtx dst, f32 xT, f32 yT, f32 zT);
```

### ps_guMtxApplyTrans

```c
void ps_guMtxApplyTrans(const Mtx src, Mtx dst, f32 xT, f32 yT, f32 zT);
```

### ps_guMtxRotRad

**Changed from libogc**

```c
void ps_guMtxRotRad(Mtx mt, char axis, f32 rad);
```

In libogc:

```c
void ps_guMtxRotRad(Mtx mt, const char axis, f32 rad);
```

### ps_guMtxRotTrig

**Changed from libogc**

```c
void ps_guMtxRotTrig(Mtx mt, char axis, f32 sinA, f32 cosA);
```

In libogc:

```c
void ps_guMtxRotTrig(Mtx mt, const char axis, f32 sinA, f32 cosA);
```

### ps_guMtxRotAxisRad

**Changed from libogc**

```c
void ps_guMtxRotAxisRad(Mtx mt, const guVector *axis, f32 rad);
```

In libogc:

```c
void ps_guMtxRotAxisRad(Mtx mt, guVector *axis, f32 tmp0);
```

### ps_guMtxReflect

```c
void ps_guMtxReflect(Mtx m, const guVector *p, const guVector *n);
```

### ps_guMtxQuat

**New in libogc2**

```c
void ps_guMtxQuat(Mtx m, const guQuaternion *a);
```

### guMtx44Identity

```c
void guMtx44Identity(Mtx44 mt);
```

### guMtx44Copy

```c
void guMtx44Copy(const Mtx44 src, Mtx44 dst);
```

### guMtx44Concat

**New in libogc2**

```c
void guMtx44Concat(const Mtx44 a, const Mtx44 b, Mtx44 ab);
```

### guMtx44Transpose

**New in libogc2**

```c
void guMtx44Transpose(const Mtx44 src, Mtx44 xPose);
```

### guMtx44Inverse

```c
u32 guMtx44Inverse(const Mtx44 src, Mtx44 inv);
```

### guMtx44Trans

**New in libogc2**

```c
void guMtx44Trans(Mtx44 mt, f32 xT, f32 yT, f32 zT);
```

### guMtx44TransApply

**New in libogc2**

```c
void guMtx44TransApply(const Mtx44 src, Mtx44 dst, f32 xT, f32 yT, f32 zT);
```

### guMtx44Scale

**New in libogc2**

```c
void guMtx44Scale(Mtx44 mt, f32 xS, f32 yS, f32 zS);
```

### guMtx44ScaleApply

**New in libogc2**

```c
void guMtx44ScaleApply(const Mtx44 src, Mtx44 dst, f32 xS, f32 yS, f32 zS);
```

### guMtx44RotRad

**New in libogc2**

```c
void guMtx44RotRad(Mtx44 mt, char axis, f32 rad);
```

### guMtx44RotTrig

**New in libogc2**

```c
void guMtx44RotTrig(Mtx44 mt, char axis, f32 sinA, f32 cosA);
```

### guMtx44RotAxisRad

**New in libogc2**

```c
void guMtx44RotAxisRad(Mtx44 mt, const guVector *axis, f32 rad);
```

## Macros

### MAX

```c
#define MAX(a, b)
```

### MIN

```c
#define MIN(a, b)
```

### FTOFIX32

```c
#define FTOFIX32(x)
```

### FIX32TOF

```c
#define FIX32TOF(x)
```

### FTOFRAC8

```c
#define FTOFRAC8(x)
```

### DegToRad

```c
#define DegToRad(a)
```

### RadToDeg

```c
#define RadToDeg(a)
```

### guMtxRowCol

```c
#define guMtxRowCol(mt, row, col)
```

Provides storage-safe access to elements of [`Mtx`](#mtx) and [`Mtx44`](#mtx44).

This macro provides storage-safe access to elements of [`Mtx`](#mtx) and [`Mtx44`](#mtx44). Matrix storage format is transparent to the programmer as long as matrices are initialized and manipulated exclusively with the matrix API. Do not initialize matrices when they are first declared and do not set values by hand. To insulate code from changes to matrix storage format, you should use this macro instead of directly accessing individual matrix elements.

> [!NOTE]
> When using this function, think of the matrix in row-major format.

| Parameter | Meaning |
| --- | --- |
| `mt` | Matrix to be accessed. |
| `r` | Row index of element to access. |
| `c` | Column index of element to access. |

### guMtxRotDeg

```c
#define guMtxRotDeg(mt, axis, deg)
```

### guMtxRotAxisDeg

```c
#define guMtxRotAxisDeg(mt, axis, deg)
```

## Structures

### guVector

```c
struct guVector {

};
```

3-element vector with x, y and z components.

When used in 3D transformations, it is treated as a column vector with an implied fourth 'w' coordinate of 1. For example, to multiply a vector *vOld* by a matrix *m*: *vNew* = *m* x *vOld*. In code:

```c
guVecMultiply( m, &vOld, &vNew ); 
```

> [!NOTE]
> This is a generic structure which can be used in any situation or function that accepts an array or struct with three [`f32`](gctypes.md#f32) values.

### guVector

**Changed from libogc**

```c
typedef struct _vecf {
    f32 x;
    f32 y;
    f32 z;
} guVector;
```

In libogc:

```c
struct guVector {

};
```

### guQuaternion

```c
struct guQuaternion {

};
```

Quaternion type consisting of an (x,y,z) vector component and a (w) scalar component.

This struct is used by gu library function such as [`guQuatMtx()`](#other-constants), which generates a rotation matrix from a quaternion.

> [!NOTE]
> This is a generic structure which can be used in any situation or function that accepts an array or struct with four [`f32`](gctypes.md#f32) values.

### guQuaternion

**Changed from libogc**

```c
typedef struct _qrtn {
    f32 x;
    f32 y;
    f32 z;
    f32 w;
} guQuaternion;
```

In libogc:

```c
struct guQuaternion {

};
```

## Types

### Mtx

```c
typedef f32 Mtx[3][4];
```

Standard 3x4 matrix.

> [!WARNING]
> Some functions take the 4x4 matrix type rather than this one, so make sure you don't mix up the two.

### MtxP

```c
typedef f32(* MtxP)[4];
```

### ROMtx

```c
typedef f32 ROMtx[4][3];
```

Column-major representation of the standard [`Mtx`](#mtx) structure.

It is not a true transpose, as it is a 4x3 matrix. These structures are only accepted by functions that explicitly require reordered matrices.

### ROMtxP

```c
typedef f32(* ROMtxP)[3];
```

### Mtx33

```c
typedef f32 Mtx33[3][3];
```

3x3 matrix.

### Mtx33P

```c
typedef f32(* Mtx33P)[3];
```

### Mtx44

```c
typedef f32 Mtx44[4][4];
```

4x4 matrix.

> [!WARNING]
> Some functions take this instead of the 3x4 matrix, so make sure you don't mix up the two.

### Mtx44P

```c
typedef f32(* Mtx44P)[4];
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `M_PI` | `3.14159265358979323846` |  |
| `M_DTOR` | `(3.14159265358979323846/180.0)` |  |
| `guVecAdd` | `ps_guVecAdd` |  |
| `guVecSub` | `ps_guVecSub` |  |
| `guVecScale` | `ps_guVecScale` |  |
| `guVecNormalize` | `ps_guVecNormalize` |  |
| `guVecCross` | `ps_guVecCross` |  |
| `guVecDotProduct` | `ps_guVecDotProduct` |  |
| `guVecMultiply` | `ps_guVecMultiply` |  |
| `guVecMultiplySR` | `ps_guVecMultiplySR` |  |
| `guQuatAdd` | `ps_guQuatAdd` |  |
| `guQuatSub` | `ps_guQuatSub` |  |
| `guQuatMultiply` | `ps_guQuatMultiply` |  |
| `guQuatScale` | `ps_guQuatScale` | New |
| `guQuatDotProduct` | `ps_guQuatDotProduct` | New |
| `guQuatNormalize` | `ps_guQuatNormalize` |  |
| `guQuatInverse` | `ps_guQuatInverse` |  |
| `guQuatMtx` | `c_guQuatMtx` | New |
| `guMtxIdentity` | `ps_guMtxIdentity` |  |
| `guMtxCopy` | `ps_guMtxCopy` |  |
| `guMtxConcat` | `ps_guMtxConcat` |  |
| `guMtxScale` | `ps_guMtxScale` |  |
| `guMtxScaleApply` | `ps_guMtxScaleApply` |  |
| `guMtxApplyScale` | `ps_guMtxApplyScale` |  |
| `guMtxTrans` | `ps_guMtxTrans` |  |
| `guMtxTransApply` | `ps_guMtxTransApply` |  |
| `guMtxApplyTrans` | `ps_guMtxApplyTrans` |  |
| `guMtxInverse` | `ps_guMtxInverse` |  |
| `guMtxTranspose` | `ps_guMtxTranspose` |  |
| `guMtxInvXpose` | `ps_guMtxInvXpose` |  |
| `guMtxRotRad` | `ps_guMtxRotRad` |  |
| `guMtxRotTrig` | `ps_guMtxRotTrig` |  |
| `guMtxRotAxisRad` | `ps_guMtxRotAxisRad` |  |
| `guMtxReflect` | `ps_guMtxReflect` |  |
| `guMtxQuat` | `ps_guMtxQuat` | New |

## Not in libogc2

These are in libogc's `ogc/gu.h`, but not in libogc2.

- `c_guMtx44Concat()`
- `ps_guMtx44Concat()`
