import reflex as rx
from app.state import State
from app.components.product_card import product_card
from app.components.navigation import navbar
from app.components.footer import footer


def hero_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.h1(
                "Elevate Your Style",
                class_name="text-4xl md:text-6xl font-extrabold text-gray-900 leading-tight",
            ),
            rx.el.p(
                "Discover curated collections for men, women, and kids. Quality apparel for every occasion.",
                class_name="mt-4 max-w-xl text-lg text-gray-600",
            ),
            rx.el.a(
                rx.el.button(
                    "Shop New Arrivals",
                    rx.icon("arrow-right", class_name="ml-2 h-5 w-5"),
                    class_name="mt-8 flex items-center bg-sky-500 text-white font-semibold px-8 py-4 rounded-full text-lg shadow-[0px_6px_12px_rgba(14,165,233,0.3)] hover:bg-sky-600 hover:shadow-[0px_8px_16px_rgba(14,165,233,0.3)] transition-all duration-300 transform hover:-translate-y-1",
                ),
                href="/products/all",
            ),
            class_name="container mx-auto px-4 py-24 text-center",
        ),
        class_name="bg-gradient-to-b from-sky-50 to-white",
    )


def collection_card(title: str, image_src: str, href: str) -> rx.Component:
    return rx.el.a(
        rx.image(
            src=image_src,
            class_name="absolute inset-0 w-full h-full object-cover group-hover:scale-110 transition-transform duration-500",
        ),
        rx.el.div(
            class_name="absolute inset-0 bg-black/40 group-hover:bg-black/50 transition-colors"
        ),
        rx.el.div(
            rx.el.h2(title, class_name="text-3xl font-bold text-white"),
            rx.el.div(
                "Shop Now",
                rx.icon("arrow_right", class_name="ml-2"),
                class_name="mt-2 inline-flex items-center text-white font-semibold opacity-0 group-hover:opacity-100 transition-opacity",
            ),
            class_name="relative z-10 p-8",
        ),
        href=href,
        class_name="relative group flex items-end justify-start aspect-[4/3] md:aspect-square rounded-2xl overflow-hidden shadow-lg",
    )


def featured_collections() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Featured Collections",
                class_name="text-3xl font-bold text-gray-800 text-center mb-12",
            ),
            rx.el.div(
                collection_card(
                    "Men's Collection", "/products/men_chinos.jpg", "/products/men"
                ),
                collection_card(
                    "Women's Style", "/products/women_dress.jpg", "/products/women"
                ),
                collection_card(
                    "Kids' Corner", "/products/kids_sweater.jpg", "/products/kids"
                ),
                class_name="grid md:grid-cols-3 gap-8",
            ),
            class_name="container mx-auto px-4 py-20",
        )
    )


def home_page() -> rx.Component:
    return rx.el.div(navbar(), hero_section(), featured_collections(), footer())