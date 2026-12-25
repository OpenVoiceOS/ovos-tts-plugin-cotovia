# Use from Python

<!-- agent-hint
covers: the CotoviaTTSPlugin class, get_tts, its return value and errors
source: ovos_tts_plugin_cotovia/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md
-->

This page is for a program that calls the plugin without the rest of OpenVoiceOS.
It needs [Cotovia](install-cotovia.md) on the device.
The Spanish call in the example also needs the Spanish language data in the data folder.
The `cotovia-lang-es` package has this data.

## Example

```python
from ovos_tts_plugin_cotovia import CotoviaTTSPlugin

tts = CotoviaTTSPlugin({"lang": "gl-es", "voice": "iago"})
tts.get_tts("ola mundo", "ola.wav")
tts.get_tts("hola mundo", "hola.wav", lang="es-ES",
            pitch_scale_factor=80, time_scale_factor=80)
```

## The class

`CotoviaTTSPlugin(config=None)` takes a dictionary with the [configuration keys](configuration.md#keys).
With no dictionary, or with an empty one, the configuration is `{"lang": "gl-es"}`.

`get_tts(sentence, wav_file, lang=None, voice=None, pitch_scale_factor=None, time_scale_factor=None)`
writes the audio to `wav_file` and returns `(wav_file, None)`.
The second item is `None` because the plugin gives no phonemes.

## What happens in a call

1. The plugin starts the `cotovia` program.
2. It gives the sentence to the program on standard input, in UTF-8.
3. The program writes a WAV file in a `cotovia` folder of the temporary directory.
4. The plugin moves that file to `wav_file`.

Run one synthesis at a time. Calls that run at the same time can get the wrong audio
([issue #47](https://github.com/OpenVoiceOS/ovos-tts-plugin-cotovia/issues/47)).

The plugin does not check the exit status of the program, and it sets no time limit.
A failed run can show as `FileNotFoundError` when the plugin moves the file.

With `voice` set, the plugin loads without the data folder.
When `data_path` is not a folder, each `get_tts` call raises `RuntimeError`.

`get_tts` does not use the audio cache. The `synth` method of the base class uses it.

---

[← Prev](voices.md) · [Home](index.md) · [Next →](server.md)
