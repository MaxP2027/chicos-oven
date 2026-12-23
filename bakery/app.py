"""Public, read-only pages shared by Flask and the GitHub Pages exporter."""
from flask import Flask, render_template, request

if __package__:
    from . import content
else:  # Also support running python bakery/app.py directly.
    import content

app = Flask(__name__)

PAGES = {
    "home": ("home.html", "South Chicago Bakery", "Explore handmade Quantum Donuts™, pizza and bolillo sandwiches from our family bakery on 83rd Street in South Chicago."),
    "menu": ("menu.html", "Bakery Menu", "Browse the menu and reference prices for donuts, pizza, bolillo sandwiches, coffee and croissants."),
    "donuts": ("donuts.html", "Quantum Donuts™", "Meet our hand-cut, yeast-raised donuts, from chocolate glazed to Cherry Bomb and South Chicago S’mores."),
    "custom-donuts-gallery": ("gallery.html", "Donut Gallery", "Look through Chico’s donut boxes, glazes and toppings for ideas for a custom dozen."),
    "about-us": ("about.html", "Our Story", "How the Perez family brought the neighborhood bakery back to the corner of 83rd and Houston."),
    "contact-us": ("contact.html", "Contact the Bakery", "Find the walk-up window on 83rd Street, call the bakery and get updates from Chico’s Oven."),
    "privacy-policy": ("privacy.html", "Website Privacy", "How this site handles information and links to outside services."),
    "terms-and-conditions": ("terms.html", "Website Terms", "Information about menu prices, availability and third-party orders."),
}


@app.context_processor
def site_details():
    return {
        "shop": content,
        "phone_url": "tel:+1" + content.PHONE.replace("-", ""),
        "page": request.endpoint,
    }


def render_page():
    template, title, description = PAGES[request.endpoint]
    return render_template(template, title=title, description=description)


for endpoint in PAGES:
    path = "/" if endpoint == "home" else f"/{endpoint}"
    app.add_url_rule(path, endpoint, render_page)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
