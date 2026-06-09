# ==========================================
# FCFS (First Come First Serve)
# ==========================================

def fcfs(processes):

    if not processes:
        return empty_result()

    processes = sorted(
        processes,
        key=lambda x: x["arrival"]
    )

    current_time = 0

    execution_order = []

    total_waiting = 0
    total_turnaround = 0

    result = []

    for p in processes:

        if current_time < p["arrival"]:
            current_time = p["arrival"]

        start_time = current_time

        waiting_time = start_time - p["arrival"]

        current_time += p["burst"]

        completion_time = current_time

        turnaround_time = completion_time - p["arrival"]

        total_waiting += waiting_time
        total_turnaround += turnaround_time

        execution_order.append(p["customer"])

        result.append({
            **p,
            "start": start_time,
            "completion": completion_time,
            "waiting": waiting_time,
            "turnaround": turnaround_time
        })

    return {
        "data": result,
        "avg_waiting": round(total_waiting / len(processes), 2),
        "avg_turnaround": round(total_turnaround / len(processes), 2),
        "execution_order": execution_order
    }


# ==========================================
# SJF NON PREEMPTIVE
# ==========================================

def sjf(processes):

    if not processes:
        return empty_result()

    remaining = processes.copy()

    current_time = 0

    result = []

    execution_order = []

    total_waiting = 0
    total_turnaround = 0

    while remaining:

        available = [
            p for p in remaining
            if p["arrival"] <= current_time
        ]

        if not available:

            current_time += 1
            continue

        shortest = min(
            available,
            key=lambda x: x["burst"]
        )

        start_time = current_time

        waiting_time = start_time - shortest["arrival"]

        current_time += shortest["burst"]

        completion_time = current_time

        turnaround_time = (
            completion_time -
            shortest["arrival"]
        )

        total_waiting += waiting_time
        total_turnaround += turnaround_time

        execution_order.append(
            shortest["customer"]
        )

        result.append({
            **shortest,
            "start": start_time,
            "completion": completion_time,
            "waiting": waiting_time,
            "turnaround": turnaround_time
        })

        remaining.remove(shortest)

    return {
        "data": result,
        "avg_waiting": round(total_waiting / len(processes), 2),
        "avg_turnaround": round(total_turnaround / len(processes), 2),
        "execution_order": execution_order
    }


# ==========================================
# PRIORITY NON PREEMPTIVE
# Smaller Number = Higher Priority
# ==========================================

def priority_scheduling(processes):

    if not processes:
        return empty_result()

    remaining = processes.copy()

    current_time = 0

    result = []

    execution_order = []

    total_waiting = 0
    total_turnaround = 0

    while remaining:

        available = [
            p for p in remaining
            if p["arrival"] <= current_time
        ]

        if not available:

            current_time += 1
            continue

        highest = min(
            available,
            key=lambda x: x["priority"]
        )

        start_time = current_time

        waiting_time = (
            start_time -
            highest["arrival"]
        )

        current_time += highest["burst"]

        completion_time = current_time

        turnaround_time = (
            completion_time -
            highest["arrival"]
        )

        total_waiting += waiting_time
        total_turnaround += turnaround_time

        execution_order.append(
            highest["customer"]
        )

        result.append({
            **highest,
            "start": start_time,
            "completion": completion_time,
            "waiting": waiting_time,
            "turnaround": turnaround_time
        })

        remaining.remove(highest)

    return {
        "data": result,
        "avg_waiting": round(total_waiting / len(processes), 2),
        "avg_turnaround": round(total_turnaround / len(processes), 2),
        "execution_order": execution_order
    }


# ==========================================
# ROUND ROBIN
# ==========================================

def round_robin(processes, quantum=2):

    if not processes:
        return empty_result()

    queue = []

    processes = sorted(
        processes,
        key=lambda x: x["arrival"]
    )

    current_time = 0

    index = 0

    execution_order = []

    completed = []

    while len(completed) < len(processes):

        while (
            index < len(processes)
            and processes[index]["arrival"] <= current_time
        ):
            queue.append({
                **processes[index],
                "remaining": processes[index]["burst"]
            })
            index += 1

        if not queue:

            current_time += 1
            continue

        process = queue.pop(0)

        execution_order.append(
            process["customer"]
        )

        run_time = min(
            quantum,
            process["remaining"]
        )

        process["remaining"] -= run_time

        current_time += run_time

        while (
            index < len(processes)
            and processes[index]["arrival"] <= current_time
        ):
            queue.append({
                **processes[index],
                "remaining": processes[index]["burst"]
            })
            index += 1

        if process["remaining"] > 0:

            queue.append(process)

        else:

            completion_time = current_time

            turnaround_time = (
                completion_time -
                process["arrival"]
            )

            waiting_time = (
                turnaround_time -
                process["burst"]
            )

            completed.append({
                **process,
                "completion": completion_time,
                "waiting": waiting_time,
                "turnaround": turnaround_time
            })

    avg_waiting = sum(
        p["waiting"] for p in completed
    ) / len(completed)

    avg_turnaround = sum(
        p["turnaround"] for p in completed
    ) / len(completed)

    return {
        "data": completed,
        "avg_waiting": round(avg_waiting, 2),
        "avg_turnaround": round(avg_turnaround, 2),
        "execution_order": execution_order
    }


# ==========================================
# EMPTY RESULT
# ==========================================

def empty_result():

    return {
        "data": [],
        "avg_waiting": 0,
        "avg_turnaround": 0,
        "execution_order": []
    }