class CashFlowCalculator:
    """
    A class to handle cash flow analysis calculations.
    """

    @staticmethod
    def npv(rate, cash_flows):
        """
        Calculate the net present value (NPV) of a series of cash flows.

        :param rate: Discount rate (as a decimal)
        :param cash_flows: List of cash flows
        :return: Net present value
        """
        if cash_flows is None or len(cash_flows) == 0:
            raise ValueError("cash_flows must be a non-empty list of numbers.")
        if rate <= -1:
            raise ValueError("rate must be greater than -1.")

        npv = 0
        for t, cash_flow in enumerate(cash_flows):
            npv += cash_flow / (1 + rate) ** t
        return npv

    @staticmethod
    def irr(cash_flows):
        """
        Calculate the internal rate of return (IRR) for a series of cash flows.

        :param cash_flows: List of cash flows
        :return: Internal rate of return
        """
        if cash_flows is None or len(cash_flows) == 0:
            raise ValueError("cash_flows must be a non-empty list of numbers.")

        has_negative = any(cf < 0 for cf in cash_flows)
        has_positive = any(cf > 0 for cf in cash_flows)
        if not (has_negative and has_positive):
            raise ValueError(
                "IRR requires at least one negative and one positive cash flow."
            )

        from scipy.optimize import brentq

        def npv_func(rate):
            return CashFlowCalculator.npv(rate, cash_flows)

        # Probe a wide range of rates and solve on the first sign-change interval.
        probe_rates = [
            -0.9999,
            -0.9,
            -0.75,
            -0.5,
            -0.25,
            -0.1,
            0.0,
            0.1,
            0.2,
            0.5,
            1.0,
            2.0,
            5.0,
            10.0,
        ]
        prev_rate = probe_rates[0]
        prev_npv = npv_func(prev_rate)

        if prev_npv == 0:
            return prev_rate

        for current_rate in probe_rates[1:]:
            current_npv = npv_func(current_rate)
            if current_npv == 0:
                return current_rate
            if prev_npv * current_npv < 0:
                return brentq(
                    npv_func, prev_rate, current_rate, xtol=1e-12, maxiter=1000
                )
            prev_rate = current_rate
            prev_npv = current_npv

        raise ValueError(
            "IRR could not be determined for these cash flows. "
            "Try including a clear initial outflow and subsequent inflows."
        )

    @staticmethod
    def payback_period(cash_flows):
        """
        Calculate the payback period for a series of cash flows.

        :param cash_flows: List of cash flows
        :return: Payback period in years
        """
        if cash_flows is None or len(cash_flows) == 0:
            raise ValueError("cash_flows must be a non-empty list of numbers.")

        cumulative_cash_flow = 0
        for t, cash_flow in enumerate(cash_flows):
            cumulative_cash_flow += cash_flow
            if cumulative_cash_flow >= 0:
                return t
        return None  # Payback period not reached

    @staticmethod
    def discounted_payback_period(rate, cash_flows):
        """
        Calculate the discounted payback period for a series of cash flows.

        :param rate: Discount rate (as a decimal)
        :param cash_flows: List of cash flows
        :return: Discounted payback period in years
        """
        if cash_flows is None or len(cash_flows) == 0:
            raise ValueError("cash_flows must be a non-empty list of numbers.")
        if rate <= -1:
            raise ValueError("rate must be greater than -1.")

        cumulative_cash_flow = 0
        for t, cash_flow in enumerate(cash_flows):
            discounted_cash_flow = cash_flow / (1 + rate) ** t
            cumulative_cash_flow += discounted_cash_flow
            if cumulative_cash_flow >= 0:
                return t
        return None  # Discounted payback period not reached
