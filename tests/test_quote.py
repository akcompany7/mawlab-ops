import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from quote import quote


def test_known_quotes():
    assert quote(360) == 432
    assert quote(50) == 60
    assert quote(230000) == 276000


def test_custom_markup():
    assert quote(100, 0.3) == 130
