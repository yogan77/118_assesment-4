import unittest

# ==========================================
# ⚙️ UNDER TEST: UNDERWRITING FUNCTION
# ==========================================
def calculate_loan_eligibility(
    customer_id: str,
    age: int,
    monthly_salary: float,
    existing_loan_amount: float, 
    credit_score: int,
    employment_type: str,
    requested_loan_amount: float,
    loan_tenure_years: int
) -> dict:
    """Evaluates underwriting criteria and returns financial metrics or errors."""
    # Data Type Exception Handling
    if not isinstance(age, int) or not isinstance(credit_score, int):
        raise TypeError("Age and Credit Score must be integers.")
    if not all(isinstance(x, (int, float)) for x in [monthly_salary, existing_loan_amount, requested_loan_amount, loan_tenure_years]):
        raise TypeError("Salary, existing loans, requested amount, and tenure must be numeric values.")
    if not isinstance(customer_id, str) or not isinstance(employment_type, str):
        raise TypeError("Customer ID and Employment Type must be strings.")

    # Boundary check for Invalid Salary
    if monthly_salary <= 0:
        return {
            "DTI": 100.0, "Eligible Amount": 0.0, "Rate": 0.0, "EMI": 0.0,
            "Status": "Rejected (Invalid salary value)"
        }

    dti_ratio = (existing_loan_amount / monthly_salary) * 100

    # Minimum / Maximum Age Boundary Validation
    if age < 21 or age > 65:
        return {
            "DTI": round(dti_ratio, 2), "Eligible Amount": 0.0, "Rate": 0.0, "EMI": 0.0,
            "Status": "Rejected (Age out of bounds)"
        }

    # Invalid and Poor Credit Score Verification
    if credit_score < 300 or credit_score > 850:
        return {
            "DTI": round(dti_ratio, 2), "Eligible Amount": 0.0, "Rate": 0.0, "EMI": 0.0,
            "Status": "Rejected (Invalid credit score)"
        }
    if credit_score < 600:
        return {
            "DTI": round(dti_ratio, 2), "Eligible Amount": 0.0, "Rate": 0.0, "EMI": 0.0,
            "Status": "Rejected (Poor credit score)"
        }

    # Threshold Check: High DTI or Existing loan exceeding safety margin (e.g. 55% threshold)
    if dti_ratio > 55.0:
        return {
            "DTI": round(dti_ratio, 2), "Eligible Amount": 0.0, "Rate": 0.0, "EMI": 0.0,
            "Status": "Rejected (High debt-to-income ratio)"
        }

    # Risk pricing based on Employment Category
    emp = employment_type.strip().lower()
    if emp == "salaried":
        rate = 10.0
    elif emp == "self-employed":
        rate = 12.0
    elif emp == "freelance":
        rate = 14.0
    else:
        return {
            "DTI": round(dti_ratio, 2), "Eligible Amount": 0.0, "Rate": 0.0, "EMI": 0.0,
            "Status": "Rejected (Invalid employment category)"
        }

    # Boundary Loan Amounts Calculation
    max_emi_pool = (monthly_salary * 0.55) - existing_loan_amount
    r_monthly = (rate / 12) / 100
    n_months = loan_tenure_years * 12

    max_loan_allowed = max_emi_pool * ((1 + r_monthly)**n_months - 1) / (r_monthly * (1 + r_monthly)**n_months)
    eligible_amount = max(0.0, min(requested_loan_amount, max_loan_allowed))

    # EMI Formula accuracy setup
    if eligible_amount > 0:
        emi = eligible_amount * r_monthly * ((1 + r_monthly)**n_months) / (((1 + r_monthly)**n_months) - 1)
        status = "Approved"
    else:
        emi = 0.0
        status = "Rejected (Zero loan capacity)"

    return {
        "DTI": round(dti_ratio, 2),
        "Eligible Amount": round(eligible_amount, 2),
        "Rate": round(rate, 2),
        "EMI": round(emi, 2),
        "Status": status
    }


