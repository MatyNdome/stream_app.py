import streamlit as st
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.title("Manipulation de données et création de graphiques")


st.subheader("Quel dataset veux-tu utiliser")
dataset_choice = st.selectbox("", ["flights", "tips", "titanic", "iris"])


if dataset_choice == "flights":
    df = sns.load_dataset("flights")
elif dataset_choice == "tips":
    df = sns.load_dataset("tips")
elif dataset_choice == "titanic":
    df = sns.load_dataset("titanic")
else:
    df = sns.load_dataset("iris")


st.dataframe(df)


st.subheader("Choisissez la colonne X")
col_x = st.selectbox("", df.columns, key="col_x")


st.subheader("Choisissez la colonne Y")
col_y = st.selectbox("", df.columns, key="col_y")


st.subheader("Quel graphique veux-tu utiliser ?")
chart_type = st.selectbox("", ["bar_chart", "scatter_chart", "line_chart"])


fig, ax = plt.subplots(figsize=(10, 6))

if chart_type == "bar_chart":
    
    if df[col_x].dtype in ['int64', 'float64'] and df[col_y].dtype in ['int64', 'float64']:
        grouped_data = df.groupby(col_x)[col_y].mean()
        ax.bar(grouped_data.index, grouped_data.values)
    else:
        grouped_data = df.groupby(col_x)[col_y].sum()
        ax.bar(grouped_data.index, grouped_data.values)
    ax.set_xlabel(col_x)
    ax.set_ylabel(col_y)
    
elif chart_type == "scatter_chart":
    ax.scatter(df[col_x], df[col_y])
    ax.set_xlabel(col_x)
    ax.set_ylabel(col_y)
    
elif chart_type == "line_chart":
    if df[col_x].dtype in ['int64', 'float64'] and df[col_y].dtype in ['int64', 'float64']:
        grouped_data = df.groupby(col_x)[col_y].mean()
        ax.plot(grouped_data.index, grouped_data.values, marker='o')
    else:
        grouped_data = df.groupby(col_x)[col_y].sum()
        ax.plot(grouped_data.index, grouped_data.values, marker='o')
    ax.set_xlabel(col_x)
    ax.set_ylabel(col_y)

plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)


st.subheader("")
show_corr = st.checkbox("Afficher la matrice de corrélation")

if show_corr:
    st.subheader("Ma matrice de corrélation")
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    
    if len(numeric_cols) > 0:
        corr_matrix = df[numeric_cols].corr()
        
        fig_corr, ax_corr = plt.subplots(figsize=(10, 8))
        
        im = ax_corr.imshow(corr_matrix, cmap='RdPu', vmin=0.93, vmax=1)
        
        
        ax_corr.set_xticks(np.arange(len(numeric_cols)))
        ax_corr.set_yticks(np.arange(len(numeric_cols)))
        ax_corr.set_xticklabels(numeric_cols)
        ax_corr.set_yticklabels(numeric_cols)
        
     
        plt.setp(ax_corr.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
        
       
        cbar = plt.colorbar(im, ax=ax_corr)
        
        plt.tight_layout()
        st.pyplot(fig_corr)
    else:
        st.warning("Aucune colonne numérique disponible pour calculer la corrélation")