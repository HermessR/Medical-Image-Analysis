from pymongo import MongoClient
import streamlit as st

def test_mongodb():
    st.title("🚀 Quick MongoDB Test")
    
    try:
        # Try to connect
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        
        # Test connection
        client.admin.command('ping')
        st.success("✅ MongoDB Connected Successfully!")
        
        # Show databases
        dbs = client.list_database_names()
        st.write("📁 Available databases:", dbs)
        
        # Create test database
        db = client.test_database
        test_collection = db.test_collection
        
        # Insert test document
        test_doc = {"message": "Hello from Medical Imaging App!", "timestamp": "2024"}
        result = test_collection.insert_one(test_doc)
        st.success(f"✅ Test document inserted with ID: {result.inserted_id}")
        
        # Read it back
        retrieved = test_collection.find_one({"_id": result.inserted_id})
        st.write("📄 Retrieved document:", retrieved)
        
        # Clean up
        test_collection.delete_one({"_id": result.inserted_id})
        st.info("🧹 Test document cleaned up")
        
        return True
        
    except Exception as e:
        st.error(f"❌ Connection failed: {str(e)}")
        st.info("""
        Troubleshooting tips:
        1. Ensure MongoDB is installed
        2. Run: net start MongoDB (in Admin PowerShell)
        3. Check if MongoDB service is running in Services
        """)
        return False

if __name__ == "__main__":
    test_mongodb()