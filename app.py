from flask import Flask, render_template, request, redirect, url_for
import json
import os

from scheduler import (
    fcfs,
    sjf,
    priority_scheduling,
    round_robin
)

app = Flask(__name__)

DATA_FILE = "orders.json"


# ==========================
# JSON FUNCTIONS
# ==========================

def load_orders():

    if not os.path.exists(DATA_FILE):

        sample_data = [
            {
                "id": 1,
                "customer": "Hasan",
                "food": "Pizza",
                "arrival": 0,
                "burst": 5,
                "priority": 2,
                "delivery_time": 10
            },
            {
                "id": 2,
                "customer": "Aisha",
                "food": "Burger",
                "arrival": 2,
                "burst": 3,
                "priority": 1,
                "delivery_time": 8
            }
        ]

        with open(DATA_FILE, "w") as file:
            json.dump(sample_data, file, indent=4)

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_orders(data):

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# ==========================
# DASHBOARD
# ==========================

@app.route("/")
def dashboard():

    orders = load_orders()

    total_orders = len(orders)

    pending_orders = len(orders)

    completed_orders = 0

    return render_template(
        "dashboard.html",
        orders=orders,
        total_orders=total_orders,
        pending_orders=pending_orders,
        completed_orders=completed_orders
    )


# ==========================
# ADD ORDER
# ==========================

@app.route("/add_order", methods=["POST"])
def add_order():

    orders = load_orders()

    new_id = 1

    if orders:
        new_id = max(order["id"] for order in orders) + 1

    order = {
        "id": new_id,
        "customer": request.form["customer"],
        "food": request.form["food"],
        "arrival": int(request.form["arrival"]),
        "burst": int(request.form["burst"]),
        "priority": int(request.form["priority"]),
        "delivery_time": int(request.form["delivery_time"])
    }

    orders.append(order)

    save_orders(orders)

    return redirect(url_for("dashboard"))


# ==========================
# DELETE ORDER
# ==========================

@app.route("/delete/<int:order_id>")
def delete_order(order_id):

    orders = load_orders()

    orders = [
        order
        for order in orders
        if order["id"] != order_id
    ]

    save_orders(orders)

    return redirect(url_for("dashboard"))


# ==========================
# MODULE 1
# FCFS + SJF
# ==========================

@app.route("/module1")
def module1():

    orders = load_orders()

    fcfs_result = fcfs(orders.copy())

    sjf_result = sjf(orders.copy())

    return render_template(
        "orders.html",
        fcfs_result=fcfs_result,
        sjf_result=sjf_result
    )


# ==========================
# MODULE 2
# SJF + PRIORITY
# ==========================

@app.route("/module2")
def module2():

    orders = load_orders()

    sjf_result = sjf(orders.copy())

    priority_result = priority_scheduling(
        orders.copy()
    )

    return render_template(
        "kitchen.html",
        sjf_result=sjf_result,
        priority_result=priority_result
    )


# ==========================
# MODULE 3
# PRIORITY + ROUND ROBIN
# ==========================

@app.route("/module3")
def module3():

    orders = load_orders()

    priority_result = priority_scheduling(
        orders.copy()
    )

    rr_result = round_robin(
        orders.copy(),
        quantum=2
    )

    return render_template(
        "delivery.html",
        priority_result=priority_result,
        rr_result=rr_result
    )


# ==========================
# MODULE 4
# ROUND ROBIN + FCFS
# ==========================

@app.route("/module4")
def module4():

    orders = load_orders()

    rr_result = round_robin(
        orders.copy(),
        quantum=2
    )

    fcfs_result = fcfs(
        orders.copy()
    )

    return render_template(
        "chefs.html",
        rr_result=rr_result,
        fcfs_result=fcfs_result
    )


# ==========================
# REPORTS
# ==========================

@app.route("/reports")
def reports():

    orders = load_orders()

    fcfs_result = fcfs(orders.copy())
    sjf_result = sjf(orders.copy())
    priority_result = priority_scheduling(
        orders.copy()
    )
    rr_result = round_robin(
        orders.copy(),
        quantum=2
    )

    algorithms = [
        ("FCFS", fcfs_result["avg_waiting"]),
        ("SJF", sjf_result["avg_waiting"]),
        ("Priority", priority_result["avg_waiting"]),
        ("Round Robin", rr_result["avg_waiting"])
    ]

    best_algorithm = min(
        algorithms,
        key=lambda x: x[1]
    )

    return render_template(
        "reports.html",
        fcfs_result=fcfs_result,
        sjf_result=sjf_result,
        priority_result=priority_result,
        rr_result=rr_result,
        best_algorithm=best_algorithm
    )


# ==========================
# MAIN
# ==========================

if __name__ == "__main__":
    app.run(debug=True)