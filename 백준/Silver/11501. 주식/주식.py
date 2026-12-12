T = int(input())
for _ in range(T):
    day = int(input())
    prices = list(map(int, input().split()))
    result = 0
    n = len(prices)
    dp = [0 for _ in range(n)] # 내 뒤에 나오는 값들 중 가장 큰 값
    dp[-1] = prices[-1]
    for i in range(n-2,-1,-1):
        dp[i] = max(prices[i], dp[i+1])
        result += dp[i] - prices[i]
    print(result)
