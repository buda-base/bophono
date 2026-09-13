from test_helpers import assert_equal_phonetics, phonetics_for


def test_bdrc_lenient_java_examples():
    # lucene-bo PhoneticsFilterTest.testStandardTibetanSimple
    assert_equal_phonetics("BDRC_lenient", "གཤན", "Sen")
    assert_equal_phonetics("BDRC_lenient", "བཤན", "Sen")
    assert_equal_phonetics("BDRC_lenient", "རྟེན", "ten")
    assert_equal_phonetics("BDRC_lenient", "བསྟན", "ten")
    assert_equal_phonetics("BDRC_lenient", "ཐེན", "ten")


def test_bdrc_lenient_nasalization_ignored():
    assert phonetics_for("BDRC_lenient", "འཕྲིན་ལས") == phonetics_for("BDRC_lenient", "ཕྲིན་ལས")
    assert_equal_phonetics("BDRC_lenient", "འཕྲིན་ལས", "trinle")


def test_bdrc_lenient_basic():
    assert_equal_phonetics("BDRC_lenient", "སྐུ", "ku")
    assert_equal_phonetics("BDRC_lenient", "བཀྲ་ཤིས", "traSi")
    assert_equal_phonetics("BDRC_lenient", "དབའ", "wa")
    assert_equal_phonetics("BDRC_lenient", "དབུ", "u")
    assert_equal_phonetics("BDRC_lenient", "སྒམ་པོ་པ", "kampopa")


def test_bdrc_lenient_sanskrit_character_map():
    # Stacked Indic syllables miss the onset+coda table, so each letter is mapped.
    # Voicing/aspiration collapse: ཀ/ཁ/ག → g, པ/ཕ/བ → b, ཤ/ཥ → S; ྷ and ཱ/ཿ drop.
    # ཀརྨ / པདྨ are hardcoded pronunciations.
    assert_equal_phonetics("BDRC_lenient", "ཀརྨ", "gar ma")
    assert_equal_phonetics("BDRC_lenient", "པདྨ", "pe ma")
    assert_equal_phonetics("BDRC_lenient", "ཀརྨྨོ", "grmmo")
    assert_equal_phonetics("BDRC_lenient", "བྷིཀྵཱུ", "bigSu")
    assert_equal_phonetics("BDRC_lenient", "ཤཱཀྱ", "Sgy")
    assert_equal_phonetics("BDRC_lenient", "ཨོཾ", "on")
    assert_equal_phonetics("BDRC_lenient", "དྷརྨ", "drm")
    assert_equal_phonetics("BDRC_lenient", "རཏྣ", "rdn")


def test_bdrc_lenient_sanskrit_retroflex_and_empty():
    # Retroflex series folds to the dental map: ཊ/ཋ/ཌ/ཌྷ → d, ཎ → n.
    assert_equal_phonetics("BDRC_lenient", "ཎཱཾ", "nn")
    assert_equal_phonetics("BDRC_lenient", "པཎྜི", "bndi")
    # ཨ and ཱ both map to empty, so the syllable disappears.
    assert_equal_phonetics("BDRC_lenient", "ཨཱ", "")
    # visarga and achung-length drop; སྭཱ is "s", ཧཱཿ is empty
    assert_equal_phonetics("BDRC_lenient", "སྭཱ་ཧཱཿ", "s")


def test_bdrc_lenient_standard_path_preferred():
    # གུ་རུ is legal Tibetan, so it stays on the MST path (k, not g).
    assert_equal_phonetics("BDRC_lenient", "གུ་རུ", "kuru")
    # Mixed: hardcoded Sanskrit stack + Tibetan syllable (join is "")
    assert_equal_phonetics("BDRC_lenient", "ཀརྨ་པ", "gar mapa")
    assert_equal_phonetics("BDRC_lenient", "པདྨ་འབྱུང་གནས", "pe macungne")
