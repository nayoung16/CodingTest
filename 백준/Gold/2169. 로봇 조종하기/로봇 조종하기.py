'''
왼쪽, 오른쪽, 아래쪽 이동 가능, 위쪽 이동 불가
한 번 탐사한 지역은 탐사 안함
DP로 탐색
'''

n,m = map(int, input().split())
graph = [list(map(int, input().split())) for _ in range(n)]
dp = [[0 for _ in range(m)] for _ in range(n)] # 각 지역의 최대 가치
dp[0][0] = graph[0][0]
result = 0

# 첫번째 행은 오른쪽으로만 이동
for j in range(1,m):
    dp[0][j] = dp[0][j-1] + graph[0][j]

# 두 번째 행부터 탐색 - 왼쪽과 오른쪽 탐색 나누기
for i in range(1,n):
    left = [0] * m
    right = [0] * m

    left[0] = dp[i-1][0] + graph[i][0]
    right[-1] = dp[i-1][-1] + graph[i][-1]
    # 왼쪽 -> 오른쪽
    for j in range(1,m):
        left[j] = max(left[j-1], dp[i-1][j]) + graph[i][j]

    # 오른쪽 -> 왼쪽
    for j in range(m-2,-1,-1):
        right[j] = max(right[j+1], dp[i-1][j]) + graph[i][j]

    for j in range(m):
        dp[i][j] = max(left[j], right[j])

print(dp[n-1][m-1])