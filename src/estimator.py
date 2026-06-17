# this file calculates the total for a given list of items and their prices

from dataclasses import dataclass

@dataclass
class Material:
    name: str
    qty: int
    price: float

@dataclass
class Labor:
    name: str
    hours: float
    hourly_rate: float

def calculate_total(materials, labor, markup_rate = 0.15):
    material_total = 0

    for item in materials:
        material_total += item.qty * item.price

    labor_total = 0

    for item in labor:
        labor_total += item.hours * item.hourly_rate

    subtotal = material_total + labor_total
    markup = subtotal * markup_rate
    grand_total = subtotal + markup

    return {
        "material_total": material_total,
        "labor_total": labor_total,
        "subtotal": subtotal,
        "grand_total": grand_total 
    }


if __name__ == "__main__":
    materials = [
        Material(name="Lumber", qty=10, price=5.0),
        Material(name="Paint", qty=2, price=20.0)
    ]

    labor = [
        Labor(name="Carpenter", hours=8, hourly_rate=25.0),
        Labor(name="Painter", hours=4, hourly_rate=20.0)
    ]

    totals = calculate_total(materials, labor)
    print(totals)