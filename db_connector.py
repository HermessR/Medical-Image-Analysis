from pymongo import MongoClient, ASCENDING
from pymongo.errors import ConnectionFailure
from config import Config
import streamlit as st

class MedicalDBConnector:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MedicalDBConnector, cls).__new__(cls)
            cls._instance._initialize_connection()
        return cls._instance
    
    def _initialize_connection(self):
        try:
            self.client = MongoClient(Config.MONGODB_URI)
            self.db = self.client[Config.DATABASE_NAME]
            
            # Initialize collections - FIXED with proper error handling
            self.radiologists = self.db[Config.USERS_COLLECTION]
            self.patients = self.db[Config.PATIENTS_COLLECTION]
            self.studies = self.db[Config.STUDIES_COLLECTION]
            self.images = self.db[Config.IMAGES_COLLECTION]
            self.analyses = self.db[Config.ANALYSES_COLLECTION]
            
            self._create_indexes()
            
            st.success("✅ MongoDB connection established successfully")
            
        except ConnectionFailure as e:
            st.error(f"❌ MongoDB connection failed: {e}")
            raise
        except AttributeError as e:
            st.error(f"❌ Configuration error: {e}")
            st.error("Please check your config.py has all required attributes")
            raise
    
    def _create_indexes(self):
        """Create indexes with error handling"""
        try:
            self.radiologists.create_index("email", unique=True)
            self.radiologists.create_index("license_number", unique=True)
            self.patients.create_index("patient_id", unique=True)
            self.analyses.create_index([("study_uid", ASCENDING), ("radiologist_id", ASCENDING)])
        except Exception as e:
            print(f"⚠️ Index creation warning: {e}")
    
    def test_connection(self):
        try:
            self.client.admin.command('ping')
            return True
        except Exception:
            return False

# Singleton instance
medical_db = MedicalDBConnector()