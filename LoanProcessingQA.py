from loan_processing_system import LoanProcessingSystem

def test_age_boundaries():
    try:
        # Lower edge condition verification (Underage)
        LoanProcessingSystem("C001", 17, 5000, 0, 750, "Salaried", 10000, 24)
        print("[FAIL] Under-age input did not trigger error handling.")
    except ValueError as e:
        print(f"[PASS] Age validation rule worked correctly: {e}")

def test_invalid_salary():
    try:
        # Upper edge parameter system failure verification
        LoanProcessingSystem("C002", 30, -500, 0, 750, "Salaried", 10000, 24)
        print("[FAIL] Zero/Negative income managed to pass boundary conditions.")
    except ValueError as e:
        print(f"[PASS] Invalid salary structure blocked successfully: {e}")

def test_poor_credit_score():
    system = LoanProcessingSystem("C003", 35, 6000, 0, 450, "Salaried", 50000, 36)
    system.process_loan()
    if "Rejected (Poor Credit Score)" in system.status:
        print("[PASS] Sub-600 risk framework safely locked and rejected.")
    else:
        print(f"[FAIL] Credit screening breakdown. Status: {system.status}")

def test_high_debt_to_income():
    # Customer loaded up on existing debts relative to salary capacity
    system = LoanProcessingSystem("C004", 40, 3000, 140000, 720, "Self-Employed", 40000, 12)
    system.process_loan()
    if "High Debt-To-Income" in system.status:
        print("[PASS] Multi-layer leveraged credit checked and blocked.")
    else:
        print(f"[FAIL] Allowed structural over-leveraging pattern. Status: {system.status}")

def test_emi_calculation_accuracy():
    system = LoanProcessingSystem("C005", 28, 10000, 0, 800, "Salaried", 10000, 12)
    system.process_loan()
    if system.emi > 0 and not math.isnan(system.emi):
        print(f"[PASS] Core math execution successful. Target EMI: ${system.emi:.2f}")
    else:
        print("[FAIL] Amortization parsing equation failure.")

if __name__ == "__main__":
    print("--- Initializing Python Quality Assurance Test Plan --- \n")
    test_age_boundaries()
    test_invalid_salary()
    test_poor_credit_score()
    test_high_debt_to_income()
    test_emi_calculation_accuracy()
