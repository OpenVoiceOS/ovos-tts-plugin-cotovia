# HTTP server and Docker

<!-- agent-hint
covers: the container image, its build arguments, port and HTTP paths
source: Dockerfile, docker-compose.yml, .github/workflows/docker.yml
generated: no
verify: python3 docs/check_examples.py
see: configuration.md
-->

This page tells you how to use the plugin over HTTP with
[ovos-tts-server](https://github.com/OpenVoiceOS/ovos-tts-server).

## Run the image

```bash
docker run -p 9666:9666 ghcr.io/openvoiceos/ovos-tts-plugin-cotovia:dev
```

Then, in another terminal:

```bash
curl "http://localhost:9666/synthesize/ola%20mundo?lang=gl" --output ola.wav
```

On each push to the `dev` branch, a workflow publishes the image with the tag `dev`.
The image is for `amd64`.

## What the image holds

The image installs these packages from SourceForge when it builds:

- `cotovia_0.5_amd64.deb`
- `cotovia-lang-gl_0.5_all.deb`
- `cotovia-voice-iago_0.5_all.deb`

It thus holds the Galician data and the `iago` voice. It holds no Spanish data.
The plugin in the image runs the program of the Debian package.
The server keeps the audio of each sentence in a [cache](configuration.md#audio-cache).
It runs with `--cache`, so the cache stays on disk when the server restarts.

Send one request at a time. Requests that run at the same time can get the wrong audio
([issue #47](https://github.com/OpenVoiceOS/ovos-tts-plugin-cotovia/issues/47)).

## Paths

| Path | Result |
|---|---|
| `/status` | Plugin name, languages and default voice |
| `/synthesize/{utterance}` | Audio of the text |

`ovos-tts-server` has more paths. See its documentation.
The `lang`, `voice`, `pitch_scale_factor` and `time_scale_factor` query parameters go to the plugin.

## Build the image

```bash
docker build -t cotovia-tts .
```

| Build argument | Default | Effect |
|---|---|---|
| `COTOVIA_VOICE` | `iago` | Voice in the server configuration |
| `COTOVIA_LANG` | `gl-es` | Global and plugin `lang` in the server configuration |

To serve another voice or Spanish, add its `.deb` package to the `Dockerfile`, then set the build argument.
The repository has a `docker-compose.yml`. It names the image tag `latest`, which the registry does not have.
Change the tag to `dev` before you run `docker compose up`.

---

[← Prev](python.md) · [Home](index.md)
