from slug import slugify_title


def test_basic_title():
    assert slugify_title("Hello World") == "hello-world"


def test_punctuation_and_whitespace():
    assert slugify_title("  Kyoto: A Travel Guide!  ") == "kyoto-a-travel-guide"


def test_unicode_is_transliterated():
    assert slugify_title("Café Crème in Zürich") == "cafe-creme-in-zurich"


def test_empty_title():
    assert slugify_title("") == ""
