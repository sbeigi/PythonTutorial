from dataclasses import dataclass, field


@dataclass(frozen=True)
class Product:
    sku: str
    unit_price: int

    def __post_init__(self) -> None:
        if self.unit_price < 0:
            raise ValueError("Price cannot be negative")


@dataclass(frozen=True)
class OrderLine:
    product: Product
    quantity: int

    def __post_init__(self) -> None:
        if self.quantity < 1:
            raise ValueError("Quantity must be positive")


@dataclass
class Order:
    lines: list[OrderLine] = field(default_factory=list)

    def total(self) -> int:
        return sum(line.product.unit_price * line.quantity for line in self.lines)


class Inventory:
    def __init__(self, stock: dict[str, int]) -> None:
        self.stock = stock.copy()

    def reserve(self, order: Order) -> bool:
        required: dict[str, int] = {}
        for line in order.lines:
            sku = line.product.sku
            required[sku] = required.get(sku, 0) + line.quantity

        if any(self.stock.get(sku, 0) < quantity for sku, quantity in required.items()):
            return False

        for sku, quantity in required.items():
            self.stock[sku] -= quantity
        return True


def main() -> None:
    pen = Product("PEN", 250)
    order = Order([OrderLine(pen, 2), OrderLine(pen, 1)])
    inventory = Inventory({"PEN": 4})
    print(order.total())
    print(inventory.reserve(order), inventory.stock)
    print(inventory.reserve(order), inventory.stock)


if __name__ == "__main__":
    main()
