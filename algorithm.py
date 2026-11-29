from project import OptimizationResult


def calculate_source_power(power, voltage, resistance,
                           efficiency, power_factor=1.0):

    transmitted_power = power / efficiency

    current = transmitted_power / (
        voltage * power_factor
    )

    line_loss = current ** 2 * resistance

    source_power = transmitted_power + line_loss

    return source_power, line_loss


def optimize_load(load):

    ac_source, ac_line_loss = calculate_source_power(
        load.power_w,
        load.ac_voltage,
        load.ac_resistance,
        load.ac_efficiency,
        load.power_factor
    )

    dc_source, dc_line_loss = calculate_source_power(
        load.power_w,
        load.dc_voltage,
        load.dc_resistance,
        load.dc_efficiency
    )

    ac_loss = ac_source - load.power_w
    dc_loss = dc_source - load.power_w

    if ac_source < dc_source:
        selected = "AC"
        savings = dc_source - ac_source
    elif dc_source < ac_source:
        selected = "DC"
        savings = ac_source - dc_source
    else:
        selected = "Equal"
        savings = 0.0

    return OptimizationResult(
        load_name=load.name,
        selected_system=selected,
        ac_source_power=ac_source,
        dc_source_power=dc_source,
        ac_loss=ac_loss,
        dc_loss=dc_loss,
        savings=savings
    )


def optimize_system(loads):

    results = []

    for load in loads:
        result = optimize_load(load)
        results.append(result)

    return results
