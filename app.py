import streamlit as st
from dataset_manager import user_manager, data_manager, image_processor
from dataset_manager import get_current_user, is_authenticated, logout, require_auth

def main():
    st.set_page_config(
        page_title="Medical Imaging Analysis",
        page_icon="🩺",
        layout="wide"
    )
    
    # Initialize session state
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user' not in st.session_state:
        st.session_state.user = None
    
    # Show login if not authenticated
    if not st.session_state.authenticated:
        show_login_page()
    else:
        show_main_dashboard()

def show_login_page():
    """Display login/registration page"""
    st.title("🩺 Medical Imaging Analysis Platform")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        with st.form("login_form"):
            email = st.text_input("🏥 Email")
            password = st.text_input("🔑 Password", type="password")
            license_number = st.text_input("📋 License Number")
            
            if st.form_submit_button("Login"):
                user, message = user_manager.authenticate_radiologist(email, password)
                if user and user.get('license_number') == license_number:
                    st.session_state.user = user
                    st.session_state.authenticated = True
                    st.success(f"Welcome Dr. {user.get('full_name')}!")
                    st.rerun()
                else:
                    st.error(message)
    
    with tab2:
        with st.form("register_form"):
            col1, col2 = st.columns(2)
            with col1:
                full_name = st.text_input("Full Name")
                username = st.text_input("Username")
                email = st.text_input("Email")
                password = st.text_input("Password", type="password")
            with col2:
                license_number = st.text_input("License Number")
                hospital_id = st.text_input("Hospital ID")
                specialty = st.selectbox("Specialty", [
                    "General Radiology", "Neuroradiology", "Cardiothoracic",
                    "Musculoskeletal", "Pediatric", "Emergency"
                ])
                confirm_password = st.text_input("Confirm Password", type="password")
            
            if st.form_submit_button("Register"):
                if password == confirm_password:
                    user_id, message = user_manager.create_radiologist(
                        username, email, password, full_name,
                        license_number, hospital_id, specialty
                    )
                    if user_id:
                        st.success("Registration successful! Please login.")
                    else:
                        st.error(message)
                else:
                    st.error("Passwords don't match")

@require_auth()
def show_main_dashboard():
    """Main dashboard for authenticated users"""
    user = get_current_user()
    
    st.sidebar.title(f"Welcome, Dr. {user.get('full_name', '')}")
    st.sidebar.button("🚪 Logout", on_click=logout)
    
    # Your existing dashboard code here
    st.title("Medical Image Analysis Dashboard")
    
    # File upload and processing
    uploaded_file = st.file_uploader("Upload medical image", type=['png', 'jpg', 'jpeg', 'dcm'])
    
    if uploaded_file:
        image = image_processor.load_image(uploaded_file)
        if image:
            st.image(image, caption="Uploaded Image", use_container_width=True)
            
            if st.button("Analyze Image"):
                metrics = image_processor.calculate_metrics(image)
                findings = image_processor.generate_medical_findings(metrics)
                
                # Store analysis in MongoDB
                analysis_data = {
                    'metrics': metrics,
                    'findings': findings,
                    'diagnosis': 'Preliminary analysis complete',
                    'confidence_score': metrics.get('Accuracy', 0) * 100
                }
                
                image_data = {
                    'filename': uploaded_file.name,
                    'modality': 'X-RAY' if uploaded_file.type.startswith('image/') else 'DICOM'
                }
                
                analysis_id, message = data_manager.store_image_analysis(
                    image_data, analysis_data, str(user['_id'])
                )
                
                if analysis_id:
                    st.success("Analysis completed and stored!")
                    st.json(metrics)
                else:
                    st.error(f"Error storing analysis: {message}")

if __name__ == "__main__":
    main()