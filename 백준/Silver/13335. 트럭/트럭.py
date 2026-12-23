from collections import deque

n,w,l = map(int, input().split())
trucks = deque(map(int, input().split()))

bridge = deque() # (트럭 무게, 탈출 시각)
time = 0
cur_w = 0 # 다리 위 하중

while trucks or bridge:
    time += 1

    # 맨 앞 트럭이 다리를 빠져나갈 시간이 되었을 경우
    if bridge and bridge[0][1] == time:
        weight, _ = bridge.popleft()
        cur_w -= weight

    # 다음 트럭이 올라갈 수 있으면 추가
    if trucks and cur_w + trucks[0] <= l:
        truck = trucks.popleft()
        bridge.append((truck, time + w))
        cur_w += truck

print(time)