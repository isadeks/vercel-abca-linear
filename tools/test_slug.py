from slug import slugify_title


def test_basic_title():
    assert slugify_title("Hello World") == "hello-world"


def test_punctuation_and_whitespace():
    assert slugify_title("  Kyoto: A Guide!  ") == "kyoto-a-guide"


def test_unicode_is_transliterated():
    assert slugify_title("Café Déjà Vu") == "cafe-deja-vu"


def test_empty_title():
    assert slugify_title("") == ""
