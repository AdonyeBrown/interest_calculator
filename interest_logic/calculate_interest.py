class InterestCalculator:
    def __init__(self, principal: float, rate: float, time: float):
        if principal < 0 or rate < 0 or time < 0:
            raise ValueError("Principal, rate, and time must be non-negative.")

        self.principal = principal
        self.rate = rate  # assume rate is given as a percentage
        self.time = time  # assume time is in years

    def interest_cal(self):
        # Simple Interest formula
        self.simple_interest = (self.principal * self.rate * self.time) / 100
        return self.simple_interest

    def total_amount(self):
        return self.principal + self.interest_cal()

    def payment_monthly(self):
        # Divide by total months in the loan duration
        return self.total_amount() / (self.time * 12)
