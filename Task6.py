
items = {
    "pizza":     {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog":   {"cost": 30, "calories": 200},
    "pepsi":     {"cost": 10, "calories": 100},
    "cola":      {"cost": 15, "calories": 220},
    "potato":    {"cost": 25, "calories": 350}
}

def greedy_algorithm(items: dict, budget: int) -> list[str]:
    """
    Pick item names greedily by descending (calories / cost),
    without exceeding the budget. Each item can be chosen at most once.
    Returns: list of chosen item names.
        Args:
            items: dict of items with 'cost' and 'calories'
            budget: maximum total cost
        Returns: list of chosen item names
    """
    sorted_items = sorted(
        items.items(),
        key=lambda kv: kv[1]["calories"] / kv[1]["cost"],
        reverse=True
    )
    picked, total_cost = [], 0
    for name, data in sorted_items:
        c = data["cost"]
        if total_cost + c <= budget:
            picked.append(name)
            total_cost += c
    return picked

def dynamic_programming(items: dict, budget: int) -> list[str]:
    """
    Compute the optimal set of item names maximizing total calories
    under the given budget. 0/1 knapsack: at most one of each item.
    Returns: list of chosen item names.
        Args:
            items: dict of items with 'cost' and 'calories'
            budget: maximum total cost
        Returns: list of chosen item names
    """
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    cals  = [items[n]["calories"] for n in names]
    n = len(names)

    # Dp[i][w] = max calories using first i items with budget w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        ci, vi = costs[i - 1], cals[i - 1]
        for w in range(budget + 1):
            best = dp[i - 1][w]  # Skip item i-1
            if ci <= w:
                cand = dp[i - 1][w - ci] + vi  # Take item i-1
                if cand > best:
                    best = cand
            dp[i][w] = best
    # Backtrack to find which items were picked
    picked = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            picked.append(names[i - 1])
            w -= costs[i - 1]
    picked.reverse()
    return picked

def totals(pick: list[str]) -> tuple[int, int]:
    ''' Calculate total cost and calories of picked items.
        Args:
            pick: list of chosen item names
        Returns: (total_cost, total_calories)
    '''
    total_cost = sum(items[n]["cost"] for n in pick)
    total_cal  = sum(items[n]["calories"] for n in pick)
    return total_cost, total_cal

if __name__ == "__main__":
    budget = 100

    greedy_pick = greedy_algorithm(items, budget)
    dp_pick     = dynamic_programming(items, budget)

    g_cost, g_cal = totals(greedy_pick)
    d_cost, d_cal = totals(dp_pick)
    print('-' * 40)
    print("Budget:", budget)

    print("\nGreedy algorithm (by calories per cost):")
    print("  Picked names:", greedy_pick)
    print("  Total cost:", g_cost, " Total calories:", g_cal)

    print("\nDynamic programming (optimal):")
    print("  Picked names:", dp_pick)
    print("  Total cost:", d_cost, " Total calories:", d_cal)
    print('-' * 40)