import json
from dataclasses import fields
from project import ElectricalLoad


def load_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    loads = []

    for item in data["loads"]:
        load = ElectricalLoad(**item)
        validate_load(load)
        loads.append(load)

    if not loads:
        raise ValueError("At least one electrical load is required.")

    return loads


def validate_load(load):
    if load.power_w <= 0:
        raise ValueError("Power must be positive.")

    if load.ac_voltage <= 0 or load.dc_voltage <= 0:
        raise ValueError("Voltages must be positive.")

    if load.ac_resistance < 0 or load.dc_resistance < 0:
        raise ValueError("Resistance cannot be negative.")

    if not 0 < load.ac_efficiency <= 1:
        raise ValueError("AC efficiency must be between 0 and 1.")

    if not 0 < load.dc_efficiency <= 1:
        raise ValueError("DC efficiency must be between 0 and 1.")

    if not 0 < load.power_factor <= 1:
        raise ValueError("Power factor must be between 0 and 1.")


def display_results(results):
    print("\nAC AND DC OPTIMIZATION RESULTS")
    print("-" * 75)

    for result in results:
        print(f"\nLoad: {result.load_name}")
        print(f"Selected System: {result.selected_system}")
        print(f"AC Source Power: {result.ac_source_power:.2f} W")
        print(f"DC Source Power: {result.dc_source_power:.2f} W")
        print(f"AC Loss: {result.ac_loss:.2f} W")
        print(f"DC Loss: {result.dc_loss:.2f} W")
        print(f"Power Savings: {result.savings:.2f} W")

    total_ac = sum(r.ac_source_power for r in results)
    total_dc = sum(r.dc_source_power for r in results)

    print("\n" + "-" * 75)
    print(f"Total AC Source Power: {total_ac:.2f} W")
    print(f"Total DC Source Power: {total_dc:.2f} W")
    print(f"Total Difference: {abs(total_ac - total_dc):.2f} W")
    print("-" * 75)
