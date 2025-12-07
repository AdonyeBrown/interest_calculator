from interest_logic.calculate_interest import InterestCalculator


def test_interest_calculation():
    calculator = InterestCalculator(principal=1000, rate=5, time=2)
    interest = calculator.interest_cal()
    assert interest == 100.0  # Simple Interest = (1000*5*2)/100


def test_total_amount():
    calculator = InterestCalculator(principal=1000, rate=5, time=2)
    total = calculator.total_amount()
    assert total == 1100.0  # Total Amount = Principal + Interest


def test_monthly_payment():
    calculator = InterestCalculator(principal=1200, rate=6, time=1)
    monthly_payment = calculator.payment_monthly()
    assert monthly_payment == 106.0  # Total Amount = 1272; Monthly Payment = 1272/12
