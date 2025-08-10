"""Laptop recommendation engine."""

import json

from ..models.laptop import Laptop
from ..models.user import UserRequirements
from ..utils.data_loader import LaptopDataLoader


class RecommendationEngine:
    """Engine for finding and ranking laptop recommendations."""

    def __init__(self, data_loader: LaptopDataLoader) -> None:
        """Initialize with data loader."""
        self.data_loader = data_loader

    def compare_laptops_with_user(self, user_requirements: dict) -> str:
        """Compare laptops with user requirements and return top 3 matches."""
        budget = user_requirements.get("budget", 0)
        laptops = self.data_loader.laptops

        # Filter by budget
        filtered_laptops = [
            laptop for laptop in laptops if laptop.price_numeric <= budget
        ]

        # Calculate match scores
        for laptop in filtered_laptops:
            # Convert user requirements to UserRequirements model for validation
            user_req = UserRequirements(
                gpu_intensity=user_requirements["gpu intensity"],
                display_quality=user_requirements["display quality"],
                portability=user_requirements["portability"],
                multitasking=user_requirements["multitasking"],
                processing_speed=user_requirements["processing speed"],
                budget=budget,
            )
            laptop.calculate_match_score(user_req)

        # Sort by score and get top 3
        top_laptops = sorted(filtered_laptops, key=lambda x: x.score, reverse=True)[:3]

        # Convert to JSON format
        return json.dumps([laptop.dict() for laptop in top_laptops])

    def validate_recommendations(self, laptop_recommendation: str) -> str:
        """Validate and filter recommendations based on minimum score."""
        data = json.loads(laptop_recommendation)
        filtered_data = [laptop for laptop in data if laptop["score"] > 2]
        return json.dumps(filtered_data)

    def get_recommendations(
        self, user_requirements: dict, min_score: int = 2
    ) -> list[Laptop]:
        """Get validated laptop recommendations."""
        recommendation_json = self.compare_laptops_with_user(user_requirements)
        validated_json = self.validate_recommendations(recommendation_json)

        data = json.loads(validated_json)
        return [Laptop(**laptop_data) for laptop_data in data]
