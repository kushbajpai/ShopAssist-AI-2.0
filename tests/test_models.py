"""Tests for data models."""

from shopassist_ai.models.laptop import Laptop, RequirementLevel
from shopassist_ai.models.user import UserRequirements


class TestLaptop:
    """Test cases for Laptop model."""

    def test_laptop_creation(self):
        """Test laptop model creation."""
        laptop = Laptop(
            brand="Dell",
            model_name="Inspiron",
            core="i5",
            cpu_manufacturer="Intel",
            clock_speed="2.4 GHz",
            ram_size="8GB",
            storage_type="SSD",
            display_type="LCD",
            display_size='15.6"',
            graphics_processor="Intel UHD",
            screen_resolution="1920x1080",
            os="Windows 10",
            laptop_weight="2.5 kg",
            special_features="Backlit Keyboard",
            warranty="1 year",
            average_battery_life="6 hours",
            price="35,000",
            description="Test laptop",
            laptop_feature="{'gpu intensity': 'medium', 'display quality': 'medium'}",
        )

        assert laptop.brand == "Dell"
        assert laptop.price_numeric == 35000

    def test_price_numeric_property(self):
        """Test price conversion to numeric."""
        laptop = Laptop(
            brand="Test",
            model_name="Test",
            core="i5",
            cpu_manufacturer="Intel",
            clock_speed="2.4 GHz",
            ram_size="8GB",
            storage_type="SSD",
            display_type="LCD",
            display_size='15.6"',
            graphics_processor="Intel UHD",
            screen_resolution="1920x1080",
            os="Windows 10",
            laptop_weight="2.5 kg",
            special_features="Test",
            warranty="1 year",
            average_battery_life="6 hours",
            price="1,50,000",
            description="Test",
            laptop_feature="{}",
        )
        assert laptop.price_numeric == 150000


class TestUserRequirements:
    """Test cases for UserRequirements model."""

    def test_user_requirements_creation(self):
        """Test user requirements model creation."""
        requirements = UserRequirements(
            gpu_intensity=RequirementLevel.HIGH,
            display_quality=RequirementLevel.MEDIUM,
            portability=RequirementLevel.LOW,
            multitasking=RequirementLevel.HIGH,
            processing_speed=RequirementLevel.HIGH,
            budget=100000,
        )

        assert requirements.gpu_intensity == RequirementLevel.HIGH
        assert requirements.budget == 100000

    def test_to_function_args(self):
        """Test conversion to function arguments."""
        requirements = UserRequirements(
            gpu_intensity=RequirementLevel.HIGH,
            display_quality=RequirementLevel.MEDIUM,
            portability=RequirementLevel.LOW,
            multitasking=RequirementLevel.HIGH,
            processing_speed=RequirementLevel.HIGH,
            budget=100000,
        )

        args = requirements.to_function_args()
        expected = {
            "gpu intensity": "high",
            "display quality": "medium",
            "portability": "low",
            "multitasking": "high",
            "processing speed": "high",
            "budget": 100000,
        }

        assert args == expected
