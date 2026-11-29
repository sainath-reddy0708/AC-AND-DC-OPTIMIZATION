from dataclasses import dataclass


@dataclass
class ElectricalLoad:
    name: str
    power_w: float
    ac_voltage: float
    dc_voltage: float
    ac_resistance: float
    dc_resistance: float
    ac_efficiency: float
    dc_efficiency: float
    power_factor: float = 1.0


@dataclass
class OptimizationResult:
    load_name: str
    selected_system: str
    ac_source_power: float
    dc_source_power: float
    ac_loss: float
    dc_loss: float
    savings: float
