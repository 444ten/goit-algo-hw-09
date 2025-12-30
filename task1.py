import timeit

COINS = [50, 25, 10, 5, 2, 1]
# COINS = [4, 3, 1]

def find_coins_greedy(amount):
    if amount <= 0:
        return {}
    
    result = {}
    remaining_amount = amount
    
    for coin in COINS:
        count = remaining_amount // coin
        if count > 0:
            result[coin] = count
            remaining_amount = remaining_amount % coin
            
    return result

def find_min_coins(amount):
    if amount <= 0:
        return {}

    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if i >= coin:
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
                    coin_used[i] = coin

    result = {}
    current_amount = amount
    
    if dp[amount] == float('inf'):
        return {}
        
    while current_amount > 0:
        coin = coin_used[current_amount]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current_amount -= coin

    return result


def test_algorithms():
    test_amounts = [113, 1000, 5000, 10000]
    
    print(f"{'Amount':<10} | {'Greedy Time (sec)':<20} | {'DP Time (sec)':<20} | {'Results Match?'}")
    print("-" * 75)
    
    for amount in test_amounts:
        greedy_time = timeit.timeit(lambda: find_coins_greedy(amount), number=100)
        greedy_result = find_coins_greedy(amount)
        
        iterations = 100 if amount < 2000 else 10
        dp_time = timeit.timeit(lambda: find_min_coins(amount), number=iterations)
        if iterations != 100:
            dp_time = dp_time * (100 / iterations)
            
        dp_result = find_min_coins(amount)
        
        greedy_count = sum(greedy_result.values())
        dp_count = sum(dp_result.values())
        match = "Yes" if greedy_count == dp_count else "No (Greedy Suboptimal)"
        
        print(f"{amount:<10} | {greedy_time:.6f}{'':<12} | {dp_time:.6f}{'':<12} | {match}")

if __name__ == "__main__":
    print("--- Functional Check ---")

    amount = 113
    # amount = 6

    print(f"Amount: {amount}")
    print(f"Greedy: {find_coins_greedy(amount)}")
    print(f"DP:     {find_min_coins(amount)}")

    print("\n--- Performance Benchmarking ---")
    test_algorithms()