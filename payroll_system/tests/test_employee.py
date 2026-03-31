import sys
import os

# чтобы импорты работали при запуске из папки payroll_system
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from payroll_system.employee import Employee
from payroll_system.salary.calculator import SalaryCalculator
from payroll_system.value_objects.bank_details import BankDetails
from payroll_system.value_objects.address import Address


def test_salary_calculation():
    salary = SalaryCalculator(1000, 10, 0.1, 0.05, 0.03)

    net = salary.calculate_net_salary()

    assert net > 0
    assert isinstance(net, float)


def test_bank_details_value_object():
    b1 = BankDetails("Kaspi", "123", "KZ001")
    b2 = BankDetails("Kaspi", "123", "KZ001")

    assert b1 == b2
    assert hash(b1) == hash(b2)


def test_address_value_object():
    a1 = Address("Abay 10", "Almaty", "050000", "KZ")
    a2 = Address("Abay 10", "Almaty", "050000", "KZ")

    assert a1 == a2
    assert str(a1) == "Abay 10, Almaty, 050000, KZ"


def test_employee_payslip_flow():
    salary = SalaryCalculator(1000, 5, 0.1, 0.05, 0.03)
    bank = BankDetails("Kaspi", "123", "KZ001")
    address = Address("Abay 10", "Almaty", "050000", "KZ")

    emp = Employee("Boris", "IT", salary, bank, address)

    net = emp.calculate_net_salary()

    assert net > 0