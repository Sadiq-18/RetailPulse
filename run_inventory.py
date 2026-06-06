from src.inventory import inventory_recommendation

inventory = inventory_recommendation()

inventory.to_csv(
    "data/processed/inventory_recommendations.csv",
    index=False
)

print(inventory)

print(
    "\n Inventory Recommendations Generated!"
)
