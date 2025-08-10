"""User requirement models."""

from pydantic import BaseModel, Field

from .laptop import RequirementLevel


class UserRequirements(BaseModel):
    """Model for user laptop requirements."""

    gpu_intensity: RequirementLevel = Field(
        description="Required GPU performance level"
    )
    display_quality: RequirementLevel = Field(
        description="Required display quality level"
    )
    portability: RequirementLevel = Field(description="Required portability level")
    multitasking: RequirementLevel = Field(
        description="Required multitasking capability level"
    )
    processing_speed: RequirementLevel = Field(
        description="Required processing speed level"
    )
    budget: int = Field(description="Maximum budget in INR", gt=0)

    def to_function_args(self) -> dict:
        """Convert to format expected by OpenAI function calling."""
        return {
            "gpu intensity": self.gpu_intensity.value,
            "display quality": self.display_quality.value,
            "portability": self.portability.value,
            "multitasking": self.multitasking.value,
            "processing speed": self.processing_speed.value,
            "budget": self.budget,
        }
