for _ in range(3):
    n = int(input())
    coins = []
    total = 0

    for _ in range(n):
        price, count = map(int, input().split())
        coins.append((price, count))
        total += price * count

    if total % 2 != 0:
        print(0)
        continue

    half = total // 2

    # 주어진 동전으로 i원을 만들 수 있는지 여부
    # -1 : i원을 만들 수 없음, >= 0 : 현재 종류의 동전이 해당 개수만큼 남아 있음
    dp = [-1] * (half + 1)
    dp[0] = 0

    for price, count in coins:
        for i in range(half+1):
            # 기존에 만들 수 있었던 금액
            if dp[i] >= 0:
                dp[i] = count

            # 기존에 만들 수 없었던 금액
            elif i >= price and dp[i - price] > 0:
                dp[i] = dp[i - price] - 1 # 동전 하나 추가

        if dp[half] >= 0:
            break

    print(1 if dp[half] >= 0 else 0)