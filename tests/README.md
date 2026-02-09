# Tests
Unit tests were not implemented for this project.

Testing was performed manually using different input scenarios to ensure correct functionality and robustness of the application.

Test Cases:
1. Valid expense input
   - Input: Amount = 1500, Category = Food, Date = 2024-01-15
   - Expected Result: Expense added successfully
   - Status: Passed

2. Invalid amount input
   - Input: Amount = -500 or non-numeric value
   - Expected Result: Error message displayed and input rejected
   - Status: Passed

3. Invalid date format
   - Input: 15-01-2024
   - Expected Result: Error message prompting correct format
   - Status: Passed

4. Monthly report generation
   - Input: Month = 2024-01
   - Expected Result: Correct total monthly expense displayed
   - Status: Passed

These test cases confirm that the application handles both valid and invalid inputs correctly and performs as expected.
