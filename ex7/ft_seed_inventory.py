def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_cap: str = seed_type.capitalize()
    if unit == "area":
        print(f"{seed_cap} seeds: covers {quantity} square meters")
    elif unit == "grams":
        print(f"{seed_cap} seeds: {quantity} grams total")
    elif unit == "packets":
        print(f"{seed_cap} seeds: {quantity} packets available")
    else:
        print("Unknown unit type")
