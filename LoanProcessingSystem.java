public class LoanProcessingSystem {
    // Inputs
    private String customerId;
    private int age;
    private double monthlySalary;
    private double existingLoanAmount;
    private int creditScore;
    private String employmentType; 
    private double requestedLoanAmount;
    private int loanTenureMonths;

    // Outputs / Calculated fields
    private double debtToIncomeRatio;
    private double eligibleLoanAmount;
    private double interestRate;
    private double emi;
    private String approvalStatus;

    // Constructor
    public LoanProcessingSystem(String customerId, int age, double monthlySalary, double existingLoanAmount,
                                int creditScore, String employmentType, double requestedLoanAmount, int loanTenureMonths) {
        this.customerId = customerId;
        this.age = age;
        this.monthlySalary = monthlySalary;
        this.existingLoanAmount = existingLoanAmount;
        this.creditScore = creditScore;
        this.employmentType = employmentType;
        this.requestedLoanAmount = requestedLoanAmount;
        this.loanTenureMonths = loanTenureMonths;
    }

    // Execution Entry Point with Hardcoded Default Inputs
    public static void main(String[] args) {
        System.out.println("--- Banking Loan Approval System ---");
        System.out.println("Loading default sample profile details...\n");

        try {
            // Hardcoded Default Profile Inputs
            String id = "CUST-98745";
            int age = 32;
            double salary = 6500.00;
            double existingLoan = 12000.00;
            int score = 740;
            String empType = "SALARIED";
            double reqAmount = 45000.00;
            int tenure = 36;

            // Display selected profile configuration to user
            System.out.println("--- Input Profile Applied ---");
            System.out.println("Customer ID: " + id);
            System.out.println("Age: " + age);
            System.out.println("Monthly Salary: $" + salary);
            System.out.println("Existing Debt Balance: $" + existingLoan);
            System.out.println("Credit Score: " + score);
            System.out.println("Employment Profile: " + empType);
            System.out.println("Requested Borrowing Sum: $" + reqAmount);
            System.out.println("Repayment Period: " + tenure + " months");

            // Execute logic operations
            LoanProcessingSystem program = new LoanProcessingSystem(id, age, salary, existingLoan, score, empType, reqAmount, tenure);
            program.processLoan();

            // Display Results
            System.out.println("\n--- Processing Results ---");
            System.out.printf("Calculated Debt-to-Income Ratio: %.2f%%\n", program.getDebtToIncomeRatio() * 100);
            System.out.printf("Maximum Eligible Loan Ceiling: $%.2f\n", program.getEligibleLoanAmount());
            System.out.printf("Assigned Core Interest Rate: %.2f%%\n", program.getInterestRate() * 100);
            System.out.printf("Calculated Monthly Installment (EMI): $%.2f\n", program.getEmi());
            System.out.println("Final Application Screening Decision: " + program.getApprovalStatus());

        } catch (Exception e) {
            System.out.println("\nSystem Processing Aborted: " + e.getMessage());
        }
    }

    // Processing Logic Business Methods
    public void processLoan() {
        validateInputs();

        // Standard approximation formula for baseline profile evaluation 
        this.debtToIncomeRatio = (existingLoanAmount * 0.05) / monthlySalary; 

        // Core dynamic tiered evaluation configurations
        if (creditScore >= 750) {
            this.interestRate = 0.07; 
        } else if (creditScore >= 650) {
            this.interestRate = 0.10; 
        } else {
            this.interestRate = 0.15; 
        }

        if (creditScore < 600 || debtToIncomeRatio > 0.50) {
            this.eligibleLoanAmount = 0;
        } else {
            this.eligibleLoanAmount = monthlySalary * 40;
        }

        // Amortized payment formula
        if (eligibleLoanAmount > 0 && requestedLoanAmount <= eligibleLoanAmount) {
            double monthlyRate = interestRate / 12;
            this.emi = (requestedLoanAmount * monthlyRate * Math.pow(1 + monthlyRate, loanTenureMonths)) 
                       / (Math.pow(1 + monthlyRate, loanTenureMonths) - 1);
        } else {
            this.emi = 0;
        }

        // Processing decision mapping criteria
        if (age < 18 || age > 65) {
            this.approvalStatus = "REJECTED: Age Policy Violation";
        } else if (creditScore < 600) {
            this.approvalStatus = "REJECTED: Poor Credit Score";
        } else if (debtToIncomeRatio > 0.55) {
            this.approvalStatus = "REJECTED: High Debt-to-Income Ratio";
        } else if (requestedLoanAmount > eligibleLoanAmount) {
            this.approvalStatus = "REJECTED: Exceeds Eligible Limit";
        } else {
            this.approvalStatus = "APPROVED";
        }
    }

    private void validateInputs() {
        if (monthlySalary <= 0) throw new IllegalArgumentException("Salary must be greater than zero.");
        if (creditScore < 300 || creditScore > 850) throw new IllegalArgumentException("Invalid Credit Score range (300-850).");
        if (requestedLoanAmount <= 0) throw new IllegalArgumentException("Requested loan must be a positive number.");
        if (loanTenureMonths <= 0) throw new IllegalArgumentException("Tenure must be a positive number of months.");
    }

    // Getters
    public double getDebtToIncomeRatio() { return debtToIncomeRatio; }
    public double getEligibleLoanAmount() { return eligibleLoanAmount; }
    public double getInterestRate() { return interestRate; }
    public double getEmi() { return emi; }
    public String getApprovalStatus() { return approvalStatus; }
}
