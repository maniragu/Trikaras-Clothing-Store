import reflex as rx
from app.state import State, Product
from app.components.product_card import product_card
from app.components.navigation import navbar
from app.components.footer import footer


def filters_sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.h3(
            "Filters",
            class_name="text-lg font-semibold text-gray-800 mb-6 pb-4 border-b",
        ),
        rx.el.div(
            rx.el.h4("Size", class_name="font-semibold text-gray-700 mb-3"),
            rx.el.div(
                rx.foreach(
                    ["S", "M", "L", "XL", "XXL"],
                    lambda size: rx.el.button(
                        size,
                        class_name="h-10 w-10 border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-100 focus:border-sky-500 focus:ring-2 focus:ring-sky-200",
                    ),
                ),
                class_name="flex flex-wrap gap-2",
            ),
            class_name="mb-8",
        ),
        rx.el.div(
            rx.el.h4("Color", class_name="font-semibold text-gray-700 mb-3"),
            rx.el.div(
                rx.foreach(
                    ["#ffffff", "#000000", "#3b82f6", "#ef4444", "#22c55e", "#f59e0b"],
                    lambda color: rx.el.button(
                        style={"backgroundColor": color},
                        class_name="h-8 w-8 rounded-full border border-gray-200 focus:ring-2 focus:ring-offset-2 focus:ring-sky-500",
                    ),
                ),
                class_name="flex flex-wrap gap-3",
            ),
            class_name="mb-8",
        ),
        rx.el.div(
            rx.el.h4("Price Range", class_name="font-semibold text-gray-700 mb-4"),
            rx.el.input(
                type="range", min="0", max="500", class_name="w-full accent-sky-500"
            ),
            rx.el.div(
                rx.el.span("$0"),
                rx.el.span("$500+"),
                class_name="flex justify-between text-sm text-gray-600 mt-2",
            ),
        ),
        class_name="w-64 space-y-6 sticky top-24 h-fit bg-white p-6 rounded-2xl border border-gray-200 shadow-sm hidden lg:block",
    )


def category_page(title: str, products: list[Product]) -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.el.div(
                rx.el.div(
                    rx.el.h1(title, class_name="text-4xl font-bold text-gray-800"),
                    rx.el.div(
                        rx.el.span("Sort by:", class_name="text-gray-600 font-medium"),
                        rx.el.select(
                            rx.el.option("Newest", value="newest"),
                            rx.el.option("Price: Low to High", value="price_asc"),
                            rx.el.option("Price: High to Low", value="price_desc"),
                            class_name="bg-white border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-sky-500",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    class_name="flex justify-between items-center mb-8",
                ),
                rx.el.div(
                    filters_sidebar(),
                    rx.el.div(
                        rx.foreach(products, product_card),
                        class_name="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-6 flex-1",
                    ),
                    class_name="flex gap-8",
                ),
                class_name="container mx-auto px-4 py-12",
            )
        ),
        footer(),
        class_name="bg-gray-50/50",
    )