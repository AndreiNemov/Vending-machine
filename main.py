import json
import os

import Product
import Vending


def save_data(file, product):
    stats = {}

    if os.path.exists(file):
        try:
            with open(file, "r", encoding="utf-8") as f:
                stats = json.load(f)
            if not isinstance(stats, dict):
                stats = {}
        except (json.JSONDecodeError, OSError):
            stats = {}

    if "products" not in stats:
        stats["products"] = []

    new_product = {
        "name": product.name,
        "price": product.price,
        "menge": product.stock
    }

    stats["products"].append(new_product)

    try:
        with open(file, "w", encoding="utf-8") as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
        return f"Data was saved in  {file}"
    except OSError as e:
        return f"Couldn't save statistics: {e}"


def load(file):
    if os.path.exists(file):
        try:
            with open(file, "r", encoding="utf-8") as f:
                stats = json.load(f)

            if isinstance(stats, dict):
                return stats

        except (json.JSONDecodeError, OSError):
            pass

    return {"products": []}


def main(stats):

    products = []

    for product in stats["products"]:
        products.append(
            Product.Product(
                product["name"],
                product["price"],
                product["menge"]
            )
        )

    g = Vending.Vending(products, change=100)

    while True:
        try:
            print("\nVending machine products")
            print("------------------------")
            
            for i, product in enumerate(products, start=1):
                print(
                    f"[{i}] {product.name} : {product.price} "
                    f"Euro ({product.stock}) available"
                )

            money = int(input("Insert money: "))
            u_num = int(input("Choose product: "))

            result = g.buy(u_num, money)

            print(result)

            with open("data.json", "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "products": [
                            {
                                "name": product.name,
                                "price": product.price,
                                "menge": product.stock
                            }
                            for product in products
                        ]
                    },
                    f,
                    ensure_ascii=False,
                    indent=2
                )

        except ValueError as e:
            print(e)

        except (EOFError, KeyboardInterrupt):
            print("\nВвод прерван.")
            raise SystemExit(0)


if __name__ == "__main__":
    stats = load("data.json")
    main(stats)