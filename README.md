# ovos-tts-plugin-cotovia

<!-- agent-hint
covers: what the plugin does, install, configuration keys, one Python example
source: ovos_tts_plugin_cotovia/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) text-to-speech plugin speaks Galician and Spanish.
It runs the [Cotovia](https://web.archive.org/web/2023/http://gtm.uvigo.es/cotovia) program on your device and writes a WAV file.

## Install

```bash
uv pip install --prerelease=allow ovos-tts-plugin-cotovia
```

Run it in the environment that runs OpenVoiceOS.
The command needs `--prerelease=allow` because the newest stable release requires `ovos-plugin-manager` below 2.0.0.

Then [install Cotovia](docs/install-cotovia.md): the program, the language data and at least one voice.
Restart OpenVoiceOS.

## Configuration

Add the plugin to `mycroft.conf`:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-cotovia",
    "ovos-tts-plugin-cotovia": {}
  }
}
```

The `lang` that the plugin gets must be a Galician (`gl`) or Spanish (`es`) tag.
The default global `lang` of OpenVoiceOS is `en-US`.
With that value and no other `lang`, the plugin does not load.
Set the global `lang`, or add `lang` to the plugin section.

| Key | Default | Effect |
|---|---|---|
| `lang` | the `tts` or global `lang` | Language of the engine. It starts with `gl` or `es`. |
| `voice` | first voice in `data_path` | Voice name, for example `iago` or `sabela`. |
| `pitch_scale_factor` | `100` | Pitch scale, in percent. |
| `time_scale_factor` | `100` | Time scale, in percent. |
| `data_path` | `/usr/share/cotovia/data` | Folder with the voices and the language data. |
| `bin` | found by the plugin | Path of the `cotovia` program. |

On x86_64, the `cotovia` program inside the Python package does not finish with the `iago` voice
([issue #43](https://github.com/OpenVoiceOS/ovos-tts-plugin-cotovia/issues/43)).
Install the Cotovia system package, so that `cotovia` is on `PATH`.

## Example

```python
from ovos_tts_plugin_cotovia import CotoviaTTSPlugin

tts = CotoviaTTSPlugin({"lang": "gl-es", "voice": "iago"})
result = tts.get_tts("ola mundo", "ola.wav")
print(result)  # ('ola.wav', None)
```

## Documentation

| Page | What you get there |
|---|---|
| [Install Cotovia](docs/install-cotovia.md) | The program, the data and the voices on Debian and Arch |
| [Configuration](docs/configuration.md) | Every key, the choice of language, values for each request |
| [Voices and languages](docs/voices.md) | The voices, and the language tags that work |
| [Use from Python](docs/python.md) | `get_tts`, its arguments and its errors |
| [HTTP server and Docker](docs/server.md) | The container image with `ovos-tts-server` |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/tts-plugins-reference/) | The plugin among the other TTS plugins of OpenVoiceOS |

## Credits

Cotovia is the work of the Multimedia Technologies Group of the University of Vigo
and of the Centro Ramón Piñeiro para a Investigación en Humanidades.
[AUTHORS.txt](ovos_tts_plugin_cotovia/data/lang/AUTHORS.txt) lists the people.

## License

The plugin code is Apache-2.0. See [LICENSE](LICENSE).
The Python package also holds files with other licenses:

- The `cotovia` programs in `ovos_tts_plugin_cotovia/bin/` report the license GPL-3.0+.
- The language data in `ovos_tts_plugin_cotovia/data/lang/` is
  [CC BY-SA 3.0](ovos_tts_plugin_cotovia/data/lang/COPYRIGHT_NOTICE.txt).
