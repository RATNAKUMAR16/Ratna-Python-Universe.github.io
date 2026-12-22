def divider_output(vin: float, top_ohms: float, bottom_ohms: float) -> float:
    if top_ohms <= 0 or bottom_ohms <= 0:
        raise ValueError("resistances must be positive")
    return vin * bottom_ohms / (top_ohms + bottom_ohms)

def resistor_power(voltage: float, resistance_ohms: float) -> float:
    if resistance_ohms <= 0:
        raise ValueError("resistance must be positive")
    return voltage * voltage / resistance_ohms

if __name__ == "__main__":
    print(f"Divider output: {divider_output(5, 1000, 1000):.2f} V")
