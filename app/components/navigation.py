import reflex as rx
from app.state import State


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.nav(
            rx.el.div(
                rx.el.a(
                    rx.el.div(
                        rx.icon("shopping-bag", class_name="h-6 w-6 text-sky-500"),
                        rx.el.span(
                            "Trikaras", class_name="text-xl font-bold text-gray-800"
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    href="/",
                ),
                class_name="flex items-center",
            ),
            rx.el.div(
                rx.el.a(
                    "Men",
                    href="/products/men",
                    class_name="text-gray-600 hover:text-sky-500 font-medium transition-colors",
                ),
                rx.el.a(
                    "Women",
                    href="/products/women",
                    class_name="text-gray-600 hover:text-sky-500 font-medium transition-colors",
                ),
                rx.el.a(
                    "Kids",
                    href="/products/kids",
                    class_name="text-gray-600 hover:text-sky-500 font-medium transition-colors",
                ),
                class_name="hidden md:flex items-center gap-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.input(
                        placeholder="Search products...",
                        class_name="w-full bg-transparent focus:outline-none placeholder-gray-500 text-sm",
                    ),
                    rx.icon("search", class_name="h-5 w-5 text-gray-500"),
                    class_name="flex items-center gap-2 bg-gray-100/80 px-4 py-2 rounded-full w-full max-w-xs",
                ),
                rx.el.div(
                    rx.icon("shopping-cart", class_name="h-6 w-6 text-gray-600"),
                    rx.cond(
                        State.cart_item_count > 0,
                        rx.el.span(
                            State.cart_item_count,
                            class_name="absolute -top-2 -right-2 bg-sky-500 text-white text-xs font-bold rounded-full h-5 w-5 flex items-center justify-center",
                        ),
                        None,
                    ),
                    class_name="relative cursor-pointer",
                ),
                rx.el.button(
                    rx.icon("menu", class_name="h-6 w-6"), class_name="md:hidden"
                ),
                class_name="flex items-center gap-4",
            ),
            class_name="flex items-center justify-between container mx-auto px-4 h-full",
        ),
        class_name="sticky top-0 z-50 bg-white/70 backdrop-blur-md h-20 border-b border-gray-200 shadow-[0px_4px_8px_rgba(0,0,0,0.04)]",
    )