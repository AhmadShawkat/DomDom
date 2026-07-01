import sys
from pkg.calculator import Calculator


def main():
    expression = sys.argv[1]

    calc = Calculator()
    result = calc.evaluate(expression)

    if result is not None:
        print(int(result) if result.is_integer() else result)


if __name__ == "__main__":
    main()