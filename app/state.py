import reflex as rx
from typing import TypedDict
import logging


class Product(TypedDict):
    id: int
    name: str
    price: float
    image: str
    category: str
    description: str
    colors: list[str]
    sizes: list[str]
    rating: float


class CartItem(TypedDict):
    id: int
    name: str
    price: float
    image: str
    quantity: int
    color: str
    size: str


class State(rx.State):
    """The main state for the Trikaras e-commerce app."""

    products: list[Product] = [
        {
            "id": 1,
            "name": "Classic Crewneck Tee",
            "price": 29.99,
            "image": "/products/men_tee.jpg",
            "category": "Men",
            "description": "A timeless classic, this crewneck tee is made from premium pima cotton for ultimate comfort.",
            "colors": ["#ffffff", "#000000", "#3b82f6"],
            "sizes": ["S", "M", "L", "XL"],
            "rating": 4.5,
        },
        {
            "id": 2,
            "name": "Slim-Fit Chinos",
            "price": 79.99,
            "image": "/products/men_chinos.jpg",
            "category": "Men",
            "description": "Versatile and stylish, these slim-fit chinos will take you from the office to the weekend.",
            "colors": ["#6b7280", "#111827", "#f3f4f6"],
            "sizes": ["S", "M", "L", "XL", "XXL"],
            "rating": 4.8,
        },
        {
            "id": 3,
            "name": "Flowy Maxi Dress",
            "price": 129.99,
            "image": "/products/women_dress.jpg",
            "category": "Women",
            "description": "Elegant and comfortable, this maxi dress features a beautiful floral print and a flattering silhouette.",
            "colors": ["#ec4899", "#ef4444", "#8b5cf6"],
            "sizes": ["S", "M", "L"],
            "rating": 4.7,
        },
        {
            "id": 4,
            "name": "High-Waisted Jeans",
            "price": 89.99,
            "image": "/products/women_jeans.jpg",
            "category": "Women",
            "description": "A wardrobe essential, these high-waisted jeans offer a perfect fit and a vintage-inspired look.",
            "colors": ["#3b82f6", "#000000"],
            "sizes": ["S", "M", "L", "XL"],
            "rating": 4.6,
        },
        {
            "id": 5,
            "name": "Dinosaur Graphic Tee",
            "price": 19.99,
            "image": "/products/kids_tee.jpg",
            "category": "Kids",
            "description": "Fun and playful, this graphic tee is made from soft, durable cotton your kids will love.",
            "colors": ["#22c55e", "#f59e0b", "#6366f1"],
            "sizes": ["2T", "3T", "4T", "5T"],
            "rating": 4.9,
        },
        {
            "id": 6,
            "name": "Cozy Knit Sweater",
            "price": 49.99,
            "image": "/products/kids_sweater.jpg",
            "category": "Kids",
            "description": "Keep them warm and stylish with this cozy knit sweater, perfect for chilly days.",
            "colors": ["#d1d5db", "#ef4444", "#3b82f6"],
            "sizes": ["2T", "3T", "4T", "5T"],
            "rating": 4.8,
        },
        {
            "id": 7,
            "name": "Men's Hoodie",
            "price": 65.0,
            "image": "/placeholder.svg",
            "category": "Men",
            "description": "A comfortable and stylish hoodie perfect for any casual occasion.",
            "colors": ["#000000", "#6b7280"],
            "sizes": ["S", "M", "L", "XL"],
            "rating": 4.4,
        },
        {
            "id": 8,
            "name": "Women's Blouse",
            "price": 55.0,
            "image": "/placeholder.svg",
            "category": "Women",
            "description": "An elegant blouse suitable for both office and casual wear.",
            "colors": ["#ffffff", "#ec4899"],
            "sizes": ["S", "M", "L"],
            "rating": 4.6,
        },
    ]
    cart: list[CartItem] = []
    selected_product: Product | None = None
    selected_color: str = ""
    selected_size: str = ""
    quantity: int = 1

    @rx.var
    def cart_item_count(self) -> int:
        return sum((item["quantity"] for item in self.cart))

    @rx.var
    def men_products(self) -> list[Product]:
        return [p for p in self.products if p["category"] == "Men"]

    @rx.var
    def women_products(self) -> list[Product]:
        return [p for p in self.products if p["category"] == "Women"]

    @rx.var
    def kids_products(self) -> list[Product]:
        return [p for p in self.products if p["category"] == "Kids"]

    @rx.event
    def select_product(self):
        try:
            product_id_str = self.router.page.params.get("product_id")
            if product_id_str is None:
                self.selected_product = None
                return
            product_id_int = int(product_id_str)
        except (ValueError, TypeError) as e:
            logging.exception(f"Error parsing product_id: {e}")
            self.selected_product = None
            return
        self.selected_product = next(
            (p for p in self.products if p["id"] == product_id_int), None
        )
        if self.selected_product:
            self.selected_color = self.selected_product["colors"][0]
            self.selected_size = self.selected_product["sizes"][0]
            self.quantity = 1
        else:
            self.selected_product = None
            self.selected_color = ""
            self.selected_size = ""
            self.quantity = 1

    @rx.event
    def add_to_cart(self):
        if self.selected_product:
            for i, item in enumerate(self.cart):
                if (
                    item["id"] == self.selected_product["id"]
                    and item["size"] == self.selected_size
                    and (item["color"] == self.selected_color)
                ):
                    self.cart[i]["quantity"] += self.quantity
                    return
            new_item: CartItem = {
                "id": self.selected_product["id"],
                "name": self.selected_product["name"],
                "price": self.selected_product["price"],
                "image": self.selected_product["image"],
                "quantity": self.quantity,
                "color": self.selected_color,
                "size": self.selected_size,
            }
            self.cart.append(new_item)
            yield rx.toast("Item added to cart!", duration=3000)

    @rx.event
    def set_selected_color(self, color: str):
        self.selected_color = color

    @rx.event
    def set_selected_size(self, size: str):
        self.selected_size = size

    @rx.event
    def increment_quantity(self):
        self.quantity += 1

    @rx.event
    def decrement_quantity(self):
        if self.quantity > 1:
            self.quantity -= 1

    @rx.event
    def go_to_product_detail(self, product_id: int):
        return rx.redirect(f"/products/{product_id}")