import random
import os
from supabase import create_client
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Connect to Supabase
supabase = create_client(
    os.environ.get("SUPABASE_URL"),
    os.environ.get("SUPABASE_PUBLISHABLE_KEY")
)


print("Hello World!")
product_name = input("What product do you sell: ")
print("New Product: " + product_name)
cost = random.randint(5,100)
print(product_name + " costs " + str(cost))


# Insert product into database
print("Welcome to the Product Database!")


response = supabase.table("products").insert({
    "product_name": product_name,
    "cost": cost
}).execute()


print(f"{product_name} has been saved!")
