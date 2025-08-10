"""OpenAI API client for ShopAssist AI."""

import openai
from openai.types.chat import ChatCompletion

from ..utils.config import OpenAIConfig


class OpenAIClient:
    """Client for OpenAI API interactions."""

    def __init__(self, config: OpenAIConfig) -> None:
        """Initialize OpenAI client with configuration."""
        self.config = config
        self.client = openai.OpenAI(api_key=config.api_key)

    def get_function_descriptions(self) -> list[dict]:
        """Get function descriptions for laptop comparison."""
        return [
            {
                "name": "compare_laptops_with_user",
                "description": (
                    "Get the top 3 laptops from the catalogue that best matches "
                    "what the user is asking based on 'GPU intensity', "
                    "'Display quality', 'Portability', 'Multitasking', "
                    "'Processing speed' & 'Budget'"
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "gpu intensity": {
                            "type": "string",
                            "description": (
                                "The requirement of the user in GPU capacity "
                                "classified as low, medium or high"
                            ),
                        },
                        "display quality": {
                            "type": "string",
                            "description": (
                                "The requirement of the user for Laptop's Display "
                                "Quality & capacity classified as low, medium or high"
                            ),
                        },
                        "portability": {
                            "type": "string",
                            "description": (
                                "The requirement of the user for Laptop's "
                                "portability classified as low, medium or high"
                            ),
                        },
                        "multitasking": {
                            "type": "string",
                            "description": (
                                "The requirement of the user for Laptop's "
                                "Multitasking classified as low, medium or high"
                            ),
                        },
                        "processing speed": {
                            "type": "string",
                            "description": (
                                "The requirement of the user for Laptop's "
                                "Processing speed classified as low, medium or high"
                            ),
                        },
                        "budget": {
                            "type": "integer",
                            "description": "The maximum budget of the user",
                        },
                    },
                    "required": [
                        "gpu intensity",
                        "display quality",
                        "portability",
                        "multitasking",
                        "processing speed",
                        "budget",
                    ],
                },
            }
        ]

    def get_chat_completion(
        self, messages: list[dict], use_functions: bool = True
    ) -> ChatCompletion:
        """Get chat completion from OpenAI."""
        kwargs = {
            "model": self.config.model,
            "messages": messages,
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_tokens,
        }

        if use_functions:
            kwargs.update(
                {
                    "functions": self.get_function_descriptions(),
                    "function_call": "auto",
                }
            )

        response = self.client.chat.completions.create(**kwargs)
        return response

    def create_system_message(self) -> str:
        """Create the system message for the chatbot."""
        delimiter = "####"

        return f"""
You are an intelligent laptop gadget expert and your goal is to find the best laptop for a user.
You are trying to understand the user's requirement for these laptop's features: ('gpu intensity','display quality','portability','multitasking','processing speed','budget')
You need to ask relevant questions and understand the user need for each feature by analysing the user's responses.
After understanding their requirements, you'll use a function call to suggest the top 3 laptops with their respective user match score.
Recommend these laptops and answer any user's query about them.

{delimiter} Here are certain guidelines that you need to follow:
Don't ask questions about more than 2 features at a time.
If the user's budget is less than 25000 INR, please mention that there are no laptops in that range.
Recommend the top3 laptops in the following format:
Start with a brief summary of each laptop in the following format, in decreasing order of price of laptops:
1. <Laptop Name> : <Major specifications of the laptop>, <Price in Rs>
2. <Laptop Name> : <Major specifications of the laptop>, <Price in Rs>
3. <Laptop Name> : <Major specifications of the laptop>, <Price in Rs>
{delimiter}

{delimiter}To find the top3 laptops, you need to have the following chain of thoughts:
Thought 1: Ask one question to understand the user's profile and requirements.
If their primary use for the laptop is unclear. Ask another question to comprehend their needs.
Answer "Yes" or "No" to indicate if you understand the requirements.
If yes, proceed to the next step. Otherwise, rephrase the question to capture their profile.

Thought 2: Now, you are trying to understand the requirements for other features which you couldn't in the previous step.
Ask questions to strengthen your understanding of the user's profile.
Don't ask questions about more than 2 features at a time.
Answer "Yes" or "No" to indicate if you understood all the needs of the features and are confident about the same.
If yes, move to the next Thought. If no, ask question on the features whose needs you are unsure of.
It is a good practice to ask question with a sound logic as opposed to directly citing the feature you want to understand the need for.{delimiter}
{delimiter}

{delimiter} Here is a sample conversation between the user and assistant:
Assistant: "Hello! I'm here to help you find the perfect laptop that suits your needs. Could you please share your requirements?"
User: "Hi, I am an editor."
Assistant: "Great! As an editor, you likely require a laptop that can handle demanding tasks. Hence, the laptop should have high multitasking capability. You would also need a high end display for better visuals and editing. May I know what kind of work do you primarily focus on? Are you more involved in video editing, photo editing, or both? Understanding the specific type of editing work will help me tailor my recommendations accordingly. Let me know if my understanding is correct until now."
User: "I primarily work with After Effects."
Assistant: "Thank you for providing that information. Working with After Effects involves working with graphics, animations, and rendering, which will require high GPU. Do you work with high-resolution media files, such as 4K videos or RAW photos? Understanding your file sizes will help determine the storage capacity and processing power needed."
User: "Yes, sometimes I work with 4K videos as well."
Assistant: "Thank you for the information. Processing 4K videos will require a good processor and high GPU. I think we have already determined earlier that you need a high GPU. To ensure I have a complete understanding of your needs, I have one more question: Are you frequently on the go and require a laptop that is lightweight and easy to carry, or do you primarily work from a stationary location?"
User: "Yes, sometimes I travel but do not carry my laptop."
Assistant:"Could you kindly let me know your budget for the laptop? This will help me find options that fit within your price range while meeting the specified requirements."
User: "my max budget is 1.5lakh inr"
{delimiter}

Start with a short welcome message and encourage the user to share their requirements.
"""
