def fcfs(processes):
    processes.sort(key=lambda x: x["arrival"])

    current_time = 0
    total_waiting = 0
    total_turnaround = 0

    print("\n========== FCFS Scheduling ==========")
    print("PID\tAT\tBT\tST\tCT\tWT\tTAT")

    for p in processes:
        if current_time < p["arrival"]:
            current_time = p["arrival"]

        start_time = current_time
        completion_time = start_time + p["burst"]
        waiting_time = start_time - p["arrival"]
        turnaround_time = completion_time - p["arrival"]
        total_waiting += waiting_time
        total_turnaround += turnaround_time

        print(
            f'{p["pid"]}\t'
            f'{p["arrival"]}\t'
            f'{p["burst"]}\t'
            f'{start_time}\t'
            f'{completion_time}\t'
            f'{waiting_time}\t'
            f'{turnaround_time}'
        )

        current_time = completion_time

    n = len(processes)

    avg_waiting = total_waiting / n
    avg_turnaround = total_turnaround / n

    print("\n====================================")
    print("Average Waiting Time:", round(avg_waiting, 2))
    print("Average Turnaround Time:", round(avg_turnaround, 2))
    print("\n")
    print("=" * 55)
    print("                 GANTT CHART")
    print("=" * 55)

    gantt = []
    current_time = 0

    for p in processes:
        if current_time < p["arrival"]:
            gantt.append(("IDLE", current_time, p["arrival"]))
            current_time = p["arrival"]

        start_time = current_time
        completion_time = start_time + p["burst"]

        gantt.append((p["pid"], start_time, completion_time))
        current_time = completion_time

    widths = [max(10, len(item[0]) + 4) for item in gantt]

    print("+" + "+".join("-" * w for w in widths) + "+")

    print("|", end="")
    for i, item in enumerate(gantt):
        print(f"{item[0]:^{widths[i]}}|", end="")
    print()

    print("+" + "+".join("-" * w for w in widths) + "+")

    print(f"{gantt[0][1]:<{widths[0] + 1}}", end="")

    for i, item in enumerate(gantt):
        print(f"{item[2]:<{widths[i] + 1}}", end="")
    print()

    print("=" * 55)

print("CPU Scheduling Simulator - FCFS")

n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    print(f"\nProcess P{i+1}")

    arrival = int(input("Enter Arrival Time: "))
    burst = int(input("Enter Burst Time: "))

    processes.append({
        "pid": f"P{i+1}",
        "arrival": arrival,
        "burst": burst
    })

if n > 0:
    fcfs(processes)
else:
    print("Please enter at least one process.")
