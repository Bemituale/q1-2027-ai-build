def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percentage = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percentage
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    # Remove the "$" sign and convert to a float
    return float(d.replace("$", ""))


def percent_to_float(p):
    # Remove the "%" sign and convert to a float, and divide by 100
    return float(p.replace("%", "")) / 100


main()

