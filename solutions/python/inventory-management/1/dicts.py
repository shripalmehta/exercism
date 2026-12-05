"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element."""
    inventory = {}

    for item in items:
        inventory[item] = inventory.get(item, 0) + 1

    return inventory


def add_items(inventory, items):
    """Add or increment items in inventory."""
    for item in items:
        inventory[item] = inventory.get(item, 0) + 1

    return inventory


def decrement_items(inventory, items):
    for item in items:
        if item in inventory and inventory[item] > 0:
            inventory[item] -= 1

    return inventory
    

def remove_item(inventory, item):
    """Remove item from inventory if present."""
    inventory.pop(item, None)
    return inventory


def list_inventory(inventory):
    """Return all inventory items with a count greater than 0."""
    return [
        (item, count)
        for item, count in inventory.items()
        if count > 0
    ]