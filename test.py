# client_advanced.py
from malayalam_hate_detector import ContinuousMalayalamDetector
import time

class MalayalamHateSpeechApp:
    def __init__(self):
        print("🚀 Initializing Malayalam Hate Speech Detection System...")
        self.detector = ContinuousMalayalamDetector()
        print("✅ System Ready!")
    
    def start_detection_session(self):
        """Start a detection session with custom welcome"""
        print("\n" + "="*50)
        print("        MALAYALAM HATE SPEECH DETECTOR")
        print("        Powered by Advanced AI Technology")
        print("="*50)
        print("🎯 Speak in Malayalam to detect hate speech")
        print("💡 Commands: 'stop' to exit, 'history' to view history")
        print("🔊 Make sure your microphone is working")
        print("-" * 50)
        
        # Start your detection system
        self.detector.start_continuous_detection()
    
    def quick_test(self, text):
        """Test with text input without microphone"""
        print(f"\n🔍 Testing text: '{text}'")
        result = self.detector.analyze_text(text)
        
        if result['prediction'] == 'ABUSIVE':
            print(f"🚨 RESULT: ABUSIVE (Confidence: {result['confidence']:.2%})")
        else:
            print(f"✅ RESULT: NORMAL (Confidence: {result['confidence']:.2%})")
        
        return result

# Usage examples
if __name__ == "__main__":
    app = MalayalamHateSpeechApp()
    
    # Start real-time speech detection
    app.start_detection_session()
    
    # Or test with text directly
    # app.quick_test("പോടാ പട്ടി")
    # app.quick_test("ഇന്ന് കാലാവസ്ഥ നല്ലതാണ്")