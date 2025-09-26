with open(r"D:\code\CD2\task_schedule\tasks.inp", "r") as f:
    lines = f.read().strip().splitlines()

N = int(lines[0].strip())
tasks = []
for i in range(N):
    p, t = map(int, lines[i + 1].split())
    tasks.append([p, t, i + 1])  

for i in range(N - 1):
    best = i
    for j in range(i + 1, N):
        if tasks[j][0] > tasks[best][0]: 
            best = j
        elif tasks[j][0] == tasks[best][0]:
            if tasks[j][1] < tasks[best][1]:  
                best = j
            elif tasks[j][1] == tasks[best][1]:
                if tasks[j][2] < tasks[best][2]:  
                    best = j
    tasks[i], tasks[best] = tasks[best], tasks[i]

with open(r"D:\code\CD2\task_schedule\tasks.out", "w") as f:
    f.write(" ".join(str(task[2]) for task in tasks))
