#!/usr/bin/env python3
"""Quick test script to verify ShopAssist AI installation and functionality."""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def test_imports():
    """Test that all modules can be imported."""
    try:
        from shopassist_ai import ShopAssistAI
        from shopassist_ai.models.laptop import Laptop, RequirementLevel
        from shopassist_ai.models.user import UserRequirements
        from shopassist_ai.utils.config import get_config
        from shopassist_ai.utils.data_loader import LaptopDataLoader

        # Use the imports minimally to avoid unused import warnings
        _ = (ShopAssistAI, Laptop, RequirementLevel, UserRequirements, get_config, LaptopDataLoader)

        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False


def test_configuration():
    """Test configuration loading."""
    try:
        from shopassist_ai.utils.config import get_config

        config = get_config()
        print(f"✅ Configuration loaded: {config.openai_model}")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False


def test_data_loading():
    """Test data file loading."""
    try:
        from shopassist_ai.utils.data_loader import LaptopDataLoader

        data_file = project_root / "data" / "updated_laptop.csv"

        if not data_file.exists():
            print(f"❌ Data file not found: {data_file}")
            return False

        loader = LaptopDataLoader(data_file)
        laptops = loader.load_laptops()
        print(f"✅ Loaded {len(laptops)} laptops from data file")
        return True
    except Exception as e:
        print(f"❌ Data loading error: {e}")
        return False


def test_models():
    """Test data models."""
    try:
        from shopassist_ai.models.laptop import RequirementLevel
        from shopassist_ai.models.user import UserRequirements

        # Test user requirements model
        user_req = UserRequirements(
            gpu_intensity=RequirementLevel.HIGH,
            display_quality=RequirementLevel.MEDIUM,
            portability=RequirementLevel.LOW,
            multitasking=RequirementLevel.HIGH,
            processing_speed=RequirementLevel.HIGH,
            budget=100000,
        )

        # Test conversion to function args
        args = user_req.to_function_args()
        expected_keys = [
            "gpu intensity",
            "display quality",
            "portability",
            "multitasking",
            "processing speed",
            "budget",
        ]

        if all(key in args for key in expected_keys):
            print("✅ User requirements model working correctly")
            return True
        else:
            print("❌ User requirements model missing keys")
            return False

    except Exception as e:
        print(f"❌ Model testing error: {e}")
        return False


def test_basic_functionality():
    """Test basic chatbot functionality without API calls."""
    try:
        from shopassist_ai.core.recommender import RecommendationEngine
        from shopassist_ai.utils.data_loader import LaptopDataLoader

        data_file = project_root / "data" / "updated_laptop.csv"
        if not data_file.exists():
            print("❌ Cannot test functionality without data file")
            return False

        # Test recommendation engine
        loader = LaptopDataLoader(data_file)
        engine = RecommendationEngine(loader)

        # Test with sample requirements
        user_req = {
            "gpu intensity": "high",
            "display quality": "medium",
            "portability": "medium",
            "multitasking": "high",
            "processing speed": "high",
            "budget": 100000,
        }

        recommendations = engine.get_recommendations(user_req)
        print(f"✅ Recommendation engine found {len(recommendations)} matches")
        return True

    except Exception as e:
        print(f"❌ Functionality test error: {e}")
        return False


def main():
    """Run all tests."""
    print("🧪 Testing ShopAssist AI Installation")
    print("=" * 50)

    tests = [
        ("Module Imports", test_imports),
        ("Configuration", test_configuration),
        ("Data Loading", test_data_loading),
        ("Data Models", test_models),
        ("Basic Functionality", test_basic_functionality),
    ]

    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Testing {test_name}...")
        result = test_func()
        results.append((test_name, result))

    print("\n" + "=" * 50)
    print("📊 Test Results:")

    all_passed = True
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        emoji = "✅" if result else "❌"
        print(f"{emoji} {test_name}: {status}")
        if not result:
            all_passed = False

    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All tests passed! ShopAssist AI is ready to use.")
        print("\n📝 Next steps:")
        print("1. Set your OpenAI API key in .env file")
        print("2. Run: shopassist chat")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
