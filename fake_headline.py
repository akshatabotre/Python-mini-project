# 1- import the random module 

import random

# 2- create subject

subjects = [
    "Shahrukh Khan",
    "Virat Kolhi",
    "Taylore Swift",
    "A Mumbai cat",
    "A group of monkey",
    "Prime minister Modi",
    "Auto rickshaw driver from Delhi"
    ]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "decares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at gate way of India",
    "in Mumbai local",
    "in parliament",
    "during IPL match",
    "at Ganga Ghat",
    "a plate of samosa",
    "at Dubai"
]

# 3 Start the headline generation loop

while True:
    Subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headlines = f"BREAKING NEWS: {Subject} {action} {place_or_thing}"
    print("\n" + headlines)

    user_input = input("\n Do you want another headline? (no/yes)").strip()
    if user_input == "no":
        break

#print good message
print("Thank you for using the headline generator. Have a great day!")