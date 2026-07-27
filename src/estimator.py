# this file calculates the total for a given list of items and their prices

from dataclasses import dataclass

# Keeps track of materials, their qty, price, unit price, and total
@dataclass
class Material:
    description: str
    qty: int
    price: float
    unit_price: float
    total: float

# Keeps track of labor hours and hourly rates for different tasks
@dataclass
class Labor:
    description: str
    hours: float
    hourly_rate: float

# Keeps information about the job, customer, and invoice details
@dataclass
class JobInfo:
    customer_name: str
    customer_phone: str
    customer_email: str
    job_description: str
    job_address: str
    estimate_date: str
    invoice_number: str
    invoice_date: str
    due_date: str
    amount_paid: float
    balance_due: float
    payment_status: str

# Maintains notes for the customer and internal use
@dataclass
class Notes:
    customer_notes: str
    internal_notes: str
    scope: str
    exclusions: str
    payment_terms: str

@dataclass
class Waste:
    waste_percentage: float
    deposit_percentage: float
    balance_due: float

# def calculate_total()
# parameters: 
#   materials: list of Material objects
#   labor: list of Labor objects
#   markup_rate: float
# used to calculate the total cost of materials and labor and markup rate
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

# create an invoice based on the materials, labor, and job information
def create_invoice(invoice_number, customer_name, job_name, materials,
                   labor, markup_rate=0.2, amount_paid=0.0, payment_status="Unpaid"):
    estimate = calculate_total (materials, labor, markup_rate)

    # get the balance due by subtracting the amount paid from the grand total
    balance_due = estimate["grand_total"] - amount_paid 

    invoice = {
        "invoice_number": invoice_number,
        "customer_name": customer_name,
        "job_name": job_name,
        "materials": materials,
        "labor": labor,
        "material_total": estimate["material_total"],
        "labor_total": estimate["labor_total"],
        "subtotal": estimate["subtotal"],
        "grand_total": estimate["grand_total"],
        "amount_paid": amount_paid,
        "balance_due": balance_due,
        "payment_status": payment_status
    }
    print(invoice)

    return invoice


if __name__ == "__main__":
    materials = [
        Material(description="Lumber", qty=10, price=5.0, unit_price=5.0, total=50.0),
        Material(description="Paint", qty=2, price=20.0, unit_price=20.0, total=40.0)
    ]

    labor = [
        Labor(description="Carpenter", hours=8, hourly_rate=25.0),
        Labor(description="Painter", hours=4, hourly_rate=20.0)
    ]

    totals = calculate_total(materials, labor)
    invoice = create_invoice(invoice_number="INV-001", customer_name="John Doe", job_name="Kitchen Remodel", materials=materials, labor=labor, amount_paid=50.0, payment_status="Partial Payment")
    print(totals)
    print(invoice)