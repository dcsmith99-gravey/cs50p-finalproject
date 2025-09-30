#Restaurant Roulette

import csv
import os
import random

def main():
    path = "restaurants.csv"
    add_header_if_needed(path)

    while True:

        choice = input("Would you like to add new restaurant [A], pick a random restaurant [R], or quit [Q]? " ).strip().lower()

        if choice == "q":
            break

        elif choice == "a":
            name = input("Enter a restaurant name (or 'q' to quit): ")
            if name.lower() == "q":
                break
            while True:
                try:
                    price = check_price(input("Enter a price ($, $$, $$$ or 'q' to quit): "))
                    if price is None:
                        return
                    break
                except ValueError:
                    print("Invalid. Please enter $, $$, or $$$ or 'q' tp quit.")

            website = check_website(input("Enter website (or 'q' to quit): "))
            if website is None:
                break
            with open("restaurants.csv", "a", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["name", "price", "website"])
                writer.writerow({"name": name, "price": price, "website": website})

        elif choice == 'r':
            rest = pick_random_restaurant(path)
            if rest is None:
                print("No restaurants yet. Add some first!")
            else:
                print(f"Try: {rest['name']} ({rest['price']}) – {rest['website']}")

def add_header_if_needed(path):
    if not os.path.isfile(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "price", "website"])
            writer.writeheader()

def check_website(website):
    website = website.strip()
    if website.lower() == 'q':
        return None
    if website.startswith("http://"):
        website = website.replace("http://", "https://")
    if not website.startswith("https://"):
        website = "https://" + website
    after_https = website[len("https://"):]
    if not after_https.startswith("www."):
        website = "https://www." + after_https
    return website

def check_price(price):
    price = price.strip()
    if price.lower() == "q":
        return None
    if price not in {"$","$$","$$$"}:
        raise ValueError
    return price

def pick_random_restaurant(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return random.choice(rows) if rows else None

if __name__ == "__main__":
    main()
