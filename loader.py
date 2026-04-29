"""
Amazon Dataset Loader — cleans and enriches the raw CSV.
"""
import pandas as pd
import numpy as np
import os

def load_data():
    base = os.path.dirname(__file__)
    path = os.path.join(base, 'data', 'amazon.csv')
    df = pd.read_csv(path)

    # ── Price cleaning ────────────────────────────────────────────────────────
    df['discounted_price'] = (
        df['discounted_price'].astype(str)
        .str.replace('[₹,]', '', regex=True).str.strip()
    )
    df['actual_price'] = (
        df['actual_price'].astype(str)
        .str.replace('[₹,]', '', regex=True).str.strip()
    )
    df['discount_percentage'] = (
        df['discount_percentage'].astype(str)
        .str.replace('%', '', regex=False).str.strip()
    )
    df['rating_count'] = (
        df['rating_count'].astype(str)
        .str.replace(',', '', regex=False).str.strip()
    )
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    for col in ['discounted_price', 'actual_price', 'discount_percentage', 'rating_count']:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    df.dropna(subset=['discounted_price', 'actual_price', 'rating'], inplace=True)
    df['rating_count'] = df['rating_count'].fillna(0)
    df['discount_percentage'] = df['discount_percentage'].fillna(0)

    # ── Category hierarchy ────────────────────────────────────────────────────
    cat_split = df['category'].str.split('|')
    df['main_category'] = cat_split.str[0].str.replace('&', ' & ')
    df['sub_category']  = cat_split.str[1].fillna('Other').str.replace('&', ' & ')
    df['leaf_category'] = cat_split.str[-1].fillna('Other')

    # ── Derived metrics ───────────────────────────────────────────────────────
    df['savings']         = df['actual_price'] - df['discounted_price']
    df['revenue_proxy']   = df['discounted_price'] * np.log1p(df['rating_count'])
    df['value_score']     = (df['rating'] / 5) * (1 + df['discount_percentage'] / 100)
    df['popularity_score']= np.log1p(df['rating_count']) * df['rating']

    # ── Discount buckets ──────────────────────────────────────────────────────
    bins   = [-1, 10, 25, 50, 75, 101]
    labels = ['0–10%', '11–25%', '26–50%', '51–75%', '76–100%']
    df['discount_bucket'] = pd.cut(df['discount_percentage'], bins=bins, labels=labels)

    # ── Price tiers ───────────────────────────────────────────────────────────
    pbins   = [0, 500, 1500, 5000, 20000, df['discounted_price'].max()+1]
    plabels = ['Budget (< ₹500)', 'Mid (₹500–1.5K)', 'Premium (₹1.5K–5K)',
               'High-End (₹5K–20K)', 'Luxury (₹20K+)']
    df['price_tier'] = pd.cut(df['discounted_price'], bins=pbins, labels=plabels)

    # ── Rating buckets ────────────────────────────────────────────────────────
    rbins   = [0, 3, 3.5, 4, 4.5, 5.1]
    rlabels = ['< 3.0', '3.0–3.5', '3.5–4.0', '4.0–4.5', '4.5–5.0']
    df['rating_bucket'] = pd.cut(df['rating'], bins=rbins, labels=rlabels)

    # ── Short product name ────────────────────────────────────────────────────
    df['short_name'] = df['product_name'].str[:45] + '…'

    return df
