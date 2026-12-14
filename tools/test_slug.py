from slug import slugify_title


def test_slugify_title_basic():
    assert slugify_title("Hello World") == "hello-world"


def test_slugify_title_punctuation_and_unicode():
    assert slugify_title("Kyoto: Temples & Tea!") == "kyoto-temples-tea"
    assert slugify_title("Café Déjà Vu") == "cafe-deja-vu"
