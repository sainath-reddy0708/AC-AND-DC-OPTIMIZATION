import os
from utilities import load_input, display_results
from algorithm import optimize_system


def main():

    input_file = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "sample_input.txt"
    )

    try:
        loads = load_input(input_file)

        results = optimize_system(loads)

        display_results(results)

    except (ValueError, KeyError, TypeError, OSError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
