from employee import Employee
from salary.calculator import SalaryCalculator
from value_objects.bank_details import BankDetails
from value_objects.address import Address

salary = SalaryCalculator(1000, 10, 0.1, 0.05, 0.03)

bank = BankDetails("Kaspi", "123456", "KZ001")

address = Address("Abay 10", "Almaty", "050000", "Kazakhstan")

emp = Employee("Boris", "IT", salary, bank, address)

emp.send_payslip()