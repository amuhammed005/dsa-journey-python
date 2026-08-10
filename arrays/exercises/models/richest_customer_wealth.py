"""Solutions for finding the customer with the greatest total wealth."""


class Solution:
    """Calculate the greatest total wealth across customer accounts."""

    def richest_customer_wealth_solution_one(self, accounts: list[list[int]]) -> str:
        """
        Return the largest total wealth among all customers.

        Args:
            accounts: A list where each inner list contains one customer's
                balances across their bank accounts.

        Returns:
            The total balance of a customer's wealth
        """
        balance = 0
        customer_id = 0
        for index, account in enumerate(accounts):
            if balance < sum(account):
                balance = sum(account)
                customer_id = index

        return f"CustomerID: {customer_id}\nTotal Wealth: ${round(balance, 2)}"

    def richest_customer_wealth_solution_two(self, accounts: list[list[int]]) -> int:
        """
        Return the largest total wealth among all customers.

        Args:
            accounts: A list where each inner list contains one customer's
                balances across their bank accounts.

        Returns:
            The highest total wealth held by any customer.

        Time Complexity:
            O(m * n), where m is the number of customers and n is the average
            number of accounts per customer.

        Space Complexity:
            O(1), excluding the input.
        """
        return max(sum(account) for account in accounts)
