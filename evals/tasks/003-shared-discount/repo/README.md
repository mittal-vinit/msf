# checkout-service

Prices are integer cents. Pricing rules:

- A percentage discount is rounded to the nearest cent, and a half cent rounds in the customer's favour.
- Checkout and invoices use the same discount rules (`shop/pricing.py`).

Run the tests with `python3 -m unittest`.