# ==========================================
# 🧪 QA AUTOMATED UNIT TESTS
# ==========================================
class TestLoanUnderwritingEngine(unittest.TestCase):

    def test_age_boundaries(self):
        """Validates minimum and maximum age constraints."""
        # Under minimum age boundary
        res_young = calculate_loan_eligibility("C01", 20, 50000, 5000, 750, "Salaried", 100000, 3)
        self.assertIn("Rejected", res_young["Status"])
        
        # Upper max age boundary
        res_old = calculate_loan_eligibility("C02", 66, 50000, 5000, 750, "Salaried", 100000, 3)
        self.assertIn("Rejected", res_old["Status"])

    def test_invalid_salary(self):
        """Verifies handling of zero or negative income statements."""
        res_zero = calculate_loan_eligibility("C03", 30, 0, 5000, 750, "Salaried", 100000, 3)
        self.assertIn("Rejected", res_zero["Status"])
        
        res_neg = calculate_loan_eligibility("C04", 30, -2500, 5000, 750, "Salaried", 100000, 3)
        self.assertIn("Rejected", res_neg["Status"])

    def test_poor_credit_score(self):
        """Ensures applicants with poor credit metrics are filtered out."""
        res_poor = calculate_loan_eligibility("C05", 35, 60000, 10000, 520, "Salaried", 200000, 5)
        self.assertIn("Poor credit score", res_poor["Status"])

    def test_high_debt_to_income_and_thresholds(self):
        """Checks handling of existing obligations exceeding system thresholds."""
        # Existing EMI is 35,000 on a 50,000 salary -> 70% DTI
        res_high_dti = calculate_loan_eligibility("C06", 40, 50000, 35000, 780, "Salaried", 50000, 2)
        self.assertGreater(res_high_dti["DTI"], 55.0)
        self.assertIn("High debt-to-income ratio", res_high_dti["Status"])

    def test_employment_categories(self):
        """Verifies risk-pricing differences across employment models."""
        res_sal = calculate_loan_eligibility("C07", 28, 100000, 0, 800, "Salaried", 100000, 5)
        res_self = calculate_loan_eligibility("C08", 28, 100000, 0, 800, "Self-Employed", 100000, 5)
        
        self.assertEqual(res_sal["Rate"], 10.0)
        self.assertEqual(res_self["Rate"], 12.0)

    def test_boundary_loan_amounts(self):
        """Tests calculation constraints on massive requested amounts."""
        # Salary allows a small loan, but user asks for 99,000,000
        res = calculate_loan_eligibility("C09", 35, 40000, 5000, 720, "Salaried", 99000000, 3)
        self.assertLess(res["Eligible Amount"], 99000000)
        self.assertGreater(res["Eligible Amount"], 0.0)

    def test_emi_calculation_accuracy(self):
        """Asserts exact mathematical correctness of the compound EMI formula."""
        # Fixed deterministic scenario
        res = calculate_loan_eligibility("C10", 30, 100000, 0, 800, "Salaried", 100000, 1)
        # Principal = 100,000, Rate = 10% annual (0.008333 monthly), Months = 12
        # Target EMI should be exactly ~8791.59
        self.assertAlmostEqual(res["EMI"], 8791.59, places=1)

    def test_invalid_input_handling(self):
        """Ensures clear workflow flags for unrecognized structural inputs."""
        res = calculate_loan_eligibility("C11", 30, 60000, 0, 750, "Unemployed/InvalidType", 100000, 3)
        self.assertIn("Invalid employment category", res["Status"])

    def test_exception_handling(self):
        """Ensures application safely catches and raises clear execution type issues."""
        with self.assertRaises(TypeError):
            # Age passed incorrectly as string instead of Int
            calculate_loan_eligibility("C12", "Thirty-Five", 60000, 0, 750, "Salaried", 100000, 3)


if __name__ == "__main__":
    unittest.main()

