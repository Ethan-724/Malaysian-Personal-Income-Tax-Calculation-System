import os
import pandas as pd


def register_user(user_id, ic_number):
    user_id = user_id.strip()
    ic_number = ic_number.strip()

    if user_id == "":
        return False, "User ID cannot be empty."

    if len(ic_number) != 12 or not ic_number.isdigit():
        return False, "Invalid IC! Please enter exactly 12 digits (no dashes)."

    if os.path.exists("users.csv"):
        df = pd.read_csv("users.csv", dtype=str)
        existing_users = list(df["User ID"])
        if user_id in existing_users:
            return False, "This User ID already exists. Please use another one."
    else:
        df = pd.DataFrame(columns=["User ID", "IC Number"])

    user_list = [user_id, ic_number]
    user_dict = {
        "User ID": user_list[0],
        "IC Number": user_list[1]
    }

    new_df = pd.DataFrame([user_dict])
    df = pd.concat([df, new_df], ignore_index=True)
    df.to_csv("users.csv", index=False)

    last_four = ic_number[-4:]
    return True, f"Registration successful! Your password is {last_four}."


def login_user(user_id, password):
    user_id = user_id.strip()
    password = password.strip()

    if not os.path.exists("users.csv"):
        return False, "No users registered yet. Please register first."

    df = pd.read_csv("users.csv", dtype=str)

    for i in range(len(df)):
        saved_id = df.loc[i, "User ID"]
        saved_ic = df.loc[i, "IC Number"]

        if saved_id == user_id:
            if password == saved_ic[-4:]:
                return True, f"Login successful! Welcome, {user_id}."
            else:
                return False, "Incorrect password! Enter the last 4 digits of your IC."

    return False, "User ID not found. Please register first."


def calculate_tax(user_id, annual_income, total_relief, test_case_id="None"):
    chargeable_income = annual_income - total_relief
    if chargeable_income < 0:
        chargeable_income = 0.0

    if chargeable_income <= 5000:
        tax_before_rebate = 0.0
    elif chargeable_income <= 20000:
        tax_before_rebate = (chargeable_income - 5000) * 0.01
    elif chargeable_income <= 35000:
        tax_before_rebate = 150 + (chargeable_income - 20000) * 0.03
    elif chargeable_income <= 50000:
        tax_before_rebate = 600 + (chargeable_income - 35000) * 0.06
    elif chargeable_income <= 70000:
        tax_before_rebate = 1500 + (chargeable_income - 50000) * 0.11
    elif chargeable_income <= 100000:
        tax_before_rebate = 3700 + (chargeable_income - 70000) * 0.19
    elif chargeable_income <= 400000:
        tax_before_rebate = 9400 + (chargeable_income - 100000) * 0.25
    elif chargeable_income <= 600000:
        tax_before_rebate = 84400 + (chargeable_income - 400000) * 0.26
    elif chargeable_income <= 2000000:
        tax_before_rebate = 136400 + (chargeable_income - 600000) * 0.28
    else:
        tax_before_rebate = 528400 + (chargeable_income - 2000000) * 0.30

    if chargeable_income <= 35000:
        tax_rebate = 400.0
    else:
        tax_rebate = 0.0

    final_tax = tax_before_rebate - tax_rebate
    if final_tax < 0:
        final_tax = 0.0

    record_list = [
        user_id,
        test_case_id,
        2026,
        round(annual_income, 2),
        round(total_relief, 2),
        round(chargeable_income, 2),
        round(tax_before_rebate, 2),
        round(tax_rebate, 2),
        round(final_tax, 2)
    ]

    record_dict = {
        "User ID": record_list[0],
        "Test Case ID": record_list[1],
        "Year of Assessment": record_list[2],
        "Annual Income": record_list[3],
        "Total Tax Relief": record_list[4],
        "Chargeable Income": record_list[5],
        "Tax Before Rebate": record_list[6],
        "Tax Rebate": record_list[7],
        "Final Tax Payable": record_list[8]
    }

    return record_dict

def save_records(records_list, is_test_case=False):
    new_df = pd.DataFrame(records_list)

    if os.path.exists("tax_records.csv"):
        existing_df = pd.read_csv(
            "tax_records.csv",
            dtype={"User ID": str, "Test Case ID": str},
            keep_default_na=False
        )
        if is_test_case:
            existing_df = existing_df[~existing_df["Test Case ID"].isin(["T01", "T02", "T03", "T04", "T05"])]
        combined_df = pd.concat([existing_df, new_df], ignore_index=True)
    else:
        combined_df = new_df

    combined_df.to_csv("tax_records.csv", index=False)
    print("Records successfully saved to tax_records.csv!")

def view_records(user_id=None, show_all=True):
    if not os.path.exists("tax_records.csv"):
        print("No tax records found yet (tax_records.csv does not exist).")
        return

    df = pd.read_csv(
        "tax_records.csv",
        dtype={"User ID": str, "Test Case ID": str},
        keep_default_na=False
    )

    if not show_all:
        df = df[(df["User ID"] == user_id) & (df["Test Case ID"] == "None")]

    if df.empty:
        print("No matching tax records found.")
    else:
        print("\n" + df.to_string(index=False) + "\n")


def run_test_cases(user_id):
    test_cases = [
        ["T01", 9000, 9000],
        ["T02", 40000, 9000],
        ["T03", 65000, 14000],
        ["T04", 120000, 18000],
        ["T05", 83000, 12000]
    ]

    results_list = []
    for case in test_cases:
        tc_id = case[0]
        income = case[1]
        relief = case[2]

        record = calculate_tax(user_id, income, relief, test_case_id=tc_id)
        results_list.append(record)

    save_records(results_list, is_test_case=True)
    df_tests = pd.DataFrame(results_list)
    print("\n--- Completed Test Cases (T01 - T05) ---")
    print(df_tests.to_string(index=False) + "\n")