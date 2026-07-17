import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="College Admission Predictor",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #dbeafe, #f8fafc);
}

.title {
    text-align: center;
    color: #1e3a8a;
    font-size: 55px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #374151;
    font-size: 24px;
    margin-bottom: 30px;
}

div.stButton > button {
    width: 100%;
    height: 3em;
    font-size: 20px;
    border-radius: 10px;
}

[data-testid="stSidebar"] {
    background-color: #e0f2fe;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<div class='title'>🎓 College Admission Predictor</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Find Your Dream, Target and Safe Colleges</div>",
    unsafe_allow_html=True
)

df = pd.read_csv("josaa_2025_round6.csv")

df["Opening Rank"] = pd.to_numeric(
    df["Opening Rank"],
    errors="coerce"
)

df["Closing Rank"] = pd.to_numeric(
    df["Closing Rank"],
    errors="coerce"
)

df = df.dropna()

col1, col2 = st.columns(2)

with col1:
    rank = st.number_input(
        "Enter JEE Main Rank",
        min_value=1,
        value=10000
    )

    category = st.selectbox(
        "Select Category",
        sorted(df["Seat Type"].unique())
    )

    gender = st.selectbox(
        "Select Gender",
        sorted(df["Gender"].unique())
    )

    quota = st.selectbox(
        "Select Quota",
        sorted(df["Quota"].unique())
    )

with col2:
    home_state = st.text_input(
        "Enter Home State"
    )

    college_type = st.selectbox(
        "Select College Type",
        ["All", "IIT", "NIT", "IIIT", "GFTI"]
    )

    branch_preference = st.selectbox(
        "Select Branch Preference",
        ["All"] + sorted(df["Academic Program Name"].unique())
    )

    max_results = st.slider(
        "Number of Recommendations",
        5,
        50,
        20
    )

if st.button("Predict Colleges"):

    filtered_df = df[
        (df["Seat Type"] == category) &
        (df["Gender"] == gender) &
        (df["Quota"] == quota)
    ]

    if college_type == "IIT":
        filtered_df = filtered_df[
            filtered_df["Institute"].str.contains(
                "Indian Institute of Technology",
                case=False,
                na=False
            )
        ]

    elif college_type == "NIT":
        filtered_df = filtered_df[
            filtered_df["Institute"].str.contains(
                "National Institute of Technology",
                case=False,
                na=False
            )
        ]

    elif college_type == "IIIT":
        filtered_df = filtered_df[
            filtered_df["Institute"].str.contains(
                "Information Technology",
                case=False,
                na=False
            )
        ]

    elif college_type == "GFTI":
        filtered_df = filtered_df[
            ~filtered_df["Institute"].str.contains(
                "Indian Institute of Technology|National Institute of Technology|Information Technology",
                case=False,
                na=False
            )
        ]

    if branch_preference != "All":
        filtered_df = filtered_df[
            filtered_df["Academic Program Name"] == branch_preference
        ]

    recommendations = []

    for _, row in filtered_df.iterrows():

        closing_rank = row["Closing Rank"]

        if rank <= closing_rank * 0.8:
            category_type = "Safe"
            probability = 90

        elif rank <= closing_rank:
            category_type = "Target"
            probability = 70

        elif rank <= closing_rank * 1.2:
            category_type = "Dream"
            probability = 40

        else:
            continue

        recommendations.append([
            row["Institute"],
            row["Academic Program Name"],
            int(row["Opening Rank"]),
            int(closing_rank),
            category_type,
            probability
        ])

    result_df = pd.DataFrame(
        recommendations,
        columns=[
            "Institute",
            "Branch",
            "Opening Rank",
            "Closing Rank",
            "Category",
            "Admission Probability (%)"
        ]
    )

    result_df = result_df.sort_values(
        by="Admission Probability (%)",
        ascending=False
    )

    st.metric(
        "Recommended Colleges",
        len(result_df)
    )

    safe_df = result_df[
        result_df["Category"] == "Safe"
    ].head(max_results)

    target_df = result_df[
        result_df["Category"] == "Target"
    ].head(max_results)

    dream_df = result_df[
        result_df["Category"] == "Dream"
    ].head(max_results)

    st.subheader("🟢 Safe Colleges")
    st.dataframe(safe_df, use_container_width=True)

    st.subheader("🟡 Target Colleges")
    st.dataframe(target_df, use_container_width=True)

    st.subheader("🔴 Dream Colleges")
    st.dataframe(dream_df, use_container_width=True)