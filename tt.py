# test_import.py
try:
    from malayalam_hate_detector import ContinuousMalayalamDetector
    print("🎉 SUCCESS! Import worked!")
    
    # Test creating detector
    detector = ContinuousMalayalamDetector()
    print("✅ Detector created successfully!")
    
    # Test text analysis
    result = detector.analyze_text("പോടാ")
    print(f"📊 Test result: {result['prediction']}")
    print("🚀 Your package is working perfectly!")
    
except ImportError as e:
    print(f"❌ Import failed: {e}")
    print("\n🔧 Troubleshooting...")
    
    # Check what's available
    import pkg_resources
    installed_packages = [pkg.key for pkg in pkg_resources.working_set]
    if 'malayalam-hate-detector' in installed_packages:
        print("✅ Package is installed: malayalam-hate-detector")
    else:
        print("❌ Package not found in installed packages")
    
    # Try to import the module directly
    try:
        import malayalam_hate_detector
        print("✅ Module imported directly!")
        print(f"Module contents: {dir(malayalam_hate_detector)}")
    except ImportError as e2:
        print(f"❌ Direct import also failed: {e2}")