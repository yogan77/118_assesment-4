import math

class LoanProcessingSystem:
    def __init__(self, customer_id: str, age: int, monthly_salary: float, 
                 existing_loan_amount: float, credit_score: int, 
                 employment_type: str, requested_loan_amount: float, loan_tenure_months: int):
        
        self.customer_id = customer_id
        self.age = age
        self.monthly_salary = monthly_salary
        self.existing_loan_amount = existing_loan_amount
        self.credit_score = credit_score
        self.employment_type = employment_type  # "Salaried" or "Self-Employed"
        self.requested_loan_amount = requested_loan_amount
        self.loan_tenure_months = loan_tenure_months

        # Calculated Properties
        self.debt_to_income_ratio = 0.0
        self.eligible_loan_amount = 0.0
        self.interest_rate = 0.0
        self.emi = 0.0
        self.status = "Pending"
        
        self._validate_inputs()

    def _validate_inputs(self):
        """Validates critical business rule boundaries during object setup."""
        if self.age < 18 or self.age > 65:
            raise ValueError("Invalid age limits: Must be between 18 and 65.")
        if self.monthly_salary <= 0:
            raise ValueError("Invalid salary: Must be a positive amount.")
        if not (300 <= self.credit_score <= 850):
            raise ValueError("Invalid credit score: Must be between 300 and 850.")
        if self.loan_tenure_months <= 0:
            raise ValueError("Tenure must be positive.")

    def process_loan(self):
        """Executes banking calculations and decides validation status."""
        # 1. Base Interest Rate Determination
        if self.credit_score < 600:
            self.status = "Rejected (Poor Credit Score)"
            return
        elif self.credit_score < 700:
            self.interest_rate = 0.12  # 12% APR
        else:
            self.interest_rate = 0.085  # 8.5% APR

        # 2. Maximum Credit Limit Assignment
        self.eligible_loan_amount = self.monthly_salary * 20

        # 3. Standard Amortization EMI Calculation Formula
        monthly_rate = self.interest_rate / 12
        self.emi = (self.requested_loan_amount * monthly_rate * math.pow(1 + monthly_rate, self.loan_tenure_months)) / \
                   (math.pow(1 + monthly_rate, self.loan_tenure_months) - 1)

        # 4. Debt-To-Income Processing
        existing_monthly_obligations = self.existing_loan_amount * 0.02
        self.debt_to_income_ratio = (existing_monthly_obligations + self.emi) / self.monthly_salary

        # 5. Dynamic Rules Matrix Enforcement
        if self.requested_loan_amount > self.eligible_loan_amount:
            self.status = "Rejected (Exceeds Eligible Amount)"
        elif self.debt_to_income_ratio > 0.50:
            self.status = "Rejected (High Debt-To-Income)"
        else:
            self.status = "Approved"
