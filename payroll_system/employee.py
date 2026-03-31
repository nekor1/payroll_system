from salary.calculator import SalaryCalculator
from services.bank_service import BankService
from services.postal_service import PostalService
from services.logger import Logger


class Employee:
    def __init__(self, name, department, salary_calculator,
                 bank_details, address):
        self.name = name
        self.department = department
        self.salary_calculator = salary_calculator
        self.bank_details = bank_details
        self.address = address

    def calculate_net_salary(self):
        return self.salary_calculator.calculate_net_salary()

    def send_payslip(self):
        net = self.calculate_net_salary()

        PostalService.send(str(self.address), f"Payslip: {net}")
        BankService.transfer(self.bank_details, net)
        Logger.log(f"{self.name} paid {net} to {self.bank_details}")