
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="CSV Data Viewer",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 CSV Data Viewer")
st.write("Upload, explore, filter and visualize your CSV data.")

# Upload CSV file
uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    # Read CSV file
    try:
        df = pd.read_csv(uploaded_file)

        st.success("CSV file uploaded successfully!")

        # Dataset overview
        st.subheader("Dataset Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Rows", df.shape[0])
        col2.metric("Total Columns", df.shape[1])
        col3.metric("Missing Values", int(df.isnull().sum().sum()))

        # Display dataset
        st.subheader("CSV Data Table")

        st.dataframe(
            df,
            use_container_width=True,
            height=400
        )

        # Search functionality
        st.subheader("Search Data")

        search_text = st.text_input(
            "Enter text to search in the dataset"
        )

        if search_text:
            filtered_df = df[
                df.astype(str).apply(
                    lambda column: column.str.contains(
                        search_text,
                        case=False,
                        na=False
                    )
                ).any(axis=1)
            ]
        else:
            filtered_df = df

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        st.write("Matching Records:", len(filtered_df))

        # Column information
        st.subheader("Column Information")

        column_info = pd.DataFrame({
            "Column Name": df.columns,
            "Data Type": df.dtypes.astype(str).values,
            "Missing Values": df.isnull().sum().values
        })

        st.dataframe(
            column_info,
            use_container_width=True
        )

        # Visualization
        st.subheader("Data Visualization")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if len(numeric_columns) > 0:

            chart_type = st.selectbox(
                "Select Chart Type",
                ["Bar Chart", "Line Chart", "Histogram"]
            )

            selected_column = st.selectbox(
                "Select Numeric Column",
                numeric_columns
            )

            if chart_type == "Bar Chart":

                fig = px.bar(
                    df,
                    y=selected_column,
                    title=f"Bar Chart of {selected_column}"
                )

            elif chart_type == "Line Chart":

                fig = px.line(
                    df,
                    y=selected_column,
                    title=f"Line Chart of {selected_column}"
                )

            else:

                fig = px.histogram(
                    df,
                    x=selected_column,
                    title=f"Histogram of {selected_column}"
                )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No numeric columns available for visualization.")

        # Download filtered data
        st.subheader("Download Data")

        csv_data = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Filtered CSV",
            data=csv_data,
            file_name="filtered_data.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Error reading CSV file: {e}")

else:
    st.info("Please upload a CSV file to get started.")
