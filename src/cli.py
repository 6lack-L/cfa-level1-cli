from .cashflows import CashFlowCalculator as cfc
from .tvm import TimeValueOfMoney as tvm
from .bonds import BondCalculator as bc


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
            "": "Exit"
        }
        cashflow_sub_menu = {
            "0": "Cash Flow Analysis",
            "1": "Calculate Net Present Value",
            "2": "Calculate Internal Rate of Return",
            "3": "Calculate Payback Period",
            "4": "Calculate Discounted Payback Period",
            "": "Exit"
        }
        bond_valuation_sub_menu = {
            "0": "Bond Valuation",
            "1": "Calculate Bond Price",
            "2": "Calculate Yield to Maturity",
            "3": "Calculate Current Yield",
            "": "Exit"
        }
        equity_valuation_sub_menu = {
            "0": "Equity Valuation",
            "1": "Calculate Dividend Discount Model",
            "2": "Calculate Free Cash Flow to Equity",
            "3": "Calculate Price/Earnings Ratio",
            "": "Exit"
        }
        portfolio_metrics_sub_menu = {
            "0": "Portfolio Metrics",
            "1": "Calculate Portfolio Return",
            "2": "Calculate Portfolio Risk",
            "": "Exit"
        }
        derivative_pricing_sub_menu = {
            "0": "Derivative Pricing",
            "1": "Calculate Option Price using Black-Scholes",
            "2": "Calculate Option Price using Binomial Tree",
            "": "Exit"
        }
        currency_conversion_sub_menu = {
            "0": "Currency Conversion",
            "1": "Convert Currency using Exchange Rate",
            "2": "Calculate Forward Exchange Rate",
            "": "Exit"
        }
        yield_curve_analysis_sub_menu = {
            "0": "Yield Curve Analysis",
            "1": "Calculate Yield to Maturity",
            "2": "Calculate Duration",
            "3": "Calculate Convexity",
            "": "Exit"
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
                self.sub_menu( sub_menu_mapping[choice])
            else:
                print("Invalid option. Please try again.")
        except Exception as e:
            print(f"An error occurred: {e}")
    def _run_sub_menu(self, choice, menu):
        if menu == "Time Value of Money":
            self.tvm_sub_menu(choice)
        elif menu == "Cash Flow Analysis":
            self.cashflow_sub_menu(choice)
        elif menu == "Calculate Bond Valuation":
            self.bond_valuation_sub_menu(choice)
        elif menu == "Calculate Equity Valuation":
            self.equity_valuation_sub_menu(choice)
        elif menu == "Calculate Portfolio Metrics":
            self.portfolio_metrics_sub_menu(choice)
        elif menu == "Calculate Derivative Pricing":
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
                    c = input("Enter the number of periods(leave blank for anually): \n")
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

    def bond_valuation_sub_menu(self, choice):
        # Placeholder for bond valuation sub-menu logic
        print("Bond Valuation Sub-Menu not implemented yet.")

    def equity_valuation_sub_menu(self, choice):
        # Placeholder for equity valuation sub-menu logic
        print("Equity Valuation Sub-Menu not implemented yet.")

    def portfolio_metrics_sub_menu(self, choice):
        # Placeholder for portfolio metrics sub-menu logic
        print("Portfolio Metrics Sub-Menu not implemented yet.")
    def derivative_pricing_sub_menu(self, choice):
        # Placeholder for derivative pricing sub-menu logic
        print("Derivative Pricing Sub-Menu not implemented yet.")
    def currency_conversion_sub_menu(self, choice):
        # Placeholder for currency conversion sub-menu logic
        print("Currency Conversion Sub-Menu not implemented yet.")
    def yield_curve_analysis_sub_menu(self, choice):
        # Placeholder for yield curve analysis sub-menu logic
        print("Yield Curve Analysis Sub-Menu not implemented yet.")



if __name__ == "__main__":
    cli = CLI()
    cli.run()
