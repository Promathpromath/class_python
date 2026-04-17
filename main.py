class CoffeeOrder:
    # Константы цен и лимитов (атрибуты класса)
    BASE_PRICES: dict[str, float] = {
        "espresso": 200.0,
        "americano": 250.0,
        "latte": 300.0,
        "cappuccino": 320.0
    }
    SIZE_MULTIPLIERS: dict[str, float] = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4
    }
    MILK_PRICES: dict[str, float] = {
        "none": 0.0,
        "whole": 30.0,
        "skim": 30.0,
        "oat": 60.0,
        "soy": 50.0
    }

    SYRUP_PRICE: float = 40.0
    ICE_PRICE: float = 0.2
    MAX_SUGAR: int = 5
    MAX_SYRUPS: int = 4

    ALLOWED_BASES: tuple[str, ...] = tuple(BASE_PRICES.keys())
    ALLOWED_SIZES: tuple[str, ...] = tuple(SIZE_MULTIPLIERS.keys())
    ALLOWED_MILKS: tuple[str, ...] = tuple(MILK_PRICES.keys())

    def __init__(
        self,
        base: str,
        size: str,
        milk: str = "none",
        syrups: tuple[str, ...] = (),
        sugar: int = 0,
        iced: bool = False,
    ) -> None:
        self._validate_base(base)
        self._validate_size(size)
        self._validate_milk(milk)
        self._validate_syrups(syrups)
        self._validate_sugar(sugar)

        self.base = base
        self.size = size
        self.milk = milk
        self.syrups = syrups
        self.sugar = sugar
        self.iced = iced

        # Цена рассчитывается строго в конце инициализации
        self.price = self._calculate_price()

    @classmethod
    def _validate_base(cls, base: str) -> None:
        if not base or base not in cls.ALLOWED_BASES:
            raise ValueError(f"Некорректная база: '{base}'. Допустимые значения: {cls.ALLOWED_BASES}")

    @classmethod
    def _validate_size(cls, size: str) -> None:
        if not size or size not in cls.ALLOWED_SIZES:
            raise ValueError(f"Некорректный размер: '{size}'. Допустимые значения: {cls.ALLOWED_SIZES}")

    @classmethod
    def _validate_milk(cls, milk: str) -> None:
        if milk not in cls.ALLOWED_MILKS:
            raise ValueError(f"Некорректный тип молока: '{milk}'. Допустимые значения: {cls.ALLOWED_MILKS}")

    @classmethod
    def _validate_syrups(cls, syrups: tuple[str, ...]) -> None:
        if not isinstance(syrups, tuple):
            raise TypeError("Сиропы должны быть переданы в виде кортежа (tuple)")
        if len(syrups) > cls.MAX_SYRUPS:
            raise ValueError(f"Слишком много сиропов: {len(syrups)}. Максимум: {cls.MAX_SYRUPS}")

    @classmethod
    def _validate_sugar(cls, sugar: int) -> None:
        if not isinstance(sugar, int) or sugar < 0 or sugar > cls.MAX_SUGAR:
            raise ValueError(f"Некорректное количество сахара: {sugar}. Допустимый диапазон: 0-{cls.MAX_SUGAR}")

    def _calculate_price(self) -> float:
        base_cost = self.BASE_PRICES[self.base]
        size_multiplier = self.SIZE_MULTIPLIERS[self.size]
        milk_cost = self.MILK_PRICES[self.milk]
        syrup_cost = len(self.syrups) * self.SYRUP_PRICE
        ice_cost = self.ICE_PRICE if self.iced else 0.0
        return (base_cost * size_multiplier) + milk_cost + syrup_cost + ice_cost

    @property
    def description(self) -> str:
        parts: list[str] = []
        parts.append(f"{self.size} {self.base} /")

        if self.milk != "none":
            parts.append(f"with {self.milk} milk")

        if self.syrups:
            syrup_str = " ".join(f"+{s}" for s in self.syrups)
            parts.append(syrup_str)

        if self.iced:
            parts.append("(iced)")

        if self.sugar > 0:
            parts.append(f"{self.sugar} tsp sugar")

        result = " ".join(parts)
        return result if result else f"Цена заказа: {self.price:.2f}"

    def __str__(self) -> str:
        return self.description


if __name__ == "__main__":
    # Базовый заказ с несколькими опциями
    order = CoffeeOrder(
        base="latte",
        size="large",
        milk="oat",
        syrups=("vanilla", "caramel"),
        sugar=2,
        iced=True,
    )

    # Проверка правильности типов
    assert isinstance(order.base, str)
    assert isinstance(order.size, str)
    assert isinstance(order.milk, str)
    assert isinstance(order.syrups, tuple)
    assert isinstance(order.sugar, int)
    assert isinstance(order.iced, bool)
    assert isinstance(order.price, float)

    # Проверка непустой цены
    assert order.price > 0, "Цена должна быть больше нуля"

    # Проверка наличия опций в объекте
    assert order.milk == "oat"
    assert "vanilla" in order.syrups
    assert "caramel" in order.syrups
    assert order.sugar == 2
    assert order.iced is True

    print("Все проверки успешно пройдены.")
    print("=== ЗАКАЗ ===")
    print(f"Описание: {order.description}")
    print(f"Цена: {order.price:.2f} руб.")
