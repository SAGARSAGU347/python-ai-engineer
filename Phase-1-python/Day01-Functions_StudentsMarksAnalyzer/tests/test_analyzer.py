from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from analyzer import analyze_text


def test_analyze_text_lowercases_and_splits_words():
    result = analyze_text("Hello World")
    assert result == ["hello", "world"]
