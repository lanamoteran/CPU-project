# CPU Schedulig Simulator
# قراءة العمليات من ملف input.txt

def read_processes (filename):
    processes = []

    with open(filename, "r", encoding="utf-8") as file:
      for line in file:
        line = line.strip()

        # تجاهل السطر الفارغ والتعليقات
        if not line or line.startswith("#"):
             continue

        parts = line.split()

        name = parts[0]
        arrival = int(parts[1])
        burst = int(parts[2])
        priority = int(parts[3])

        process = {
            "name": name,
            "arrival": arrival,
            "burst": burst,
            "priority": priority
        }

        processes.append(process)

    return processes
def fcfs(processes):
    processes = sorted(processes, key=lambda p: p["arrival"])

    current_time = 0
    results = []
    gantt = []

    for p in processes :
        if current_time < p["arrival"]:
            current_time = p["arrival"]

        start_time = current_time
        ct = start_time + p["burst"]

        tat = ct - p["arrival"]
        wt = tat - p["burst"]
        rt = start_time - p["arrival"]

        results.append({
            "name": p["name"],
            "CT": ct ,
            "TAT": tat,
            "WT": wt,
            "RT": rt
        })
        gantt.append((p["name"], start_time, ct))
        current_time = ct 
    return results, gantt 
def sjf(processes):
    processes = processes.copy()
    current_time = 0
    results = []
    gantt = []
    completed =[]

    while len(completed) < len(processes):
        available = [
            p for p in processes
            if p not in completed and p["arrival"] <= current_time
        ]
        if not available:
            current_time = min(
                p["arrival"] for p in processes
                if p not in completed
            )
            continue
        p = min(available, key=lambda x: x["burst"])

        start_time = current_time
        ct = start_time + p["burst"]
        tat = ct - p["arrival"]
        wt = tat - p["burst"]
        rt = start_time - p["arrival"]

        results.append({
            "name": p["name"],
            "CT": ct,
            "TAT": tat,
            "WT": wt,
            "RT": rt,
        })

        gantt.append((p["name"], start_time, ct))
        current_time = ct
        completed.append(p)

    return results, gantt 
def print_gantt(gantt):
    if not gantt:
        print("No processes to display")
        return
    width = max(7, max(len(name) for name, start, end in gantt) + 2)

    border = "+" + "+".join("-" * width for _ in gantt) + "+" 
    labels = "|" + "|".join(
        f"{name:^{width}}" for name, start, end in gantt
    ) + "'|"
    times = str(gantt[0][1])
    for name, start, end in gantt:
        times += " " * (width + 1 - len(str(end))) + str(end)

    print(border)
    print(labels)
    print(border)
    print(times)
if __name__ == "__main__":
    processes = read_processes("input.txt")

    for p in processes:
        print (p) 

#FCFS Results
fcfs_results, fcfs_gantt = fcfs([p.copy() for p in processes])

fcfs_wt = sum(p["WT"] for p in fcfs_results) / len(fcfs_results)
fcfs_tat = sum(p["TAT"] for p in fcfs_results) / len(fcfs_results)
fcfs_rt = sum(p["RT"] for p in fcfs_results) / len(fcfs_results)

print("\nFCFS Results")
for r in fcfs_results:
    print (r)

print("\nFCFS Gantt Chart")
print_gantt(fcfs_gantt)

print("\nFCFS Averages:")
print("Average Waiting Time:", fcfs_wt)
print("Average Turnaround Time:", fcfs_tat)
print("Average Response Time:", fcfs_rt)

#SJF Results
sjf_results, sjf_gantt = sjf([p.copy() for p in processes])

sjf_wt = sum(p["WT"] for p in sjf_results) / len(sjf_results)
sjf_tat = sum(p["TAT"] for p in sjf_results) / len(sjf_results)
sjf_rt = sum(p["RT"] for p in sjf_results) / len(sjf_results)

print("\nSJF Results")
for r in sjf_results:
    print (r)

print("\nSJF Gantt Chart")
print_gantt(sjf_gantt)

print("\nSJF Averages:")
print("Average Waiting Time:", sjf_wt)
print("Average Turnaround Time:", sjf_tat)
print("Average Response Time:", sjf_rt)

# Comparison
print("\n===== FCFS vs SJF Comparison =====")
print("Waiting Time:")
print("FCFS:", fcfs_wt, "| SJF:", sjf_wt)

print("Turnaround Time:")
print("FCFS:", fcfs_tat, "| SJF:", sjf_tat)

print("Response Time:")
print("FCFS:", fcfs_rt, "| SJF:", sjf_rt)
