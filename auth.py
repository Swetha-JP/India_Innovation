import streamlit as st
import yaml
from yaml.loader import SafeLoader
import streamlit_authenticator as stauth
import bcrypt

def hash_password(password):
    """Hash a password for storing"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def load_auth_config():
    """Load authentication configuration"""
    try:
        with open('config_auth.yaml') as file:
            config = yaml.load(file, Loader=SafeLoader)
        return config
    except:
        # Create default config if not exists
        default_config = {
            'credentials': {
                'usernames': {
                    'admin': {
                        'email': 'admin@mantrimitra.gov.in',
                        'name': 'Administrator',
                        'password': hash_password('admin123')
                    }
                }
            },
            'cookie': {
                'expiry_days': 30,
                'key': 'mantrimitra_auth_key_2024',
                'name': 'mantrimitra_auth_cookie'
            },
            'preauthorized': {
                'emails': ['admin@mantrimitra.gov.in']
            }
        }
        
        with open('config_auth.yaml', 'w') as file:
            yaml.dump(default_config, file, default_flow_style=False)
        
        return default_config

def init_authenticator():
    """Initialize the authenticator"""
    config = load_auth_config()
    
    authenticator = stauth.Authenticate(
        config['credentials'],
        config['cookie']['name'],
        config['cookie']['key'],
        config['cookie']['expiry_days']
    )
    
    return authenticator, config

def show_login_page():
    """Display login page"""
    st.markdown("""
    <div style='text-align: center; padding: 2rem;'>
        <h1>🏛️ MantriMitra</h1>
        <h3>AI Co-Pilot for Public Leaders and Administrators</h3>
        <p style='color: #666;'>Secure Login Required</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.info("""
    **Demo Credentials:**
    - Username: `admin` | Password: `admin123`
    - Username: `minister` | Password: `minister123`
    - Username: `officer` | Password: `officer123`
    """)

def add_new_user(config, username, name, email, password):
    """Add a new user to the system"""
    if username in config['credentials']['usernames']:
        return False, "Username already exists"
    
    config['credentials']['usernames'][username] = {
        'email': email,
        'name': name,
        'password': hash_password(password)
    }
    
    with open('config_auth.yaml', 'w') as file:
        yaml.dump(config, file, default_flow_style=False)
    
    return True, "User added successfully"

def show_user_management(config):
    """Show user management interface for admins"""
    st.subheader("👥 User Management")
    
    # Display existing users
    st.markdown("### Current Users")
    users_data = []
    for username, details in config['credentials']['usernames'].items():
        users_data.append({
            "Username": username,
            "Name": details['name'],
            "Email": details['email']
        })
    
    if users_data:
        import pandas as pd
        df = pd.DataFrame(users_data)
        st.dataframe(df, use_container_width=True)
    
    st.markdown("---")
    
    # Add new user
    st.markdown("### Add New User")
    with st.form("add_user_form"):
        new_username = st.text_input("Username")
        new_name = st.text_input("Full Name")
        new_email = st.text_input("Email")
        new_password = st.text_input("Password", type="password")
        new_password_confirm = st.text_input("Confirm Password", type="password")
        
        submit = st.form_submit_button("Add User")
        
        if submit:
            if not all([new_username, new_name, new_email, new_password]):
                st.error("All fields are required")
            elif new_password != new_password_confirm:
                st.error("Passwords do not match")
            elif len(new_password) < 6:
                st.error("Password must be at least 6 characters")
            else:
                success, message = add_new_user(config, new_username, new_name, new_email, new_password)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
