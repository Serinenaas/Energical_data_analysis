import streamlit as st
import pandas as pd
import plotly.express as px


# Page Config


st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Analytics Dashboard")


# Load Data


df = pd.read_csv("transactions.csv")

df["date_commande"] = pd.to_datetime(df["date_commande"])


# Sidebar Filters


st.sidebar.header("Filters")

wilaya = st.sidebar.multiselect(
    "Wilaya",
    options=sorted(df["wilaya"].unique()),
    default=sorted(df["wilaya"].unique())
)

category = st.sidebar.multiselect(
    "Product Category",
    options=sorted(df["categorie_produit"].unique()),
    default=sorted(df["categorie_produit"].unique())
)

customer = st.sidebar.multiselect(
    "Customer Type",
    options=sorted(df["type_client"].unique()),
    default=sorted(df["type_client"].unique())
)

df = df[
    (df["wilaya"].isin(wilaya)) &
    (df["categorie_produit"].isin(category)) &
    (df["type_client"].isin(customer))
]


# KPIs


total_revenue = df["montant_da"].sum()

total_orders = df["id_commande_anon"].nunique()

total_customers = df["id_client"].nunique()

avg_order = df["montant_da"].mean()

c1,c2,c3,c4 = st.columns(4)

c1.metric("💰 Total Revenue",
          f"{total_revenue:,.0f} DA")

c2.metric("📦 Total Orders",
          total_orders)

c3.metric("👥 Total Customers",
          total_customers)

c4.metric("💵 Average Order Value",
          f"{avg_order:.2f} DA")

st.divider()


# Revenue Trend


monthly = (
    df.groupby(
        df["date_commande"].dt.to_period("M")
    )["montant_da"]
    .sum()
    .reset_index()
)

monthly["date_commande"] = monthly["date_commande"].astype(str)

fig1 = px.line(
    monthly,
    x="date_commande",
    y="montant_da",
    markers=True,
    title="Monthly Revenue Trend"
)


# Revenue by Wilaya


wilaya_sales = (
    df.groupby("wilaya")["montant_da"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    wilaya_sales,
    x="wilaya",
    y="montant_da",
    title="Revenue by Wilaya"
)

left,right = st.columns(2)

left.plotly_chart(fig1,use_container_width=True)

right.plotly_chart(fig2,use_container_width=True)


# Top Products


top_products = (
    df.groupby("produit")["montant_da"]
    .sum()
    .nlargest(10)
    .reset_index()
)

fig3 = px.bar(
    top_products,
    x="produit",
    y="montant_da",
    title="Top 10 Best Selling Products"
)


# Product Categories


categories = (
    df.groupby("categorie_produit")["montant_da"]
    .sum()
    .reset_index()
)

fig4 = px.pie(
    categories,
    names="categorie_produit",
    values="montant_da",
    title="Revenue by Category"
)

left,right = st.columns(2)

left.plotly_chart(fig3,use_container_width=True)

right.plotly_chart(fig4,use_container_width=True)


# Payment Method


payment = (
    df.groupby("moyen_paiement")
    .size()
    .reset_index(name="count")
)

fig5 = px.pie(
    payment,
    names="moyen_paiement",
    values="count",
    title="Payment Methods"
)


# Customer Type


customer_type = (
    df.groupby("type_client")
    .size()
    .reset_index(name="count")
)

fig6 = px.bar(
    customer_type,
    x="type_client",
    y="count",
    title="Customer Type Distribution"
)

left,right = st.columns(2)

left.plotly_chart(fig5,use_container_width=True)

right.plotly_chart(fig6,use_container_width=True)


# Loyal vs New Customers


loyal = (
    df.groupby("nouveau_ou_fidele")
    .size()
    .reset_index(name="count")
)

fig7 = px.pie(
    loyal,
    names="nouveau_ou_fidele",
    values="count",
    title="New vs Loyal Customers"
)


# Order Status


status = (
    df.groupby("statut_commande")
    .size()
    .reset_index(name="count")
)

fig8 = px.bar(
    status,
    x="statut_commande",
    y="count",
    title="Order Status"
)

left,right = st.columns(2)

left.plotly_chart(fig7,use_container_width=True)

right.plotly_chart(fig8,use_container_width=True)


# Quantity Distribution


fig9 = px.histogram(
    df,
    x="quantite",
    nbins=30,
    title="Quantity Distribution"
)

st.plotly_chart(fig9,use_container_width=True)

