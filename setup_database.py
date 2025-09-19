import os
import subprocess
import time

def setup_mongodb():
    print("🔧 Setting up MongoDB for Medical Imaging App...")
    
    # Check if MongoDB service is running
    try:
        print("Checking MongoDB service...")
        result = subprocess.run(['net', 'start'], capture_output=True, text=True)
        if 'MongoDB' in result.stdout:
            print("✅ MongoDB service is running")
        else:
            print("⚠️ MongoDB service not found. Starting it...")
            subprocess.run(['net', 'start', 'MongoDB'], check=True)
            time.sleep(3)
            print("✅ MongoDB service started")
    except Exception as e:
        print(f"❌ Error starting MongoDB: {e}")
        print("Please ensure MongoDB is installed and try again.")
        return False
    
    # Create .env file automatically
    env_content = """MONGODB_URI=mongodb://localhost:27017/
SECRET_KEY=your-super-secret-medical-key-2024
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    print("✅ Created .env file with MongoDB configuration")
    
    return True

def test_connection():
    print("\n🧪 Testing MongoDB connection...")
    try:
        from pymongo import MongoClient
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        print("✅ MongoDB connection successful!")
        
        # Show database info
        dbs = client.list_database_names()
        print(f"📊 Available databases: {dbs}")
        
        return True
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
        return False

if __name__ == "__main__":
    print("🩺 Medical Imaging App - Database Setup")
    print("=" * 50)
    
    if setup_mongodb():
        if test_connection():
            print("\n🎉 Setup completed successfully!")
            print("\nNext steps:")
            print("1. Run: streamlit run test_database.py")
            print("2. Then run: streamlit run app.py")
        else:
            print("\n❌ Setup failed. Please check MongoDB installation.")
    else:
        print("\n❌ Setup failed.")