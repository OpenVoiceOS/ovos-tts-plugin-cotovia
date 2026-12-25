# Voices and languages

<!-- agent-hint
covers: voice names, the advertised voice list, the language tags that the plugin accepts
source: ovos_tts_plugin_cotovia/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: configuration.md, install-cotovia.md
-->

This page tells you which voices you can select and which language tags work.

## Voices

A voice is an entry in `data_path`, so you can use each voice that you install there.

| Voice | Speaker | In the voice list of the plugin |
|---|---|---|
| `iago` | male | yes |
| `sabela` | female | yes |
| `sabela-large` | female | no |

`sabela-large` is a larger voice package of the Sabela speaker.
The voice list is `CotoviaTTSPluginConfig`, which OpenVoiceOS tools read to offer voices.
It lists `iago` and `sabela` for the tags `es-es` and `es-gl`.

## Languages

The plugin accepts a tag when its first part is `gl` or `es`.

| Tag | Works | The plugin gives `cotovia` |
|---|---|---|
| pt-PT | no | |
| pt-BR | no | |
| es-CO | yes | `es` |
| fr-FR | no | |
| it-IT | no | |
| de-DE | no | |
| nl-NL | no | |
| da-DK | no | |
| kab | no | |
| hi-IN | no | |
| bn-IN | no | |
| mwr | no | |
| es-ES | yes | `es` |
| gl-ES | yes | `gl` |

A tag that does not work stops the load when it is the `lang` of the engine.
In one request, it gives Galician instead.

`available_languages` returns `es-es` and `es-gl`. It does not return `gl-es`.
A tool that reads that set does not offer this plugin for Galician
([pull request #45](https://github.com/OpenVoiceOS/ovos-tts-plugin-cotovia/pull/45)).
Select the plugin by name in the configuration.
The tag `es-gl` starts with `es`, so it gives Spanish.

---

[← Prev](configuration.md) · [Home](index.md) · [Next →](python.md)
