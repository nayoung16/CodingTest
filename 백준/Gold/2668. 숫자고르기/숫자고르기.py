'''
기존 코드) 시간 초과 - 현재 숫자 이후의 모든 숫자를 탐색
개선 코드) 다음에 탐색할 숫자를 고르고 탐색
'''

n = int(input())
graph = [[i for i in range(1,n+1)],[]]
for _ in range(n):
    a = int(input())
    graph[1].append(a)

result = 0 # 뽑힌 정수의 최대 개수
result_set = set()

def dfs(node):
    global result, result_set

    # 두 집합이 같으면 정답에 추가
    if set(node[1]) == set(node[2]):
        result_set.update(node[1])
        result = len(result_set)
        return

    # 다음에 선택해야 하는 숫자의 인덱스
    # (1,3) 이면 첫번째 줄에서 3 찾아야함
    i = graph[1][node[0]] - 1

    # 이미 선택한 숫자이면 탐색 종료
    if graph[0][i] in node[1]:
        return

    new_node = [i, node[1][:], node[2][:]]
    new_node[1].append(graph[0][i])
    new_node[2].append(graph[1][i])
    
    dfs(new_node)
        

# 탐색하면서 가능한 조합 찾기
for i in range(n):
    node = [i, [graph[0][i]], [graph[1][i]]]
    dfs(node)

print(result)
for num in sorted(result_set):
    print(num)