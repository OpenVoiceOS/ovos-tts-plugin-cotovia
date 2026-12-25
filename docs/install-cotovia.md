# Install Cotovia

<!-- agent-hint
covers: the Cotovia program, data and voice packages, and how the plugin finds the program
source: ovos_tts_plugin_cotovia/__init__.py, Dockerfile, .github/workflows/tts-intelligibility.yml
generated: no
verify: python3 docs/check_examples.py
see: configuration.md, voices.md
-->

This page tells you how to install the files that the plugin needs besides the Python package:
the `cotovia` program, the language data and at least one voice.

## Debian

Download the packages from
[SourceForge](https://sourceforge.net/projects/cotovia/files/Debian%20packages/).
This command installs the program, the Galician data and the `iago` voice:

```bash
sudo apt-get install ./cotovia_0.5_amd64.deb ./cotovia-lang-gl_0.5_all.deb ./cotovia-voice-iago_0.5_all.deb
```

The program package in this command is for `amd64`.

| Package | Content |
|---|---|
| `cotovia_0.5_amd64.deb` | The program |
| `cotovia-lang-gl_0.5_all.deb` | Galician language data |
| `cotovia-lang-es_0.5_all.deb` | Spanish language data |
| `cotovia-voice-iago_0.5_all.deb` | Voice `iago` |
| `cotovia-voice-sabela_0.5_all.deb` | Voice `sabela` |
| `cotovia-voice-sabela-large_0.5_all.deb` | Voice `sabela-large` |

## Arch Linux

The [release 0.4.1 page](https://github.com/OpenVoiceOS/ovos-tts-plugin-cotovia/releases/tag/0.4.1)
has Arch packages made with `debtap`. Download the files that you need and install them:

```bash
sudo pacman -U cotovia-0.5-1-x86_64.pkg.tar.zst \
  cotovia-lang-es-0.5-1-any.pkg.tar.zst \
  cotovia-lang-gl-0.5-1-any.pkg.tar.zst \
  cotovia-voice-iago-0.5-1-any.pkg.tar.zst \
  cotovia-voice-sabela-0.5-1-any.pkg.tar.zst \
  cotovia-voice-sabela-large-0.5-1-any.pkg.tar.zst
```

To convert a `.deb` package yourself, see
[how to install a .deb package in Arch Linux](https://www.baeldung.com/linux/arch-install-deb-package).

## Which program the plugin runs

The plugin takes the first of these:

1. The `bin` key of the configuration.
2. The `cotovia` command on `PATH`.
3. The program inside the Python package, `ovos_tts_plugin_cotovia/bin/cotovia_<machine>`.
4. `/usr/bin/cotovia`.

The Python package holds programs for `x86_64` and `aarch64`.
They need the system library `libasound.so.2`, and the `x86_64` program also needs `libexpat.so.1`.

On `x86_64`, the program inside the Python package does not finish with the `iago` voice, and it writes no audio
([issue #43](https://github.com/OpenVoiceOS/ovos-tts-plugin-cotovia/issues/43)).
The plugin sets no time limit, so the call does not return.
Install the Debian or Arch program package, or set `bin` to another `cotovia` program.

## The data folder

The plugin reads voices from `data_path`, which is `/usr/share/cotovia/data` by default.
Each entry of that folder, except `lang`, counts as a voice.

The Python package also holds Galician and Spanish language data in `ovos_tts_plugin_cotovia/data`.
It holds no voice, and the plugin does not use it by default.

---

[Home](index.md) · [Next →](configuration.md)
