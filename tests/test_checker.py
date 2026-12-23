from checker import CONFLICT, NOT_FOUND, SUPPORTED, check, split_sentences, train_model

MODEL = train_model()
SOURCES = {
    "report.txt": "Coffee sales increased by 15% last quarter. The cafe does not offer delivery."
}


def verdict(sentence):
    return check(sentence, SOURCES, MODEL)[0].verdict


def test_true_sentence_is_supported():
    assert verdict("Coffee sales increased by 15%.") == SUPPORTED


def test_wrong_number_is_a_conflict():
    assert verdict("Coffee sales increased by 25%.") == CONFLICT


def test_flipped_meaning_is_a_conflict():
    assert verdict("The cafe does offer delivery.") == CONFLICT


def test_unrelated_sentence_is_not_found():
    assert verdict("The owner plans to sell franchises.") == NOT_FOUND


def test_decimals_stay_in_one_sentence():
    assert len(split_sentences("Service was rated 4.6 out of 5.")) == 1