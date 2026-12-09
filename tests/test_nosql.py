
from src.nosql.nosql import parse_catalog, print_catalog


def test_catalog_round_trip():
    original = [
        {
            "product_id": "2000",
            "category": "eletronicos",
            "brand": "acme",
            "price": "199.90",
            "title": "Monitor"
        }
    ]

    parsed = parse_catalog(original)
    printed = print_catalog(parsed)
    reparsed = parse_catalog(printed)

    assert reparsed == parsed
    assert isinstance(reparsed[0]["product_id"], int)
    assert isinstance(reparsed[0]["price"], float)
    assert list(reparsed[0].keys()) == [
        "product_id",
        "category",
        "brand",
        "price",
        "title"
    ]