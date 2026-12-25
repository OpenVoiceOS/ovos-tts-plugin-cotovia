# Configuration

<!-- agent-hint
covers: every configuration key, the choice of language, values for each request, the audio cache
source: ovos_tts_plugin_cotovia/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: voices.md, python.md
-->

This page lists the keys of the plugin and tells you which values apply to a request.

## Example

```json
{
  "tts": {
    "module": "ovos-tts-plugin-cotovia",
    "ovos-tts-plugin-cotovia": {
      "lang": "gl-ES",
      "voice": "sabela",
      "pitch_scale_factor": 80,
      "time_scale_factor": 80,
      "bin": "/usr/bin/cotovia"
    }
  }
}
```

## Keys

The keys go in the `tts.ovos-tts-plugin-cotovia` section of `mycroft.conf`.

| Key | Default | Effect |
|---|---|---|
| `lang` | the `tts` or global `lang` | Language of the engine. It starts with `gl` or `es`. |
| `voice` | first voice in `data_path` | Voice name. Write it in lowercase. |
| `pitch_scale_factor` | `100` | Pitch scale, in percent. The plugin gives it to `cotovia --pitch-scale`. |
| `time_scale_factor` | `100` | Time scale, in percent. The plugin gives it to `cotovia --time-scale`. |
| `data_path` | `/usr/share/cotovia/data` | Folder with the voices and the language data. |
| `bin` | found by the plugin | Path of the `cotovia` program. See [Install Cotovia](install-cotovia.md#which-program-the-plugin-runs). |

The plugin base class of `ovos-plugin-manager` reads more keys, such as `enable_cache`.

## Load errors

| Condition | Result |
|---|---|
| `lang` does not start with `gl` or `es` | `ValueError: unsupported language` |
| No `voice` set, and `data_path` is not a folder | `RuntimeError: No cotovia voices found!` |
| No `voice` set, and `data_path` holds no voice | `IndexError` |

The plugin does not check a configured `voice` or the program when it loads.

With no `voice` set, the plugin takes the first entry that the system lists in `data_path`.
The order of that list is not fixed. Set `voice` when you have more than one voice.

## Language of a request

`ovos-audio` sends the session language with each sentence.
That language applies to the request, not the `lang` of the plugin section.
When the session language is not Galician or Spanish, the plugin logs a warning and uses Galician.

## Values for each request

A caller of `get_tts` can give these arguments:

| Argument | Default | Effect |
|---|---|---|
| `lang` | engine `lang` | `gl` or `es` tag. Another language gives `gl`. |
| `voice` | engine voice | A voice that is not in `data_path` gives the engine voice. |
| `pitch_scale_factor` | configured value | Pitch scale for this request. |
| `time_scale_factor` | configured value | Time scale for this request. |

The [HTTP server](server.md) passes query parameters with these names to the plugin.

## Audio cache

The base class keeps the audio of each sentence in a cache.
The cache is keyed on the text, the voice and the language, but not on the two scale values.
A sentence in the cache keeps its first pitch and time scale.
Set `enable_cache` to `false` when you change the scale values.

---

[← Prev](install-cotovia.md) · [Home](index.md) · [Next →](voices.md)
