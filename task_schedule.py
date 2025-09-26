with open(r"D:\code\CD2\task_schedule\tasks.inp", "r") as f:
    lines = f.read().strip().splitlines()

N = int(lines[0].strip())
tasks = []
for i in range(N):
    p, t = map(int, lines[i + 1].split())
    tasks.append((p, t, i + 1))

tasks_sorted = sorted(tasks, key=lambda x: (-x[0], x[1], x[2]))

with open(r"D:\code\CD2\task_schedule\tasks.out", "w") as f:
    f.write(" ".join(str(task[2]) for task in tasks_sorted))
