CREATE TABLE IF NOT EXISTS dim_fund (

    amfi_code INTEGER PRIMARY KEY,
    fund_house TEXT,
    scheme_name TEXT,
    category TEXT,
    sub_category TEXT,
    plan TEXT,
    launch_date DATE,
    benchmark TEXT,
    expense_ratio_pct FLOAT,
    exit_load_pct FLOAT,
    min_sip_amount FLOAT,
    min_lumpsum_amount FLOAT,
    fund_manager TEXT,
    risk_category TEXT,
    sebi_category_code TEXT

);

CREATE TABLE IF NOT EXISTS fact_nav (

    nav_id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code INTEGER,
    date DATE,
    nav FLOAT,

    FOREIGN KEY(amfi_code)
    REFERENCES dim_fund(amfi_code)

);


CREATE TABLE IF NOT EXISTS fact_transactions (

    txn_id INTEGER PRIMARY KEY AUTOINCREMENT,
    investor_id TEXT,
    transaction_date DATE,
    amfi_code INTEGER,
    transaction_type TEXT,
    amount_inr FLOAT,
    state TEXT,
    city TEXT,
    city_tier TEXT,
    age_group TEXT,
    gender TEXT,
    annual_income_lakh FLOAT,
    payment_mode TEXT,
    kyc_status TEXT,

    FOREIGN KEY(amfi_code)
    REFERENCES dim_fund(amfi_code)

);


CREATE TABLE IF NOT EXISTS fact_performance (

    performance_id INTEGER PRIMARY KEY AUTOINCREMENT,

    amfi_code INTEGER,
    scheme_name TEXT,
    fund_house TEXT,
    category TEXT,
    plan TEXT,

    return_1yr_pct FLOAT,
    return_3yr_pct FLOAT,
    return_5yr_pct FLOAT,

    benchmark_3yr_pct FLOAT,

    alpha FLOAT,
    beta FLOAT,

    sharpe_ratio FLOAT,
    sortino_ratio FLOAT,

    std_dev_ann_pct FLOAT,
    max_drawdown_pct FLOAT,

    aum_crore INTEGER,

    expense_ratio_pct FLOAT,

    morningstar_rating INTEGER,

    risk_grade TEXT,

    FOREIGN KEY(amfi_code)
    REFERENCES dim_fund(amfi_code)

);


CREATE TABLE IF NOT EXISTS fact_aum (

    aum_id INTEGER PRIMARY KEY AUTOINCREMENT,

    date DATE,

    fund_house TEXT,

    aum_lakh_crore FLOAT,

    aum_crore FLOAT,

    num_schemes INTEGER

);


CREATE TABLE IF NOT EXISTS dim_date (

    date DATE PRIMARY KEY,
    year INTEGER,
    month INTEGER,
    quarter INTEGER

);