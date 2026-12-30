"""Check the lesson's exact ideal one-line arithmetic, not actual electronics."""
import itertools
import re
from fractions import Fraction
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / "labs/from-electronics-to-product/a-sensor-is-making-a-measurement.md"

def lesson_code():
    part = ARTICLE.read_text().split("### Paper exercise: one bus, several pull-up resistors", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", part, re.S).group(1)

def namespace(code=None):
    result = {}
    exec(compile(code or lesson_code(), str(ARTICLE), "exec"), result)
    return result

def test_documented_examples(capsys):
    namespace()
    assert "15 two-bound checks passed" in capsys.readouterr().out

def test_ideal_network_independent_conductance_oracle():
    screen = namespace()["screen"]
    # Conductance in siemens, compare cross-multiplied inequalities
    # without inverting into an equivalent resistance.
    networks = ([4700], [4700,4700], [4700]*6, [900], [1000], [3540],
                [3541], [6800,3300], [1100,2700], [2200,8200])
    for resistors, cap, limit in itertools.product(networks, (50,100,150,200,400,500), (300,1000)):
        g = sum(Fraction(1,r) for r in resistors)
        slow = Fraction(8473*cap, 10_000_000) > g*limit
        overloaded = 2900*g > 3
        expected = ", ".join(k for k, v in (("slow rise",slow),("low-state load",overloaded)) if v) or "two bounds fit"
        status, rise, load = screen(resistors, cap, limit)
        assert status == expected
        assert rise*g == Fraction(8473*cap,10_000_000)
        assert load == 2900*g

def test_mutants_do_not_pass_documented_examples():
    code = lesson_code()
    mutants = [
      ("1 / sum(Fraction(1, r) for r in resistors_ohm)", "sum(resistors_ohm)"),
      ("* capacitance_pf / 1000", "* capacitance_pf / 100"),
      ("if load_ma > 3:", "if False:"),
      ("if rise_ns > limit_ns:", "if rise_ns > 1000:"),
      ("Fraction(2900, 1) / resistance", "Fraction(290, 1) / resistance"),
    ]
    for before, after in mutants:
        assert code.count(before) == 1
        try:
            namespace(code.replace(before,after))
        except AssertionError:
            continue
        raise AssertionError(f"undetected mutation: {after}")

def test_svg_and_article_agree():
    img = ROOT / "assets/img/from-electronics-to-product/lesson-02-pullup-bounds.svg"
    tree = ET.parse(img).getroot()
    assert tree.attrib["viewBox"] == "0 0 560 650"
    text = " ".join(tree.itertext())
    for value in ("398 ns", "199 ns", "66 ns", "0.62 mA", "1.23 mA", "3.70 mA"):
        assert value in text
    body = ARTICLE.read_text()
    assert str(img.relative_to(ROOT)) in body
    assert "not a wiring diagram or measured bus" in body
