from math import exp, sqrt

from .bonds import BondCalculator as bc
from .cashflows import CashFlowCalculator as cfc
from .currencies import CurrencyConverter
from .derivatives import DerivativesCalculator
from .equities import EquityValuation
from .portfolio import Portfolio
from .tvm import TimeValueOfMoney as tvm


class CLI:
    def __init__(self):
        self.options = {
            "1": "Time Value of Money",
            "2": "Cash Flow Analysis",
            "3": "Calculate Bond Valuation",
            "4": "Calculate Equity Valuation",
            "5": "Calculate Portfolio Metrics",
            "6": "Calculate Derivative Pricing",
            "7": "Currency Conversion",
            "8": "Yield Curve Analysis",
            "": "Exit\n",
        }

    def _display_menu(self):
        print("Welcome to the CFA Level 1 Financial Calculator!\n")
        for key, value in self.options.items():
            print(f"{key}: {value}")

    def run(self):
        while True:
            self._display_menu()
            choice = input("Select an option: ")
            if choice == "":
                print("Exiting the calculator. Goodbye!")
                break
            self._handle_choice(choice)

    def _handle_choice(self, choice):
        tvm_sub_menu = {
            "0": "Time Value of Money",
            "1": "Calculate Future Value",
            "2": "Calculate Present Value",
            "3": "Calculate Present Value of Annuity",
            "": "Exit",
        }
        cashflow_sub_menu = {
            "0": "Cash Flow Analysis",
            "1": "Calculate Net Present Value",
            "2": "Calculate Internal Rate of Return",
            "3": "Calculate Payback Period",
            "4": "Calculate Discounted Payback Period",
            "": "Exit",
        }
        bond_valuation_sub_menu = {
            "0": "Bond Valuation",
            "1": "Calculate Bond Price",
            "2": "Calculate Yield to Maturity",
            "3": "Calculate Current Yield",
            "": "Exit",
        }
        equity_valuation_sub_menu = {
            "0": "Equity Valuation",
            "1": "Calculate Dividend Discount Model",
            "2": "Calculate Free Cash Flow to Equity",
            "3": "Calculate Price/Earnings Ratio",
            "": "Exit",
        }
        portfolio_metrics_sub_menu = {
            "0": "Portfolio Metrics",
            "1": "Calculate Portfolio Return",
            "2": "Calculate Portfolio Risk",
            "": "Exit",
        }
        derivative_pricing_sub_menu = {
            "0": "Derivative Pricing",
            "1": "Calculate Option Price using Black-Scholes",
            "2": "Calculate Option Price using Binomial Tree",
            "": "Exit",
        }
        currency_conversion_sub_menu = {
            "0": "Currency Conversion",
            "1": "Convert Currency using Exchange Rate",
            "2": "Calculate Forward Exchange Rate",
            "": "Exit",
        }
        yield_curve_analysis_sub_menu = {
            "0": "Yield Curve Analysis",
            "1": "Calculate Yield to Maturity",
            "2": "Calculate Duration",
            "3": "Calculate Convexity",
            "": "Exit",
        }
        try:
            sub_menu_mapping = {
                "1": tvm_sub_menu,
                "2": cashflow_sub_menu,
                "3": bond_valuation_sub_menu,
                "4": equity_valuation_sub_menu,
                "5": portfolio_metrics_sub_menu,
                "6": derivative_pricing_sub_menu,
                "7": currency_conversion_sub_menu,
                "8": yield_curve_analysis_sub_menu,
            }
            if choice in sub_menu_mapping:
                self.sub_menu(sub_menu_mapping[choice])
            else:
                print("Invalid option. Please try again.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def _run_sub_menu(self, choice, menu):
        if menu == "Time Value of Money":
            self.tvm_sub_menu(choice)
        elif menu == "Cash Flow Analysis":
            self.cashflow_sub_menu(choice)
        elif menu == "Bond Valuation":
            self.bond_valuation_sub_menu(choice)
        elif menu == "Equity Valuation":
            self.equity_valuation_sub_menu(choice)
        elif menu == "Portfolio Metrics":
            self.portfolio_metrics_sub_menu(choice)
        elif menu == "Derivative Pricing":
            self.derivative_pricing_sub_menu(choice)
        elif menu == "Currency Conversion":
            self.currency_conversion_sub_menu(choice)
        elif menu == "Yield Curve Analysis":
            self.yield_curve_analysis_sub_menu(choice)
        else:
            print("Invalid sub-menu option.")

    def sub_menu(self, menu):
        while True:
            print(f"\n--- {menu.get('0', 'Sub-Menu')} ---\n")
            for key, value in menu.items():
                if key == "0":
                    continue
                print(f"{key}: {value}")
            op = input(
                "\nSelect an option (Press Enter to continue(Leave blank to Exit)): "
            )

            if op not in menu:
                print("\nInvalid option. Please try again.")
                continue

            print("\n")
            print("---" * 5)
            print(f"You selected: {menu[op]}\n")
            if menu[op] == "Exit":
                print("\nExiting Sub-Menu.")
                break

            try:
                self._run_sub_menu(op, menu.get("0", "Sub-Menu"))
                print("---" * 5)
            except Exception as e:
                print(f"Error: {e}")

    def tvm_sub_menu(self, choice):
        while True:
            try:
                principal = float(input("Enter the principal amount: "))
                rate = float(input("Enter the annual interest rate (as a decimal): "))
                time = int(input("Enter the time in years: "))
                calc = tvm(principal=principal, rate=rate, time=time)
                if choice == "1":
                    result = calc.future_value()
                    print(f"Future Value: {result}")
                    break
                elif choice == "2":
                    result = calc.present_value()
                    print(f"Present Value: {round(result, 2)}")
                    break
                elif choice == "3":
                    c = input(
                        "Enter the number of periods(leave blank for anually): \n"
                    )
                    if c == "":
                        c = 1
                    else:
                        c = int(c)
                    result = calc.annuity_payment(compounding_frequency=c)
                    print(f"Annuity Payment: {round(result, 2)}\n")
                    result = calc.present_value_annuity(
                        payment=calc.principal, compounding_frequency=c
                    )
                    print(f"Present Value of Annuity: {round(result, 2)}\n")
                    break
                print("---" * 5)
            except Exception as e:
                print(f"Error: {e}")

    def cashflow_sub_menu(self, choice):
        while True:
            try:
                cash_flows = input("Enter the cash flows separated by commas: ")
                cash_flows = [float(cf.strip()) for cf in cash_flows.split(",")]
                discount_rate = float(input("Enter the discount rate (as a decimal): "))
                calc = cfc()
                if choice == "1":
                    result = calc.npv(discount_rate, cash_flows)
                    print(f"Net Present Value: {result}")
                    break
                elif choice == "2":
                    result = calc.irr(cash_flows)
                    print(f"Internal Rate of Return: {result}")
                    break
                elif choice == "3":
                    result = calc.payback_period(cash_flows)
                    print(f"Payback Period: {result} years")
                    break
                elif choice == "4":
                    result = calc.discounted_payback_period(discount_rate, cash_flows)
                    print(f"Discounted Payback Period: {result} years")
                    break
                print("---" * 5)
            except Exception as e:
                print(f"Error: {e}")
        return

    @staticmethod
    def _binomial_option_price(
        spot,
        strike,
        time_to_maturity,
        risk_free_rate,
        volatility,
        steps,
        option_type,
    ):
        if steps <= 0:
            raise ValueError("steps must be greater than 0.")
        if time_to_maturity <= 0:
            raise ValueError("time_to_maturity must be greater than 0.")
        if volatility <= 0:
            raise ValueError("volatility must be greater than 0.")
        if option_type not in {"call", "put"}:
            raise ValueError("option_type must be 'call' or 'put'.")

        dt = time_to_maturity / steps
        up = exp(volatility * sqrt(dt))
        down = 1 / up
        growth = exp(risk_free_rate * dt)
        probability = (growth - down) / (up - down)

        if not 0 <= probability <= 1:
            raise ValueError(
                "Invalid binomial probability. Adjust inputs or increase steps."
            )

        payoffs = []
        for j in range(steps + 1):
            terminal_price = spot * (up**j) * (down ** (steps - j))
            if option_type == "call":
                payoffs.append(max(0.0, terminal_price - strike))
            else:
                payoffs.append(max(0.0, strike - terminal_price))

        discount = exp(-risk_free_rate * dt)
        for step in range(steps, 0, -1):
            for j in range(step):
                payoffs[j] = discount * (
                    probability * payoffs[j + 1] + (1 - probability) * payoffs[j]
                )

        return payoffs[0]

    def bond_valuation_sub_menu(self, choice):
        while True:
            try:
                if choice == "1":
                    face_value = float(input("Enter face value: "))
                    coupon_rate = float(input("Enter coupon rate (as a decimal): "))
                    years_to_maturity = int(input("Enter years to maturity: "))
                    market_rate = float(input("Enter market rate (as a decimal): "))
                    calc = bc(
                        face_value,
                        coupon_rate,
                        years_to_maturity,
                        market_rate,
                    )
                    result = calc.bond_price()
                    print(f"Bond Price: {round(result, 2)}")
                    break
                elif choice == "2":
                    face_value = float(input("Enter face value: "))
                    coupon_rate = float(input("Enter coupon rate (as a decimal): "))
                    years_to_maturity = int(input("Enter years to maturity: "))
                    price = float(input("Enter current bond price: "))
                    calc = bc(face_value, coupon_rate, years_to_maturity, 0.0)
                    result = calc.yield_to_maturity(price)
                    print(f"Yield to Maturity: {round(result * 100, 4)}%")
                    break
                elif choice == "3":
                    face_value = float(input("Enter face value: "))
                    coupon_rate = float(input("Enter coupon rate (as a decimal): "))
                    price = float(input("Enter current bond price: "))
                    calc = bc(face_value, coupon_rate, 1, 0.0)
                    result = calc.current_yield(price)
                    print(f"Current Yield: {round(result * 100, 4)}%")
                    break
                print("Invalid option. Please try again.")
            except Exception as e:
                print(f"Error: {e}")
        return

    def equity_valuation_sub_menu(self, choice):
        while True:
            try:
                if choice == "1":
                    dividend = float(input("Enter expected annual dividend: "))
                    growth_rate = float(
                        input("Enter dividend growth rate (as a decimal): ")
                    )
                    discount_rate = float(
                        input("Enter required return (as a decimal): ")
                    )
                    result = EquityValuation.dividend_discount_model(
                        dividend,
                        growth_rate,
                        discount_rate,
                    )
                    print(f"Intrinsic Value (DDM): {round(result, 4)}")
                    break
                elif choice == "2":
                    fcfe_next_year = float(input("Enter expected FCFE next year: "))
                    growth_rate = float(
                        input("Enter FCFE growth rate (as a decimal): ")
                    )
                    required_return = float(
                        input("Enter required return on equity (as a decimal): ")
                    )
                    if required_return <= growth_rate:
                        raise ValueError(
                            "Required return must be greater than growth rate."
                        )
                    equity_value = fcfe_next_year / (required_return - growth_rate)
                    print(f"Equity Value (FCFE): {round(equity_value, 4)}")

                    shares_input = input(
                        "Enter shares outstanding (leave blank to skip per-share value): "
                    ).strip()
                    if shares_input != "":
                        shares_outstanding = float(shares_input)
                        if shares_outstanding <= 0:
                            raise ValueError(
                                "shares outstanding must be greater than 0."
                            )
                        per_share = equity_value / shares_outstanding
                        print(f"Estimated Value per Share: {round(per_share, 4)}")
                    break
                elif choice == "3":
                    price = float(input("Enter current stock price: "))
                    eps = float(input("Enter earnings per share: "))
                    result = EquityValuation.price_to_earnings_ratio(price, eps)
                    print(f"Price/Earnings Ratio: {round(result, 4)}")
                    break
                print("Invalid option. Please try again.")
            except Exception as e:
                print(f"Error: {e}")
        return

    def portfolio_metrics_sub_menu(self, choice):
        while True:
            try:
                if choice == "1":
                    n_assets = int(input("Enter number of assets: "))
                    portfolio = Portfolio()
                    for i in range(1, n_assets + 1):
                        value = float(input(f"Enter value for asset {i}: "))
                        expected_return = float(
                            input(
                                f"Enter expected return for asset {i} (as a decimal): "
                            )
                        )
                        portfolio.add_asset(
                            {
                                "name": f"Asset {i}",
                                "value": value,
                                "expected_return": expected_return,
                                "risk": 0.0,
                            }
                        )
                    result = portfolio.expected_return()
                    print(f"Portfolio Expected Return: {round(result * 100, 4)}%")
                    break
                elif choice == "2":
                    n_assets = int(input("Enter number of assets: "))
                    portfolio = Portfolio()
                    for i in range(1, n_assets + 1):
                        value = float(input(f"Enter value for asset {i}: "))
                        risk = float(
                            input(
                                f"Enter risk (standard deviation) for asset {i} as a decimal: "
                            )
                        )
                        portfolio.add_asset(
                            {
                                "name": f"Asset {i}",
                                "value": value,
                                "expected_return": 0.0,
                                "risk": risk,
                            }
                        )
                    variance = portfolio.risk_assessment()
                    print(f"Portfolio Variance: {round(variance, 6)}")
                    print(f"Portfolio Risk (Std Dev): {round(sqrt(variance), 6)}")
                    break
                print("Invalid option. Please try again.")
            except Exception as e:
                print(f"Error: {e}")
        return

    def derivative_pricing_sub_menu(self, choice):
        while True:
            try:
                if choice == "1":
                    spot = float(input("Enter current underlying price (S): "))
                    strike = float(input("Enter strike price (K): "))
                    time_to_maturity = float(
                        input("Enter time to maturity in years (T): ")
                    )
                    risk_free_rate = float(
                        input("Enter risk-free rate (as a decimal): ")
                    )
                    volatility = float(input("Enter volatility (as a decimal): "))
                    option_type = (
                        input("Enter option type (call/put): ").strip().lower()
                    )

                    calc = DerivativesCalculator()
                    result = calc.black_scholes(
                        spot,
                        strike,
                        time_to_maturity,
                        risk_free_rate,
                        volatility,
                        option_type,
                    )
                    print(f"Black-Scholes Option Price: {round(result, 6)}")
                    break
                elif choice == "2":
                    spot = float(input("Enter current underlying price (S): "))
                    strike = float(input("Enter strike price (K): "))
                    time_to_maturity = float(
                        input("Enter time to maturity in years (T): ")
                    )
                    risk_free_rate = float(
                        input("Enter risk-free rate (as a decimal): ")
                    )
                    volatility = float(input("Enter volatility (as a decimal): "))
                    steps = int(input("Enter number of binomial steps: "))
                    option_type = (
                        input("Enter option type (call/put): ").strip().lower()
                    )

                    result = self._binomial_option_price(
                        spot,
                        strike,
                        time_to_maturity,
                        risk_free_rate,
                        volatility,
                        steps,
                        option_type,
                    )
                    print(f"Binomial Tree Option Price: {round(result, 6)}")
                    break
                print("Invalid option. Please try again.")
            except Exception as e:
                print(f"Error: {e}")
        return

    def currency_conversion_sub_menu(self, choice):
        while True:
            try:
                if choice == "1":
                    amount = float(input("Enter amount to convert: "))
                    from_currency = (
                        input("Enter source currency code (e.g., USD): ")
                        .strip()
                        .upper()
                    )
                    to_currency = (
                        input("Enter target currency code (e.g., EUR): ")
                        .strip()
                        .upper()
                    )
                    from_rate = float(
                        input(f"Enter {from_currency} rate to the same base currency: ")
                    )
                    to_rate = float(
                        input(f"Enter {to_currency} rate to the same base currency: ")
                    )

                    converter = CurrencyConverter(
                        {from_currency: from_rate, to_currency: to_rate}
                    )
                    result = converter.convert(amount, from_currency, to_currency)
                    print(f"Converted Amount ({to_currency}): {round(result, 6)}")
                    break
                elif choice == "2":
                    spot_rate = float(input("Enter current spot rate (S): "))
                    domestic_rate = float(
                        input("Enter domestic interest rate (as a decimal): ")
                    )
                    foreign_rate = float(
                        input("Enter foreign interest rate (as a decimal): ")
                    )
                    time_years = float(input("Enter time to maturity in years: "))

                    result = (
                        spot_rate
                        * ((1 + domestic_rate) ** time_years)
                        / ((1 + foreign_rate) ** time_years)
                    )
                    print(f"Forward Exchange Rate: {round(result, 6)}")
                    break
                print("Invalid option. Please try again.")
            except Exception as e:
                print(f"Error: {e}")
        return

    def yield_curve_analysis_sub_menu(self, choice):
        while True:
            try:
                if choice == "1":
                    face_value = float(input("Enter face value: "))
                    coupon_rate = float(input("Enter coupon rate (as a decimal): "))
                    years_to_maturity = int(input("Enter years to maturity: "))
                    price = float(input("Enter current bond price: "))
                    calc = bc(face_value, coupon_rate, years_to_maturity, 0.0)
                    result = calc.yield_to_maturity(price)
                    print(f"Yield to Maturity: {round(result * 100, 4)}%")
                    break
                elif choice == "2":
                    face_value = float(input("Enter face value: "))
                    coupon_rate = float(input("Enter coupon rate (as a decimal): "))
                    years_to_maturity = int(input("Enter years to maturity: "))
                    ytm = float(input("Enter yield to maturity (as a decimal): "))

                    coupon_payment = face_value * coupon_rate
                    price = 0.0
                    weighted_pv = 0.0
                    for t in range(1, years_to_maturity + 1):
                        cash_flow = coupon_payment
                        if t == years_to_maturity:
                            cash_flow += face_value
                        pv = cash_flow / (1 + ytm) ** t
                        price += pv
                        weighted_pv += t * pv

                    macaulay_duration = weighted_pv / price
                    modified_duration = macaulay_duration / (1 + ytm)
                    print(f"Macaulay Duration: {round(macaulay_duration, 6)}")
                    print(f"Modified Duration: {round(modified_duration, 6)}")
                    break
                elif choice == "3":
                    face_value = float(input("Enter face value: "))
                    coupon_rate = float(input("Enter coupon rate (as a decimal): "))
                    years_to_maturity = int(input("Enter years to maturity: "))
                    ytm = float(input("Enter yield to maturity (as a decimal): "))

                    coupon_payment = face_value * coupon_rate
                    price = 0.0
                    convexity_numerator = 0.0
                    for t in range(1, years_to_maturity + 1):
                        cash_flow = coupon_payment
                        if t == years_to_maturity:
                            cash_flow += face_value
                        pv = cash_flow / (1 + ytm) ** t
                        price += pv
                        convexity_numerator += t * (t + 1) * pv

                    convexity = convexity_numerator / (price * (1 + ytm) ** 2)
                    print(f"Bond Convexity: {round(convexity, 6)}")
                    break
                print("Invalid option. Please try again.")
            except Exception as e:
                print(f"Error: {e}")
        return


if __name__ == "__main__":
    cli = CLI()
    cli.run()
