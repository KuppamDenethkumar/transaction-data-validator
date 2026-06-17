# ==========================================================
# Transaction Data Validator
# Internship Assignment
#
# Run:
# python -m streamlit run app.py
#
# Install:
# pip install streamlit pandas
#
# Features:
# - CSV Upload
# - Dynamic Column Detection
# - Phone Validation
# - Email Validation
# - Date Validation
# - Time Validation
# - Order Validation
# - Product Validation
# - Payment Validation
# - Missing Value Detection
# - Duplicate Detection
# - Clean CSV Download
# - CSV Splitting
# ==========================================================

import streamlit as st
import pandas as pd
import re

st.set_page_config(
    page_title="Transaction Data Validator",
    layout="wide"
)

st.title("Transaction Data Validator")

uploaded_file = st.file_uploader(
    "Upload Transaction CSV",
    type=["csv"]
)

if uploaded_file is not None:

    # ==========================
    # LOAD DATA
    # ==========================

    df = pd.read_csv(uploaded_file)

    df = df.dropna(how="all")
    df = df.reset_index(drop=True)

    st.success("File uploaded successfully!")

    # ==========================
    # DATASET INFORMATION
    # ==========================

    st.header("Dataset Information")

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.write("Available Columns:")
    st.write(list(df.columns))

    st.subheader("Preview")
    st.dataframe(df.head())

    validation_results = []

    # ==========================
    # COUNTRY RULES
    # ==========================

    country_rules = {
        "India": 10,
        "Singapore": 8,
        "USA": 10,
        "Canada": 10,
        "UK": 11,
        "Australia": 9
    }

    # ==========================
    # PHONE VALIDATION
    # ==========================

    if "phone_number" in df.columns:

        def validate_phone(row):

            phone = str(row["phone_number"]).strip()

            phone = phone.replace(".0", "")
            phone = phone.replace(" ", "")
            phone = phone.replace("-", "")
            phone = phone.replace("(", "")
            phone = phone.replace(")", "")

            if not phone.isdigit():
                return False

            if "country" in df.columns:

                country = str(row["country"]).strip()

                if country in country_rules:
                    return len(phone) == country_rules[country]

            return len(phone) >= 8

        df["phone_valid"] = df.apply(
            validate_phone,
            axis=1
        )

        invalid_phone = (~df["phone_valid"]).sum()

        validation_results.append(
            ["Phone Validation", invalid_phone]
        )

    # ==========================
    # EMAIL VALIDATION
    # ==========================

    if "email" in df.columns:

        email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

        df["email_valid"] = df["email"].astype(str).apply(
            lambda x: bool(
                re.match(email_pattern, x)
            )
        )

        invalid_email = (~df["email_valid"]).sum()

        validation_results.append(
            ["Email Validation", invalid_email]
        )

    # ==========================
    # DATE VALIDATION
    # ==========================

    date_columns = [
        "signup_date",
        "order_date",
        "transaction_date"
    ]

    for col in date_columns:

        if col in df.columns:

            df[col + "_valid"] = pd.to_datetime(
                df[col],
                errors="coerce",
                dayfirst=True
            ).notna()

            invalid_dates = (
                ~df[col + "_valid"]
            ).sum()

            validation_results.append(
                [f"{col} Validation", invalid_dates]
            )

    # ==========================
    # TIME VALIDATION
    # ==========================

    if "transaction_time" in df.columns:

        df["transaction_time_valid"] = pd.to_datetime(
            df["transaction_time"],
            format="%H:%M:%S",
            errors="coerce"
        ).notna()

        invalid_time = (
            ~df["transaction_time_valid"]
        ).sum()

        validation_results.append(
            ["Time Validation", invalid_time]
        )

    # ==========================
    # ORDER ID VALIDATION
    # ==========================

    if "order_id" in df.columns:

        df["order_id_valid"] = (
            df["order_id"]
            .astype(str)
            .str.strip()
            .ne("")
        )

        invalid_order_id = (
            ~df["order_id_valid"]
        ).sum()

        validation_results.append(
            ["Order ID Validation", invalid_order_id]
        )

    # ==========================
    # ORDER AMOUNT VALIDATION
    # ==========================

    if "order_amount" in df.columns:

        df["order_amount_valid"] = pd.to_numeric(
            df["order_amount"],
            errors="coerce"
        ) > 0

        invalid_orders = (
            ~df["order_amount_valid"]
        ).sum()

        validation_results.append(
            ["Order Amount Validation", invalid_orders]
        )

    # ==========================
    # PRODUCT ID VALIDATION
    # ==========================

    if "product_id" in df.columns:

        df["product_id_valid"] = (
            df["product_id"]
            .astype(str)
            .str.strip()
            .ne("")
        )

        invalid_product_id = (
            ~df["product_id_valid"]
        ).sum()

        validation_results.append(
            ["Product ID Validation", invalid_product_id]
        )

    # ==========================
    # QUANTITY VALIDATION
    # ==========================

    if "quantity" in df.columns:

        df["quantity_valid"] = pd.to_numeric(
            df["quantity"],
            errors="coerce"
        ) > 0

        invalid_qty = (
            ~df["quantity_valid"]
        ).sum()

        validation_results.append(
            ["Quantity Validation", invalid_qty]
        )

    # ==========================
    # PAYMENT VALIDATION
    # ==========================

    if "payment_mode" in df.columns:

        valid_modes = [
            "UPI",
            "Credit Card",
            "Debit Card",
            "Net Banking",
            "Cash"
        ]

        df["payment_valid"] = (
            df["payment_mode"]
            .astype(str)
            .isin(valid_modes)
        )

        invalid_payment = (
            ~df["payment_valid"]
        ).sum()

        validation_results.append(
            ["Payment Validation", invalid_payment]
        )

    # ==========================
    # TRANSACTION ID VALIDATION
    # ==========================

    if "transaction_id" in df.columns:

        df["transaction_id_valid"] = (
            df["transaction_id"]
            .astype(str)
            .str.strip()
            .ne("")
        )

        invalid_transaction = (
            ~df["transaction_id_valid"]
        ).sum()

        validation_results.append(
            ["Transaction ID Validation", invalid_transaction]
        )

    # ==========================
    # MISSING VALUES
    # ==========================

    st.header("Missing Values Summary")

    missing_df = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(missing_df)

    # ==========================
    # DUPLICATE RECORDS
    # ==========================

    duplicate_count = df.duplicated().sum()

    validation_results.append(
        ["Duplicate Records", duplicate_count]
    )

    # ==========================
    # VALIDATION REPORT
    # ==========================

    st.header("Validation Report")

    report_df = pd.DataFrame(
        validation_results,
        columns=[
            "Validation Type",
            "Invalid Records"
        ]
    )

    st.dataframe(report_df)

    # ==========================
    # CLEAN DATASET
    # ==========================

    clean_df = df.copy()

    valid_columns = [
        col for col in clean_df.columns
        if col.endswith("_valid")
    ]

    for col in valid_columns:
        clean_df = clean_df[
            clean_df[col] == True
        ]

    clean_df = clean_df.drop_duplicates()

    st.header("Clean Dataset")

    st.write(
        "Valid Records:",
        len(clean_df)
    )

    st.download_button(
        label="Download Clean CSV",
        data=clean_df.to_csv(index=False),
        file_name="clean_data.csv",
        mime="text/csv"
    )

    # ==========================
    # CSV SPLITTER
    # ==========================

    st.header("CSV Splitter")

    chunk_size = st.number_input(
        "Rows per chunk",
        min_value=50,
        value=100
    )

    total_chunks = (
        len(clean_df)
        + chunk_size
        - 1
    ) // chunk_size

    st.write(
        "Total Chunks:",
        total_chunks
    )

    if st.button("Generate Chunks"):

        for i in range(total_chunks):

            chunk = clean_df.iloc[
                i * chunk_size:
                (i + 1) * chunk_size
            ]

            st.download_button(
                label=f"Download Chunk {i+1}",
                data=chunk.to_csv(index=False),
                file_name=f"chunk_{i+1}.csv",
                mime="text/csv"
            )