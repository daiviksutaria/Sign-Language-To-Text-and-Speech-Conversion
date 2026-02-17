#!/usr/bin/env python3
"""
Simple test script to check if we can load the model and basic imports work.
This helps isolate dependency issues.
"""

print("Testing basic imports...")

try:
    import cv2
    print("✓ opencv-python imported successfully")
except Exception as e:
    print(f"✗ opencv-python failed: {e}")

try:
    import numpy as np
    print(f"✓ numpy {np.__version__} imported successfully")
except Exception as e:
    print(f"✗ numpy failed: {e}")

try:
    from tensorflow.keras.models import load_model
    print("✓ tensorflow.keras imported successfully")
except Exception as e:
    print(f"✗ tensorflow.keras failed: {e}")

try:
    from cvzone.HandTrackingModule import HandDetector
    print("✓ cvzone.HandTrackingModule imported successfully")
except Exception as e:
    print(f"✗ cvzone.HandTrackingModule failed: {e}")

try:
    import flask
    print("✓ flask imported successfully")
except Exception as e:
    print(f"✗ flask failed: {e}")

print("\nTesting model loading...")
try:
    model = load_model('cnn8grps_rad1_model.h5')
    print("✓ Model loaded successfully!")
    print(f"Model input shape: {model.input_shape}")
    print(f"Model output shape: {model.output_shape}")
except Exception as e:
    print(f"✗ Model loading failed: {e}")

print("\nTesting camera access...")
try:
    camera = cv2.VideoCapture(0)
    if camera.isOpened():
        print("✓ Camera accessed successfully")
        camera.release()
    else:
        print("✗ Camera not accessible")
except Exception as e:
    print(f"✗ Camera test failed: {e}")

print("\nTest completed!")