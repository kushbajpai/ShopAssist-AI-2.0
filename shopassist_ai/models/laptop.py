"""Data models for laptop information."""

from __future__ import annotations
from enum import Enum
from typing import Optional, TYPE_CHECKING

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from .user_requirements import UserRequirements


class RequirementLevel(str, Enum):
    """Enumeration for requirement levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class LaptopFeatures(BaseModel):
    """Model for laptop feature requirements."""

    gpu_intensity: RequirementLevel = Field(
        description="GPU performance requirement level"
    )
    display_quality: RequirementLevel = Field(
        description="Display quality requirement level"
    )
    portability: RequirementLevel = Field(description="Portability requirement level")
    multitasking: RequirementLevel = Field(
        description="Multitasking capability requirement level"
    )
    processing_speed: RequirementLevel = Field(
        description="Processing speed requirement level"
    )


class Laptop(BaseModel):
    """Model representing a laptop with all its specifications."""

    brand: str = Field(description="Laptop brand")
    model_name: str = Field(description="Laptop model name")
    core: str = Field(description="Processor core type (e.g., i5, i7)")
    cpu_manufacturer: str = Field(description="CPU manufacturer (Intel, AMD)")
    clock_speed: str = Field(description="Processor clock speed")
    ram_size: str = Field(description="RAM size")
    storage_type: str = Field(description="Storage type (SSD, HDD)")
    display_type: str = Field(description="Display technology")
    display_size: str = Field(description="Display size in inches")
    graphics_processor: str = Field(description="Graphics processor")
    screen_resolution: str = Field(description="Screen resolution")
    os: str = Field(description="Operating system")
    laptop_weight: str = Field(description="Laptop weight")
    special_features: str = Field(description="Special features")
    warranty: str = Field(description="Warranty period")
    average_battery_life: str = Field(description="Average battery life")
    price: str = Field(description="Price in INR")
    description: str = Field(description="Detailed product description")
    laptop_feature: str = Field(description="Feature requirements as string")
    score: Optional[int] = Field(default=0, description="Matching score")

    @property
    def price_numeric(self) -> int:
        """Get price as numeric value."""
        return int(self.price.replace(",", ""))

    @property
    def features_dict(self) -> dict:
        """Parse laptop features from string to dictionary."""
        import ast
        import re

        regex_pattern = r"\{[^{}]+\}"
        dictionary_matches = re.findall(regex_pattern, self.laptop_feature)

        if dictionary_matches:
            dictionary_string = dictionary_matches[0].lower()
            return ast.literal_eval(dictionary_string)
        return {}

    def calculate_match_score(
        self, user_requirements: "UserRequirements"
    ) -> int:
        """Calculate how well this laptop matches user requirements."""
        mappings = {"low": 0, "medium": 1, "high": 2}
        laptop_features = self.features_dict
        score = 0

        for feature_name, user_value in user_requirements.dict().items():
            if feature_name == "budget":
                continue

            laptop_value = laptop_features.get(feature_name.replace("_", " "), "low")
            laptop_mapping = mappings.get(laptop_value.lower(), -1)
            user_mapping = mappings.get(user_value.lower(), -1)

            if laptop_mapping >= user_mapping:
                score += 1

        self.score = score
        return score
