def get_dates():
    """Gets and returns from and to dates."""
    from_date = input("Enter FROM date (mm/dd/yyyy): ")
    to_date = input("Enter TO date (mm/dd/yyyy): ")
    return from_date, to_date


def get_name():
    return input("Enter employee name (or type End): ")


def get_hours():
    return float(input("Enter hours worked: "))


def get_rate():
    return float(input("Enter hourly rate: "))


def get_tax_rate():
    return float(input("Enter income tax rate (example: 20 for 20%): ")) / 100


def calculate_pay(hours, rate, tax_rate):
    gross = hours * rate
    tax = gross * tax_rate
    net = gross - tax
    return gross, tax, net


def process_employees(employee_list):
    """Reads employee lists, calculates pay, and stores totals in a dictionary."""
    totals = {
        "employees": 0,
        "hours": 0.0,
        "tax": 0.0,
        "net": 0.0
    }

    for emp in employee_list:
        from_date, to_date, name, hours, rate, tax_rate = emp

        gross, tax, net = calculate_pay(hours, rate, tax_rate)

        print("\nEmployee Payroll")
        print("Pay Period:", from_date, "to", to_date)
        print("Name:", name)
        print("Hours Worked:", hours)
        print("Hourly Rate:", rate)
        print("Gross Pay:", gross)
        print("Income Tax Rate:", tax_rate)
        print("Income Tax:", tax)
        print("Net Pay:", net)

        totals["employees"] += 1
        totals["hours"] += hours
        totals["tax"] += tax
        totals["net"] += net

    return totals


def display_totals(totals):
    """Displays totals from dictionary."""
    print("\nPayroll Totals")
    print("Total Employees:", totals["employees"])
    print("Total Hours:", totals["hours"])
    print("Total Income Tax:", totals["tax"])
    print("Total Net Pay:", totals["net"])


def main():
    employee_list = []

    while True:
        from_date, to_date = get_dates()

        name = get_name()
        if name == "End":
            break

        hours = get_hours()
        rate = get_rate()
        tax_rate = get_tax_rate()

        employee_data = [
            from_date,
            to_date,
            name,
            hours,
            rate,
            tax_rate
        ]

        employee_list.append(employee_data)

    totals = process_employees(employee_list)
    display_totals(totals)


main()
