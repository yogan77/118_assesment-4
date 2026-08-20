def calculate_loan_eligibility(
    customer_id: str,
    age: int,
    monthly_salary: float,
    existing_loan_amount: float,  # Treated as total monthly debt/EMI obligations
    credit_score: int,
    employment_type: str,
    requested_loan_amount: float,
    loan_tenure_years: int
) -> dict:
    """
    Evaluates loan underwriting requirements using standard financial formulas.
    Returns: DTI, Eligible Amount, Interest Rate, EMI, and Approval Status.
    """
    
    # 1. Base Eligibility Filters (Age & Credit Boundaries)
    if age < 21 or age > 65:
        pre_dti = round((existing_loan_amount / monthly_salary) * 100, 2) if monthly_salary > 0 else 100.0
        return {
            "Debt-to-Income Ratio (%)": pre_dti,
            "Eligible Loan Amount": 0.0,
            "Interest Rate (% p.a.)": 0.0,
            "EMI": 0.0,
            "Approval Status": "Rejected (Age must be between 21 and 65)"
        }
        
    if credit_score < 300 or credit_score > 850:
        pre_dti = round((existing_loan_amount / monthly_salary) * 100, 2) if monthly_salary > 0 else 100.0
        return {
            "Debt-to-Income Ratio (%)": pre_dti,
            "Eligible Loan Amount": 0.0,
            "Interest Rate (% p.a.)": 0.0,
            "EMI": 0.0,
            "Approval Status": "Rejected (Invalid Credit Score range)"
        }

    # 2. Calculate Debt-to-Income (DTI) Ratio
    if monthly_salary <= 0:
        return {
            "Debt-to-Income Ratio (%)": 100.0,
            "Eligible Loan Amount": 0.0,
            "Interest Rate (% p.a.)": 0.0,
            "EMI": 0.0,
            "Approval Status": "Rejected (Monthly salary must be greater than 0)"
        }
        
    dti_ratio = (existing_loan_amount / monthly_salary) * 100

    # Auto-rejection threshold for high risk profile
    if dti_ratio > 50.0 or credit_score < 600:
        return {
            "Debt-to-Income Ratio (%)": round(dti_ratio, 2),
            "Eligible Loan Amount": 0.0,
            "Interest Rate (% p.a.)": 0.0,
            "EMI": 0.0,
            "Approval Status": "Rejected (High DTI or Poor Credit Score)"
        }

    # 3. Determine Interest Rate based on Credit Risk Pricing
    if credit_score >= 750:
        base_rate = 8.5
    elif credit_score >= 700:
        base_rate = 10.0
    elif credit_score >= 600:
        base_rate = 12.5
    else:
        base_rate = 15.0

    # Apply employment profile risk markup
    emp_type_clean = employment_type.strip().lower()
    if emp_type_clean == "self-employed":
        base_rate += 1.5
    elif emp_type_clean != "salaried":
        base_rate += 2.5  # Higher risk markup for freelance/other structures

    annual_interest_rate = base_rate
    monthly_interest_rate = (annual_interest_rate / 12) / 100
    total_months = loan_tenure_years * 12

    # 4. Calculate Maximum Eligible Loan Amount (FOIR Method)
    # Total combined debt cannot exceed 60% of monthly salary
    max_total_emi_allowed = monthly_salary * 0.60
    max_new_emi_allowed = max_total_emi_allowed - existing_loan_amount

    if max_new_emi_allowed <= 0:
        return {
            "Debt-to-Income Ratio (%)": round(dti_ratio, 2),
            "Eligible Loan Amount": 0.0,
            "Interest Rate (% p.a.)": round(annual_interest_rate, 2),
            "EMI": 0.0,
            "Approval Status": "Rejected (Insufficient disposable income for new debt)"
        }

    # Present value of an annuity formula to find the maximum possible loan principal
    max_eligible_loan = max_new_emi_allowed * ((1 + monthly_interest_rate)**total_months - 1) / (monthly_interest_rate * (1 + monthly_interest_rate)**total_months)
    
    # Cap eligibility at the user's requested amount
    eligible_loan_amount = min(requested_loan_amount, max_eligible_loan)

    # 5. Calculate Final EMI for the eligible principal
    if eligible_loan_amount > 0:
        emi = eligible_loan_amount * monthly_interest_rate * ((1 + monthly_interest_rate)**total_months) / (((1 + monthly_interest_rate)**total_months) - 1)
        status = "Approved"
    else:
        eligible_loan_amount = 0.0
        emi = 0.0
        status = "Rejected (Calculated eligibility fell below minimum system thresholds)"

    return {
        "Debt-to-Income Ratio (%)": round(dti_ratio, 2),
        "Eligible Loan Amount": round(eligible_loan_amount, 2),
        "Interest Rate (% p.a.)": round(annual_interest_rate, 2),
        "EMI": round(emi, 2),
        "Approval Status": status
    }


# ==========================================
# EXAMPLE EXECUTION RUN
# ==========================================
if __name__ == "__main__":
    print("--- Running Application Pipeline ---")
    
    output = calculate_loan_eligibility(
        customer_id="CUST-88391",
        age=34,
        monthly_salary=60000.0,
        existing_loan_amount=12000.0,
        credit_score=765,
        employment_type="Salaried",
        requested_loan_amount=500000.0,
        loan_tenure_years=5
    )
    
    for metric, value in output.items():
        print(f"{metric}: {value}")

