import reflex as rx
from app.state import State
from app.components.navigation import navbar
from app.components.footer import footer
from app.components.product_card import product_card


def product_detail_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.cond(
                State.selected_product,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.image(
                                src=State.selected_product["image"],
                                class_name="w-full h-auto object-cover rounded-2xl shadow-lg",
                            ),
                            class_name="lg:w-3/5",
                        ),
                        rx.el.div(
                            rx.el.h1(
                                State.selected_product["name"],
                                class_name="text-4xl font-bold text-gray-900",
                            ),
                            rx.el.p(
                                f"${State.selected_product['price']:.2f}",
                                class_name="text-3xl font-semibold text-sky-600 mt-2",
                            ),
                            rx.el.div(
                                rx.icon(
                                    "star",
                                    fill="gold",
                                    stroke_width=1,
                                    class_name="text-yellow-400 h-5 w-5",
                                ),
                                rx.el.span(
                                    f"{State.selected_product['rating']} / 5",
                                    class_name="ml-2 text-gray-600",
                                ),
                                class_name="flex items-center mt-4",
                            ),
                            rx.el.p(
                                State.selected_product["description"],
                                class_name="mt-6 text-gray-700 leading-relaxed",
                            ),
                            rx.el.div(
                                rx.el.h3(
                                    "Color",
                                    class_name="font-semibold text-gray-800 mb-3",
                                ),
                                rx.el.div(
                                    rx.foreach(
                                        State.selected_product["colors"],
                                        lambda color: rx.el.button(
                                            on_click=lambda: State.set_selected_color(
                                                color
                                            ),
                                            style={"backgroundColor": color},
                                            class_name=rx.cond(
                                                State.selected_color == color,
                                                "h-8 w-8 rounded-full border-2 border-sky-500 ring-2 ring-offset-2 ring-sky-500",
                                                "h-8 w-8 rounded-full border border-gray-200",
                                            ),
                                        ),
                                    ),
                                    class_name="flex gap-3",
                                ),
                                class_name="mt-8",
                            ),
                            rx.el.div(
                                rx.el.h3(
                                    "Size",
                                    class_name="font-semibold text-gray-800 mb-3",
                                ),
                                rx.el.div(
                                    rx.foreach(
                                        State.selected_product["sizes"],
                                        lambda size: rx.el.button(
                                            size,
                                            on_click=lambda: State.set_selected_size(
                                                size
                                            ),
                                            class_name=rx.cond(
                                                State.selected_size == size,
                                                "h-10 px-4 border bg-sky-500 text-white border-sky-500 rounded-lg text-sm font-semibold",
                                                "h-10 px-4 border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-100",
                                            ),
                                        ),
                                    ),
                                    class_name="flex flex-wrap gap-3",
                                ),
                                class_name="mt-6",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.el.button(
                                        rx.icon("minus", class_name="h-4 w-4"),
                                        on_click=State.decrement_quantity,
                                        class_name="p-2 border rounded-l-lg hover:bg-gray-100",
                                    ),
                                    rx.el.span(
                                        State.quantity,
                                        class_name="px-4 py-2 border-t border-b font-semibold",
                                    ),
                                    rx.el.button(
                                        rx.icon("plus", class_name="h-4 w-4"),
                                        on_click=State.increment_quantity,
                                        class_name="p-2 border rounded-r-lg hover:bg-gray-100",
                                    ),
                                    class_name="flex items-center",
                                ),
                                rx.el.button(
                                    "Add to Cart",
                                    rx.icon("shopping-cart", class_name="mr-2 h-5 w-5"),
                                    on_click=State.add_to_cart,
                                    class_name="flex-1 flex items-center justify-center bg-sky-500 text-white font-semibold px-6 py-3 rounded-xl text-base shadow-[0px_4px_8px_rgba(14,165,233,0.2)] hover:bg-sky-600 transition-all",
                                ),
                                class_name="mt-8 flex gap-4",
                            ),
                            class_name="lg:w-2/5 flex flex-col justify-center",
                        ),
                        class_name="container mx-auto px-4 py-16 flex flex-col lg:flex-row gap-16",
                    ),
                    rx.el.p(
                        "Product not found. Please return to the homepage.",
                        class_name="text-center py-20",
                    ),
                ),
            )
        ),
        footer(),
        class_name="bg-white",
    )