from config import Config

def test_config():
    print("🧪 Testing Config Class...")
    
    # Check all required attributes
    required_attributes = [
        'MONGODB_URI', 'DATABASE_NAME', 'USERS_COLLECTION', 
        'PATIENTS_COLLECTION', 'STUDIES_COLLECTION', 
        'IMAGES_COLLECTION', 'ANALYSES_COLLECTION'
    ]
    
    missing_attributes = []
    
    for attr in required_attributes:
        if hasattr(Config, attr):
            print(f"✅ {attr}: {getattr(Config, attr)}")
        else:
            print(f"❌ {attr}: MISSING")
            missing_attributes.append(attr)
    
    if missing_attributes:
        print(f"\n❌ Missing attributes: {missing_attributes}")
        return False
    else:
        print("\n✅ All required attributes are present!")
        return True

if __name__ == "__main__":
    test_config()