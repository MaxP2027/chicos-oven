"""Shared copy for the bakery and the static export.

Menu prices are a snapshot of the published Slice menu, not a live quote.
Review these together with the renovation notice before reopening.
"""

PHONE = "773-756-2328"
ADDRESS = "3023 E 83rd Street"
LOCALITY = "Chicago, IL 60617"
RENOVATING = True

LINKS = {
    "updates": "https://lp.constantcontactpages.com/sl/5KUjydF/QuantumTime",
    "instagram": "https://www.instagram.com/chicos_oven/",
    "directions": "https://www.google.com/maps/search/?api=1&query=3023+E+83rd+St+Chicago+IL+60617",
    "ios": "https://apps.apple.com/us/app/chicos-oven/id6450916992",
    "android": "https://play.google.com/store/apps/details?id=com.chownow.chicosoven",
}

PARTNERS = (
    ("ChowNow", "Pickup and delivery", "https://order.chownow.com/order/32380/locations/48139?add_cn_ordering_class=true"),
    ("Slice", "Pickup", "https://slicelife.com/restaurants/il/chicago/60617/chico-s-oven/menu"),
    ("DoorDash", "Delivery and pickup", "https://www.doordash.com/store/chico%27s-oven-chicago-24446295/"),
)

PRESS = (
    ("South Side Weekly", "Best Donut Shop", "https://southsideweekly.com/best-donut-shop-chicos-oven/"),
    ("WTTW", "The return of pan bolillo", "https://news.wttw.com/2021/12/11/chico-s-oven-brings-bolillo-back-bush"),
    ("CBS Chicago", "Why Quantum Donuts?", "https://www.cbsnews.com/chicago/news/south-chicago-quantum-computing-campus-chicos-oven-quantum-donuts/"),
)

# Each photo stem also identifies a flavor in the gallery and on the home page.
FLAVORS = {
    "chocolate": ("Chocolate Glazed", "Our family’s chocolate glaze dates back to 1984, at Dad’s bakery, Cristy’s."),
    "cherry": ("Cherry Bomb", "Cherry glaze with a dab of cream cheese and a maraschino cherry."),
    "peanut": ("Peanut Overload", "Peanuts, peanut butter chips and chocolate shavings over chocolate glaze and cream."),
    "smores": ("South Chicago S’mores", "Roasted marshmallow, graham cracker crumbs and curls of chocolate."),
    "glaze": ("The Glaze", "A light coat of glaze over our yeast-raised ring."),
    "strawberry": ("Strawberry Glaze", "Real strawberries give this glaze its rosy color."),
    "cinnamon": ("Classic Sugar Cinnamon", "A crisp dusting of cinnamon sugar on a soft, golden donut."),
    "blueberry": ("The Blue Brother", "Blueberry glaze with a fresh blueberry on top."),
    "worms": ("Dirts and Worms", "Crushed chocolate cookies and gummy worms on chocolate glaze."),
}

MENU = {
    "donuts": {
        "name": "Quantum Donuts™",
        "photo": "smores",
        "description": "Yeast-raised, cut by hand and finished with fruit glazes, chocolate or cinnamon sugar.",
        "items": (
            ("Single donut", "2.89"),
            ("Half dozen", "17.99"),
            ("Dozen", "29.99"),
            ("Custom dozen", "49.99"),
            ("Q-Bits donut holes", "3.99"),
            ("Beignets, three per order", "3.99"),
        ),
    },
    "pizza": {
        "name": "Pizza",
        "photo": "pizza",
        "description": "We cold-ferment our dough with Italian 00 flour for a chewy crust. Choose a slice or a whole pie.",
        "items": (
            ("By the slice", "4.00"),
            ("Cheese", "15.95"),
            ("Pepperoni", "17.95"),
            ("Sausage", "17.95"),
            ("Buffalo chicken", "20.85"),
        ),
    },
    "bolillos": {
        "name": "Bolillo sandwiches",
        "photo": "bolillo",
        "description": "Our Mexican rolls come out of the family oven with a thin, crisp crust and a soft center.",
        "items": (
            ("Ham and provolone", "8.49"),
            ("Turkey", "8.49"),
            ("Roasted portobello", "8.99"),
            ("East Side Italian", "10.99"),
        ),
    },
    "drinks": {
        "name": "Coffee & extras",
        "photo": "assortment",
        "description": "We grind and brew our coffee in the shop. Pair it with a plain, chocolate or almond croissant.",
        "items": (
            ("Hot coffee", "2.25"),
            ("Iced coffee", "3.99"),
            ("Iced tea quencher", "4.29"),
            ("Soda or water", "1.00"),
            ("Croissant", "2.89"),
        ),
    },
}
