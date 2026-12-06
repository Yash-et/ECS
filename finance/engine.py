import math

class FinanceEngine:
    @staticmethod
    def _validate_number(value, name, minimum=None, exclusive=False):
        try:
            number = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"{name} must be numeric.")

        if not math.isfinite(number):
            raise ValueError(f"{name} must be finite.")

        if minimum is not None:
            invalid = number <= minimum if exclusive else number < minimum
            if invalid:
                qualifier = "greater than" if exclusive else "at least"
                raise ValueError(f"{name} must be {qualifier} {minimum}.")

        return number

    @classmethod
    def simple_interest(cls, principal, annual_rate, time_years):
        principal = cls._validate_number(principal, "Principal", 0, True)
        annual_rate = cls._validate_number(annual_rate, "Annual rate", 0)
        time_years = cls._validate_number(time_years, "Time", 0)

        interest = principal * annual_rate * time_years / 100
        return {
            "principal": principal,
            "interest": interest,
            "total_amount": principal + interest,
        }

    @classmethod
    def compound_interest(
        cls, principal, annual_rate, time_years, frequency=1
    ):
        principal = cls._validate_number(principal, "Principal", 0, True)
        annual_rate = cls._validate_number(annual_rate, "Annual rate", 0)
        time_years = cls._validate_number(time_years, "Time", 0)
        frequency = cls._validate_number(frequency, "Compounding frequency", 0, True)

        if not frequency.is_integer():
            raise ValueError("Compounding frequency must be a whole number.")

        frequency = int(frequency)
        amount = principal * (
            1 + annual_rate / (100 * frequency)
        ) ** (frequency * time_years)

        return {
            "principal": principal,
            "interest": amount - principal,
            "total_amount": amount,
        }

    @classmethod
    def emi(cls, principal, annual_rate, tenure_months):
        principal = cls._validate_number(principal, "Loan amount", 0, True)
        annual_rate = cls._validate_number(annual_rate, "Annual rate", 0)
        tenure_months = cls._validate_number(
            tenure_months, "Tenure in months", 0, True
        )

        if not tenure_months.is_integer():
            raise ValueError("Tenure must be a whole number of months.")

        tenure_months = int(tenure_months)
        monthly_rate = annual_rate / (12 * 100)

        if monthly_rate == 0:
            monthly_emi = principal / tenure_months
        else:
            factor = (1 + monthly_rate) ** tenure_months
            monthly_emi = principal * monthly_rate * factor / (factor - 1)

        total_payment = monthly_emi * tenure_months

        return {
            "monthly_emi": monthly_emi,
            "total_payment": total_payment,
            "total_interest": total_payment - principal,
        }

    @classmethod
    def present_value(cls, future_value, annual_rate, time_years):
        future_value = cls._validate_number(future_value, "Future value", 0)
        annual_rate = cls._validate_number(annual_rate, "Annual rate", 0)
        time_years = cls._validate_number(time_years, "Time", 0)

        return future_value / (1 + annual_rate / 100) ** time_years

    @classmethod
    def future_value(cls, present_value, annual_rate, time_years):
        present_value = cls._validate_number(present_value, "Present value", 0)
        annual_rate = cls._validate_number(annual_rate, "Annual rate", 0)
        time_years = cls._validate_number(time_years, "Time", 0)

        return present_value * (1 + annual_rate / 100) ** time_years

    @classmethod
    def cagr(cls, beginning_value, ending_value, time_years):
        beginning_value = cls._validate_number(
            beginning_value, "Beginning value", 0, True
        )
        ending_value = cls._validate_number(ending_value, "Ending value", 0, True)
        time_years = cls._validate_number(time_years, "Time", 0, True)

        return (
            (ending_value / beginning_value) ** (1 / time_years) - 1
        ) * 100

    @classmethod
    def loan_amortization(cls, principal, annual_rate, tenure_months):
        principal = cls._validate_number(principal, "Loan amount", 0, True)
        annual_rate = cls._validate_number(annual_rate, "Annual rate", 0)
        tenure_months = cls._validate_number(
            tenure_months, "Tenure in months", 0, True
        )

        if not tenure_months.is_integer():
            raise ValueError("Tenure must be a whole number of months.")

        tenure_months = int(tenure_months)
        monthly_rate = annual_rate / (12 * 100)

        if monthly_rate == 0:
            monthly_emi = principal / tenure_months
        else:
            factor = (1 + monthly_rate) ** tenure_months
            monthly_emi = principal * monthly_rate * factor / (factor - 1)

        balance = principal
        schedule = []

        for month in range(1, tenure_months + 1):
            interest = balance * monthly_rate
            principal_paid = monthly_emi - interest

            if month == tenure_months or principal_paid > balance:
                principal_paid = balance
                payment = principal_paid + interest
            else:
                payment = monthly_emi

            balance = max(0.0, balance - principal_paid)

            schedule.append({
                "month": month,
                "payment": payment,
                "principal": principal_paid,
                "interest": interest,
                "remaining_balance": balance,
            })

        total_payment = sum(row["payment"] for row in schedule)

        return {
            "monthly_emi": monthly_emi,
            "total_payment": total_payment,
            "total_interest": total_payment - principal,
            "schedule": schedule,
        }
