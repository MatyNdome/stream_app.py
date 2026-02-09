import streamlit as st
import pandas as pd
from PIL import Image
import io

# Configuration de la page
st.set_page_config(page_title="Album Photo Chat", layout="wide")

# Charger les données des utilisateurs
@st.cache_data
def load_users():
    try:
        df = pd.read_csv('users.csv')
    except:
        data = {
            'name': ['root', 'admin', 'user1'],
            'password': ['root123', 'admin123', 'user123'],
            'email': ['root@example.com', 'admin@example.com', 'user1@example.com'],
            'failed_login_attempts': [0, 0, 0],
            'logged_in': [False, False, False],
            'role': ['admin', 'admin', 'user']
        }
        df = pd.DataFrame(data)
        df.to_csv('users.csv', index=False)
    return df

# Initialiser la session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'page' not in st.session_state:
    st.session_state.page = "Accueil"

# Fonction de connexion
def login(username, password):
    users_df = load_users()
    user = users_df[(users_df['name'] == username) & (users_df['password'] == password)]
    
    if not user.empty:
        st.session_state.logged_in = True
        st.session_state.username = username
        return True
    return False

# Fonction de déconnexion
def logout():
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.page = "Accueil"

# Page de login
if not st.session_state.logged_in:
    st.markdown("<h1 style='text-align: center;'>Login</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        with st.container():
            st.markdown("### ")
            username = st.text_input("Username", value="root", key="username_input")
            password = st.text_input("Password", type="password", key="password_input")
            
            if st.button("Login", use_container_width=True):
                # Vérifier que les deux champs sont remplis
                if not username or not password:
                    st.warning("Les champs username et mot de passe doivent être remplie")
                else:
                    # Vérifier les identifiants
                    if login(username, password):
                        st.rerun()
                    else:
                        st.error("Identifiants incorrects")

# Page principale après connexion
else:
    # Sidebar
    with st.sidebar:
        st.button("Déconnexion", on_click=logout, use_container_width=True)
        st.markdown(f"### Bienvenue *{st.session_state.username}*")
        st.markdown("---")
        
        # Menu de navigation avec émojis
        if st.button(" Accueil", use_container_width=True, 
                    type="primary" if st.session_state.page == "Accueil" else "secondary"):
            st.session_state.page = "Accueil"
            
        if st.button(" Les photos de mon chat", use_container_width=True,
                    type="primary" if st.session_state.page == "Photos" else "secondary"):
            st.session_state.page = "Photos"
    
    # Contenu principal
    if st.session_state.page == "Accueil":
        st.markdown("<h1 style='text-align: center;'>Bienvenue sur ma page</h1>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.image("https://media.giphy.com/media/3o7abKhOpu0NwenH3O/giphy.gif", 
                    caption="Image de bienvenue", use_container_width=True)
    
    elif st.session_state.page == "Photos":
        st.markdown("<h1 style='text-align: center;'>Bienvenue dans l'album de mon chat 🐱</h1>", 
                   unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.image("https://i.imgflip.com/2hgfw.jpg", 
                    caption="Grumpy Cat", use_container_width=True)
        
        with col2:
            st.image("https://i.pinimg.com/736x/6c/3c/52/6c3c5222b8a8e2f0d9d0a5e5f4b9c1d0.jpg", 
                    caption="Cool Cat", use_container_width=True)
        
        with col3:
            st.image("https://i.pinimg.com/originals/c8/26/65/c82665e9c89c0bc7e6c5b0a7e9e5c8e5.jpg", 
                    caption="Sleepy Cat", use_container_width=True)