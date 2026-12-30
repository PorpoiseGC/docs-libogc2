# Sound

What is different from [Sound in libogc](https://gamecube.guide/libogc/sound/): the numbers behind the names. The examples there also work here without a change.

| What | libogc | libogc2 |
| --- | --- | --- |
| [`MAX_VOLUME`](api/asndlib.md#voice-volume) | 255 | 256. It does not fit in a `u8` |
| [`MID_VOLUME`](api/asndlib.md#voice-volume) | 127 | 128 |
| Number of voices in ASND | [`MAX_SND_VOICES`](https://gamecube.guide/libogc/api/asndlib/) | [`MAX_VOICES`](api/aesndlib.md#other-constants) |
| A volume above the maximum | Starts again from 0 | Becomes the maximum |
| [`AESND_PlayVoice`](api/aesndlib.md#aesnd_playvoice) and [`AESND_SetVoiceFrequency`](api/aesndlib.md#aesnd_setvoicefrequency) | The frequency is an `f32` | It is a `u32` |
| [`AUDIO_SetDSPSampleRate`](api/audio.md#audio_setdspsamplerate) | 32 or 48 kHz | Also 96 kHz |

Use the names and not the numbers, and one source works with both libraries.

AESND can keep a pointer of yours with each voice, with [`AESND_SetVoiceUserData`](api/aesndlib.md#aesnd_setvoiceuserdata). In libogc you give that pointer when you allocate the voice.
