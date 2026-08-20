from loan_processing_system import LoanProcessingSystem

class LoanProcessingQA:
    def __init__(self):
        self.tests_run = 0
        self.tests_passed = 0

    def run_all_tests(self):
        print("====================================================")
        print("STARTING LOAN PROCESSING SYSTEM QA TEST SUITE")
        print("====================================================\n")

        self.test_minimum_age_boundary()
        self.test_maximum_age_boundary()
        self.test_invalid_salary()
        self.test_poor_credit_score()
        self.test_high_existing_loan_and_dti()
        self.test_different_employment_categories()
        self.test_boundary_loan_amounts()
        self.test_emi_calculation_accuracy()
        self.test_invalid_input_handling()

        print("\n====================================================")
        print(f"QA TEST SUMMARY: {self.tests_passed} / {self.tests_run} PASSED")
        print("====================================================")

    def assert_test(self, test_name: str, condition: bool):
        self.tests_run += 1
        if condition:
            self.tests_passed += 1
            print(f"[PASS] {test_name}")
        else:
            print(f"[FAIL] {test_name}")

    def test_minimum_age_boundary(self):
        # Underage application edge case
        app1 = LoanProcessingSystem("C001", 17, 25000, 0, 720, "Salaried", 50000, 12)
        app1.process_loan_application()
        self.assert_test("Underage Applicant (17) rejected via validation parameters", 
                         not app1.is_approved and "Validation Error" in app1.rejection_reason)

        # Exact Minimum Age pass check
        app2 = LoanProcessingSystem("C002", 18, 25000, 0, 720, "Salaried", 50000, 12)
        app2.process_loan_application()
        self.assert_test("Edge Case: Exact Minimum Age (18) passed validation layer", 
                         "Validation Error" not in app2.rejection_reason)

    def test_maximum_age_boundary(self):
        # Overage application edge case
        app1 = LoanProcessingSystem("C003", 66, 40000, 0, 750, "Salaried", 100000, 24)
        app1.process_loan_application()
        self.assert_test("Overage Applicant (66) rejected via validation parameters", 
                         not app1.is_approved and "Validation Error" in app1.rejection_reason)

    def test_invalid_salary(self):
        # Negative income verification
        app1 = LoanProcessingSystem("C004", 30, -5000, 0, 700, "Salaried", 50000, 12)
        app1.process_loan_application()
        self.assert_test("Negative Income Input handles clean runtime exception state", 
                         not app1.is_approved and "Validation Error" in app1.rejection_reason)

    def test_poor_credit_score(self):
        # Risk assessment structural score drop
        app1 = LoanProcessingSystem("C005", 35, 30000, 0, 520, "Salaried", 40000, 24)
        app1.process_loan_application()
        self.assert_test("Subprime Credit Score (520) explicitly denied under risk bounds", 
                         not app1.is_approved and "credit" in app1.rejection_reason.lower())

    def test_high_existing_loan_and_dti(self):
        # DTI expansion ratio breach
        app1 = LoanProcessingSystem("C006", 40, 20000, 300000, 750, "Salaried", 50000, 12)
        app1.process_loan_application()
        self.assert_test("Excessive existing debt causing unsafe DTI values drops application", 
                         not app1.is_approved and "debt-to-income" in app1.rejection_reason.lower())

    def test_different_employment_categories(self):
        # Multiplier assessment for Self-Employed risk profile
        self_employed = LoanProcessingSystem("C007", 28, 50000, 0, 760, "Self-Employed", 450000, 36)
        self_employed.process_loan_application()
        self.assert_test("Self-Employed allocation checks lower dynamic maximum caps correctly", 
                         not self_employed.is_approved and "exceeds maximum eligible limit" in self_employed.rejection_reason)

        # Non-employed zero verification check
        unemployed = LoanProcessingSystem("C008", 28, 15000, 0, 700, "Unemployed", 20000, 12)
        unemployed.process_loan_application()
        self.assert_test("Unemployed classification causes deterministic business rule decline", 
                         not unemployed.is_approved and "employed" in unemployed.rejection_reason.lower())

    def test_boundary_loan_amounts(self):
        # Out-of-bounds dynamic ceiling test
        app1 = LoanProcessingSystem("C009", 32, 20000, 0, 720, "Salaried", 250000, 24)  # Multiplier limit is 200,000
        app1.process_loan_application()
        self.assert_test("Requested sum breaking max income allocation ratio handles rejection", 
                         not app1.is_approved and "exceeds maximum eligible limit" in app1.rejection_reason)

    def test_emi_calculation_accuracy(self):
        # Formula correctness evaluation against target financial values 
        # P = 100,000 | R = 7.5% | N = 12 Months -> Target EMI is ~$8,675.71
        app1 = LoanProcessingSystem("C010", 30, 80000, 0, 800, "Salaried", 100000, 12)
        app1.process_loan_application()
        variance = abs(app1.emi - 8675.71)
        self.assert_test("EMI compound calculation conforms precisely to banking formula benchmarks", variance < 1.0)

    def test_invalid_input_handling(self):
        # Typeless empty input evaluation 
        app1 = LoanProcessingSystem(" ", 30, 50000, 0, 700, "Salaried", 50000, 12)
        app1.process_loan_application()
        self.assert_test("Blank / Empty Customer ID caught by strict sanitization check", 
                         not app1.is_approved and "Validation Error" in app1.rejection_reason)


if __name__ == "__main__":
    suite = LoanProcessingQA()
    suite.run_all_tests()
