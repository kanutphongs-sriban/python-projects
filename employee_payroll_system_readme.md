# Employee Payroll System

A simple Python example demonstrating **Object-Oriented Programming (OOP)** concepts—specifically **inheritance** and **polymorphism**—to calculate employee pay based on their compensation type.

## Overview

This script defines a base `Employee` class and two specialized subclasses:
- **`SalariedEmployee`**: Receives a fixed monthly salary.
- **`HourlyEmployee`**: Paid based on an hourly rate multiplied by hours worked.

By defining a shared `calculate_pay()` method across all subclasses, the program can process different types of employees uniformly in a single loop.

## Class Structure

| Class | Attributes | Method | Description |
| :--- | :--- | :--- | :--- |
| `Employee` | `name` | `calculate_pay()` | Abstract base class. Raises `NotImplementedError` if called directly. |
| `SalariedEmployee` | `name`, `monthly_salary` | `calculate_pay()` | Returns the fixed `monthly_salary`. |
| `HourlyEmployee` | `name`, `hourly_rate`, `hours_worked` | `calculate_pay()` | Returns `hourly_rate * hours_worked`. |

## Requirements

- Python 3.x (No external dependencies required)

## Usage

1. Save the code to a Python file (e.g., `payroll.py`).
2. Run the script from your terminal:

```bash
python payroll.py
```

## Example Output

```text
Alice's pay: $5000
Bob's pay: $4000
```

## Key Concepts Demonstrated

- **Inheritance:** `SalariedEmployee` and `HourlyEmployee` inherit the `name` attribute and initialization logic from `Employee` using `super().__init__(name)`.
- **Polymorphism:** The loop iterates over a mixed list of employee objects and invokes `emp.calculate_pay()` on each without needing to check the specific employee type.
- **Interface Enforcement:** The base class raises a `NotImplementedError` in `calculate_pay()`, ensuring that any new subclass implements its own pay calculation logic.