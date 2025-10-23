import reflex as rx


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("shopping-bag", class_name="h-8 w-8 text-sky-500"),
                        rx.el.span(
                            "Trikaras", class_name="text-2xl font-bold text-gray-800"
                        ),
                        class_name="flex items-center gap-2 mb-4",
                    ),
                    rx.el.p(
                        "Your one-stop shop for modern and stylish clothing for the whole family.",
                        class_name="text-gray-600 max-w-sm",
                    ),
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h3("Shop", class_name="font-semibold text-gray-800 mb-4"),
                        rx.el.a(
                            "Men",
                            href="/products/men",
                            class_name="text-gray-600 hover:text-sky-500 block mb-2",
                        ),
                        rx.el.a(
                            "Women",
                            href="/products/women",
                            class_name="text-gray-600 hover:text-sky-500 block mb-2",
                        ),
                        rx.el.a(
                            "Kids",
                            href="/products/kids",
                            class_name="text-gray-600 hover:text-sky-500 block",
                        ),
                        class_name="w-full",
                    ),
                    rx.el.div(
                        rx.el.h3(
                            "About", class_name="font-semibold text-gray-800 mb-4"
                        ),
                        rx.el.a(
                            "Our Story",
                            href="#",
                            class_name="text-gray-600 hover:text-sky-500 block mb-2",
                        ),
                        rx.el.a(
                            "Careers",
                            href="#",
                            class_name="text-gray-600 hover:text-sky-500 block mb-2",
                        ),
                        rx.el.a(
                            "Press",
                            href="#",
                            class_name="text-gray-600 hover:text-sky-500 block",
                        ),
                        class_name="w-full",
                    ),
                    rx.el.div(
                        rx.el.h3("Help", class_name="font-semibold text-gray-800 mb-4"),
                        rx.el.a(
                            "Contact Us",
                            href="#",
                            class_name="text-gray-600 hover:text-sky-500 block mb-2",
                        ),
                        rx.el.a(
                            "Shipping",
                            href="#",
                            class_name="text-gray-600 hover:text-sky-500 block mb-2",
                        ),
                        rx.el.a(
                            "Returns",
                            href="#",
                            class_name="text-gray-600 hover:text-sky-500 block",
                        ),
                        class_name="w-full",
                    ),
                    class_name="grid grid-cols-2 md:grid-cols-3 gap-8 w-full md:w-1/2",
                ),
                class_name="grid md:grid-cols-2 gap-12",
            ),
            rx.el.div(
                rx.el.p(
                    "© 2024 Trikaras. All rights reserved.",
                    class_name="text-sm text-gray-500",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.icon(
                            "instagram",
                            class_name="h-5 w-5 text-gray-500 hover:text-sky-500",
                        ),
                        href="#",
                    ),
                    rx.el.a(
                        rx.icon(
                            "facebook",
                            class_name="h-5 w-5 text-gray-500 hover:text-sky-500",
                        ),
                        href="#",
                    ),
                    rx.el.a(
                        rx.icon(
                            "twitter",
                            class_name="h-5 w-5 text-gray-500 hover:text-sky-500",
                        ),
                        href="#",
                    ),
                    class_name="flex items-center gap-6",
                ),
                class_name="mt-12 pt-8 border-t border-gray-200 flex justify-between items-center",
            ),
            class_name="container mx-auto px-4 py-12",
        ),
        class_name="bg-gray-50",
    )