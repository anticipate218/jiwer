from codecs import BOM_UTF8

import pytest

from click.testing import CliRunner

from jiwer.cli import cli


@pytest.mark.parametrize("signed_file", ["reference", "hypothesis"])
@pytest.mark.parametrize("options", [[], ["--cer"]])
def test_utf8_signature_is_not_part_of_transcript(tmp_path, signed_file, options):
    reference = tmp_path / "reference.txt"
    hypothesis = tmp_path / "hypothesis.txt"
    for path in (reference, hypothesis):
        prefix = BOM_UTF8 if path.stem == signed_file else b""
        path.write_bytes(prefix + b"hello world\n")

    result = CliRunner().invoke(
        cli, ["-r", str(reference), "-h", str(hypothesis), *options]
    )

    assert result.exit_code == 0, result.exception
    assert float(result.output) == 0.0
