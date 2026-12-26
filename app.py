import streamlit as st
import pandas as pd

from database import (
    create_tables,
    add_product,
    get_products
)

create_tables()

st.set_page_config(
    page_title="Super Store Management",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Super Store Management System")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Dashboard",
        "Add Product",
        "View Products",
        "Data Analytics"
    ]
)

# Dashboard

if menu == "Dashboard":

    st.header("Admin Dashboard")

    products = get_products()

    col1, col2 = st.columns(2)

    col1.metric("Total Products", len(products))

    col2.metric(
        "Total Stock",
        sum(p[4] for p in products)
    )


# Add Product

elif menu == "Add Product":

    st.header("Add New Product")

    name = st.text_input("Product Name")

    category = st.text_input("Category")

    price = st.number_input(
        "Price",
        min_value=0.0
    )

    stock = st.number_input(
        "Stock",
        min_value=0,
        step=1
    )

    if st.button("Save Product"):

        if name.strip() and category.strip():

            add_product(
                name,
                category,
                price,
                stock
            )

            st.success("Product added successfully!")

        else:
            st.error("Enter product name and category.")


# View Products

elif menu == "View Products":

    st.header("Product Inventory")

    products = get_products()

    df = pd.DataFrame(
        products,
        columns=[
            "ID",
            "Product",
            "Category",
            "Price",
            "Stock"
        ]
    )

    st.dataframe(df, use_container_width=True)


# Data Analytics

elif menu == "Data Analytics":

    st.header("Sales Data Analytics")

    from data_analysis import load_sales_data

    df = load_sales_data()

    if not df.empty:

        st.metric(
            "Total Revenue",
            f"₹{df['total'].sum():,.2f}"
        )

        st.subheader("Sales Records")

        st.dataframe(df)

        st.subheader("Category-wise Revenue")

        chart = df.groupby("category")["total"].sum()

        st.bar_chart(chart)

    else:

        st.info("No sales data available.")