from flask import Flask, render_template, request
from interest_logic.calculate_interest import InterestCalculator

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        principal = float(request.form['princ'])
        rate = float(request.form['rate'])
        time = float(request.form['time'])

        calculator = InterestCalculator(principal, rate, time)
        interest = calculator.interest_cal()
        total_amount = calculator.total_amount()
        monthly_payment = calculator.payment_monthly()

        return render_template('index.html',
                               interest=interest,
                               total_amount=total_amount,
                               monthly_payment=monthly_payment)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
