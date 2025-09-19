import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # MongoDB Configuration
    MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
    DATABASE_NAME = "medical_imaging_db"
    
    # Collection Names - ADD THESE
    USERS_COLLECTION = "radiologists"
    PATIENTS_COLLECTION = "patients"  # This was missing!
    STUDIES_COLLECTION = "studies"
    IMAGES_COLLECTION = "medical_images"
    ANALYSES_COLLECTION = "analyses"
    
    # Medical-specific Configuration
    ALLOWED_MODALITIES = ['CT', 'MRI', 'X-RAY', 'ULTRASOUND', 'PET', 'MAMMOGRAPHY']
    BODY_REGIONS = ['HEAD', 'CHEST', 'ABDOMEN', 'PELVIS', 'EXTREMITIES', 'SPINE']
    
    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "medical-imaging-secret-key")
    SESSION_TIMEOUT = 7200  # 2 hours for medical sessions
    
    # File Handling
    MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB for medical images
    ALLOWED_EXTENSIONS = ['.dcm', '.nii', '.nii.gz', '.png', '.jpg', '.jpeg']