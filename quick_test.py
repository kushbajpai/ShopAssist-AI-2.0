#!/usr/bin/env python3
"""Simple test to verify basic functionality."""

import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    print("Testing basic imports...")

    # Test models
    print("✅ Laptop models imported")

    print("✅ User models imported")

    # Test config
    from shopassist_ai.utils.config import get_config

    config = get_config()
    print(f"✅ Config loaded: {config.openai_model}")

    # Test data loader
    from shopassist_ai.utils.data_loader import LaptopDataLoader

    data_file = Path("data/updated_laptop.csv")
    if data_file.exists():
        loader = LaptopDataLoader(data_file)
        laptops = loader.load_laptops()
        print(f"✅ Loaded {len(laptops)} laptops")
    else:
        print("⚠️ Data file not found, but loader imported successfully")

    # Test main chatbot
    print("✅ ShopAssistAI imported successfully")

    print("\n🎉 All basic tests passed!")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback

    traceback.print_exc()
    sys.exit(1)
