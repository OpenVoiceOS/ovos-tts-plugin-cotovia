import json
import shlex
import textwrap

import pytest

from ovos_tts_plugin_cotovia import CotoviaTTSPlugin


@pytest.fixture
def cotovia_harness(tmp_path, monkeypatch):
    data_path = tmp_path / "data"
    (data_path / "iago").mkdir(parents=True)
    output_root = tmp_path / "output"
    monkeypatch.setattr(
        "ovos_tts_plugin_cotovia.gettempdir", lambda: str(output_root)
    )

    fake_bin = tmp_path / "fake-cotovia"
    fake_bin.write_text(textwrap.dedent("""\
        #!/usr/bin/env python3
        import json
        import sys
        from pathlib import Path

        args = sys.argv[1:]
        output_dir = Path(next(
            arg.split("=", 1)[1]
            for arg in args
            if arg.startswith("--output-dir=")
        ))
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "default.wav").write_bytes(b"fake wav")
        (output_dir / "argv.json").write_text(json.dumps(args))
        (output_dir / "stdin.bin").write_bytes(sys.stdin.buffer.read())
        """))
    fake_bin.chmod(0o755)

    plugin = CotoviaTTSPlugin({
        "lang": "gl-es",
        "voice": "iago",
        "data_path": str(data_path),
        "bin": str(fake_bin),
    })
    return plugin, output_root / "cotovia"


def test_get_tts_passes_sentence_and_arguments_to_cotovia(
        cotovia_harness, tmp_path):
    plugin, output_dir = cotovia_harness
    wav_file = tmp_path / "speech.wav"

    result = plugin.get_tts("ola mundo", str(wav_file))

    assert result == (str(wav_file), None)
    assert wav_file.read_bytes() == b"fake wav"
    assert json.loads((output_dir / "argv.json").read_text()) == [
        "--voice=iago",
        "--lang=gl",
        "--pitch-scale=100",
        "--time-scale=100",
        "--wav-file-output",
        f"--output-dir={output_dir}",
        f"--data-dir={plugin.data_path}",
    ]
    assert (output_dir / "stdin.bin").read_bytes() == b"ola mundo\n"


@pytest.mark.parametrize("substitution", ["$(touch {marker})", "`touch {marker}`"])
def test_get_tts_treats_shell_syntax_in_sentence_as_text(
        cotovia_harness, tmp_path, substitution):
    plugin, output_dir = cotovia_harness
    marker = tmp_path / "sentence-injection"
    sentence = "ola " + substitution.format(marker=shlex.quote(str(marker)))

    plugin.get_tts(sentence, str(tmp_path / "speech.wav"))

    assert not marker.exists()
    assert (output_dir / "stdin.bin").read_bytes() == f"{sentence}\n".encode()


def test_get_tts_treats_shell_syntax_in_scale_factors_as_arguments(
        cotovia_harness, tmp_path):
    plugin, output_dir = cotovia_harness
    marker = tmp_path / "scale-injection"
    pitch = f"100$(touch {shlex.quote(str(marker))})"

    plugin.get_tts(
        "ola", str(tmp_path / "speech.wav"), pitch_scale_factor=pitch
    )

    assert not marker.exists()
    argv = json.loads((output_dir / "argv.json").read_text())
    assert f"--pitch-scale={pitch}" in argv


def test_get_tts_refuses_a_language_that_cotovia_does_not_speak(
        cotovia_harness, tmp_path):
    plugin, output_dir = cotovia_harness

    with pytest.raises(ValueError, match="pt-PT"):
        plugin.get_tts("olá mundo", str(tmp_path / "speech.wav"), lang="pt-PT")

    assert not output_dir.exists()


@pytest.mark.parametrize("lang,option", [
    ("es-ES", "--lang=es"), ("gl-ES", "--lang=gl"), ("gl", "--lang=gl")])
def test_get_tts_speaks_the_requested_language(
        cotovia_harness, tmp_path, lang, option):
    plugin, output_dir = cotovia_harness

    plugin.get_tts("mundo", str(tmp_path / "speech.wav"), lang=lang)

    assert option in json.loads((output_dir / "argv.json").read_text())


def test_available_languages_are_spanish_and_galician():
    assert CotoviaTTSPlugin.available_languages == {"es-es", "gl-es"}
