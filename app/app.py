import reflex as rx
from app.state import State
from app.pages.home import home_page
from app.pages.category_page import category_page
from app.pages.product_detail_page import product_detail_page


def index() -> rx.Component:
    return home_page()


def men_page() -> rx.Component:
    return category_page(title="Men's Collection", products=State.men_products)


def women_page() -> rx.Component:
    return category_page(title="Women's Collection", products=State.women_products)


def kids_page() -> rx.Component:
    return category_page(title="Kids' Collection", products=State.kids_products)


@rx.page(route="/products/[product_id]", on_load=State.select_product)
def p_details() -> rx.Component:
    return product_detail_page()


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)
app.add_page(men_page, route="/products/men")
app.add_page(women_page, route="/products/women")
app.add_page(kids_page, route="/products/kids")