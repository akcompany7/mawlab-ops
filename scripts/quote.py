"""MAWLAB 견적 계산기: 제조사 단가 + 마진(기본 20%)."""
import argparse
from decimal import Decimal, ROUND_HALF_UP

DEFAULT_MARKUP = Decimal("0.20")


def quote(vendor_price, markup=DEFAULT_MARKUP):
    """바이어 견적가 = 제조사 단가 x (1 + 마진). 원 단위로 반올림."""
    price = Decimal(str(vendor_price)) * (1 + Decimal(str(markup)))
    return price.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def main():
    p = argparse.ArgumentParser(description="제조사 단가에 마진을 붙여 견적가 계산")
    p.add_argument("prices", nargs="+", type=float, help="제조사 단가들")
    p.add_argument("--markup", type=float, default=float(DEFAULT_MARKUP),
                   help="마진율 (기본 0.2 = 20%%)")
    a = p.parse_args()
    for v in a.prices:
        print(f"{v:g} -> {quote(v, a.markup)}")


if __name__ == "__main__":
    main()
