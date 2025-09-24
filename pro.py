print("🎉 Welcome to Personalized Event Planner & Cost Calculator 🎉\n")


name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")

print(f"\nHello {name}! Let's plan your event.\n")


event_type = input("Enter event type (Birthday / Wedding / Party): ")
guests = int(input("Enter number of guests: "))

print("\nMenu options (cost per guest):")
print("1. Basic - ₹200")
print("2. Standard - ₹400")
print("3. Premium - ₹600")

menu_choice = input("Enter menu option number: ")

print("\nDecoration options (flat cost):")
print("1. Simple - ₹1000")
print("2. Elegant - ₹3000")
print("3. Luxury - ₹5000")

decoration_choice = input("Enter decoration option number: ")

if menu_choice == "1":
    menu_cost = 200 * guests
elif menu_choice == "2":
    menu_cost = 400 * guests
elif menu_choice == "3":
    menu_cost = 600 * guests
else:
    menu_cost = 0


if decoration_choice == "1":
    decoration_cost = 1000
elif decoration_choice == "2":
    decoration_cost = 3000
elif decoration_choice == "3":
    decoration_cost = 5000
else:
    decoration_cost = 0

total_cost = menu_cost + decoration_cost


print("\n📝 Event Summary 📝")
print(f"Planner: {name}")
print(f"Event Type : {event_type}")
print(f"Number of Guests : {guests}")
print(f"Menu Cost       : ₹{menu_cost}")
print(f"Decoration Cost : ₹{decoration_cost}")
print(f"Total Estimated Cost : ₹{total_cost}")


print(f"\n{name}, your {event_type} event is planned! Enjoy and have a fantastic day! 🎉")