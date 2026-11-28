def print_days(current: int, limit: int):
    if limit == 0:
        return
    if current == limit:
        print(f"Day {current}")
        return
    print(f"Day {current}")
    print_days(current + 1, limit)


def ft_count_harvest_recursive() -> None:
    harvest_day: int = int(input("Days until harvest: "))
    if harvest_day == 0:
        print("Harvest time!")
        return
    print_days(1, harvest_day)
    print("Harvest time!")
