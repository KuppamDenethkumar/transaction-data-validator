This application is designed to process transaction datasets containing customer details, order-level details, product-level details, and payment information.

The platform dynamically detects available columns and performs relevant validations.

Supported Validations:
- Country-specific phone number validation
- Email validation
- Date and time validation
- Payment mode validation
- Order amount validation
- Product quantity validation
- Missing value detection
- Duplicate record detection
- General data integrity checks

Output Features:
- Cleaned and validated CSV download
- Automatic CSV chunk generation
- Validation summary dashboard

The solution is scalable and can process different transaction datasets without requiring schema changes.

## Installation

pip install -r requirements.txt

## Run

python -m streamlit run app.py