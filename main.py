from pyscript import display

#The list of variables
restaurant_name = "Quantum delights"
owner_name = "Sean matthew"
year_established = 2023
popular_item_price = 250.00
has_delivery = True
product_names = ["Miso ramen, matcha cake, Chicken curry, Iced Tea, Sparkling Water"]
business_hours = {"Open": "10:30 AM", "Close": "9:00 PM"}
menu_prices = {"Miso ramen": 300.00, "Matcha cake": 150.00, "Chicken curry": 250.00, "Iced Tea": 80.00, "Sparkling Water": 60.00}
common_allergens = ["Gluten", "Soy", "Dairy"]
tax_rate = 0.08
Menu = "Menu"

display(f"Welcome to 🍽️{restaurant_name}!", target="header1")
display(f"Owner: {owner_name}", target="founder")
display(f"Established: {year_established}", target="since")
display(f"Popular Item Price: ₱{popular_item_price}", target="PIP")
display(f"Delivery Available: {'Yes' if has_delivery else 'No'}", target="DA")
display(f"Business Hours: {business_hours['Open']} - {business_hours['Close']}", target="BH")
display(f"Top Products: {', '.join(product_names)}", target="TP")
display(f"Tax Rate: {tax_rate*100}%", target="TX")
display(f" {Menu}", target="menu")
