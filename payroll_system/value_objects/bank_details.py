class BankDetails:
    def __init__(self, bank_name, account, routing_number):
        self._bank_name = bank_name
        self._account = account
        self._routing_number = routing_number

    @property
    def bank_name(self):
        return self._bank_name

    @property
    def account(self):
        return self._account

    @property
    def routing_number(self):
        return self._routing_number

    def __eq__(self, other):
        return (
            isinstance(other, BankDetails) and
            self.bank_name == other.bank_name and
            self.account == other.account and
            self.routing_number == other.routing_number
        )

    def __hash__(self):
        return hash((self.bank_name, self.account, self.routing_number))

    def __str__(self):
        return f"{self.bank_name} {self.account} ({self.routing_number})"