# AC and DC Optimization

## Description

AC and DC Optimization is a Python-based electrical engineering project that compares AC and DC power distribution systems.

The project calculates transmission losses, conversion efficiency, source power requirements, and estimated energy savings for different electrical loads.

## Features

- Compare AC and DC power distribution systems.
- Calculate electrical transmission losses.
- Analyze conversion efficiency.
- Optimize power distribution for different loads.
- Identify the lower-power option for each load.

## Technologies Used

- Python 3
- JSON
- Mathematical calculations
- Unit Testing

## Repository Structure

```text
AC-and-DC-Optimization/
│
├── src/
│   ├── main.py
│   ├── algorithm.py
│   ├── utilities.py
│   └── project.py
│
├── tests/
│   └── test_project.py
│
├── data/
│   ├── sample_input.txt
│   └── sample_output.txt
│
├── docs/
│   └── working_principle.md
│
├── README.md
└── LICENSE
```

## Working Principle

1. Accept electrical load parameters.
2. Calculate AC source power and transmission losses.
3. Calculate DC source power and transmission losses.
4. Compare AC and DC power requirements.
5. Select the lower-power distribution option.
6. Display optimization results.

## Applications

1. Electrical power distribution analysis.
2. Renewable energy system studies.
3. Solar power system analysis.
4. Battery-powered electrical systems.
5. Educational electrical engineering simulations.

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/AC-and-DC-Optimization.git
```

Navigate to the project directory:

```bash
cd AC-and-DC-Optimization
```

## Execution

Run the main program:

```bash
python src/main.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Input Parameters

- Electrical load power (W)
- AC voltage (V)
- DC voltage (V)
- AC resistance (Ω)
- DC resistance (Ω)
- AC efficiency
- DC efficiency
- AC power factor

## Output

The program provides:

- AC source power
- DC source power
- AC power losses
- DC power losses
- Selected distribution system
- Estimated power savings

## Scope

This project provides a basic computational platform for comparing AC and DC power distribution alternatives. It can be extended with renewable energy integration, battery storage models, variable load analysis and graphical visualization.

## Limitations

The current implementation uses a simplified steady-state model. It does not account for reactive line impedance, harmonics, voltage drop constraints, protection systems or detailed converter behavior. Results are educational estimates, not equipment-selection recommendations.

## Author
Sainath Reddy

## Language
Python Programming language

## Domain
Electronics and Communication Engineering(ECE)

## License
Released under the MIT License.see LICENSE
