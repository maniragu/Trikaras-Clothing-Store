import reflex as rx
from app.state import State, Product


def product_card(product: Product) -> rx.Component:
    return rx.el.div(
        rx.el.a(
            rx.el.div(
                rx.image(
                    src=product["image"],
                    class_name="w-full h-full object-cover object-center group-hover:scale-105 transition-transform duration-300",
                ),
                rx.el.div(
                    rx.icon("heart", class_name="h-5 w-5 text-white"),
                    class_name="absolute top-4 right-4 bg-black/30 p-2 rounded-full cursor-pointer hover:bg-black/50 transition-colors",
                ),
                class_name="relative w-full aspect-[3/4] bg-gray-100 rounded-2xl overflow-hidden",
            ),
            rx.el.div(
                rx.el.h3(
                    product["name"], class_name="font-semibold text-gray-800 truncate"
                ),
                rx.el.p(
                    f"${product['price']:.2f}", class_name="font-bold text-sky-600"
                ),
                class_name="mt-4",
            ),
            href=f"/products/{product['id']}",
        ),
        class_name="group bg-white rounded-2xl p-4 shadow-[0px_1px_3px_rgba(0,0,0,0.08)] hover:shadow-[0px_4px_8px_rgba(0,0,0,0.1)] transition-shadow duration-300",
    )