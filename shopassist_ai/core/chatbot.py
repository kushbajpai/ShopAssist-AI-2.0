"""Main ShopAssist AI chatbot implementation."""

from pathlib import Path
from typing import Optional

from ..services.openai_client import OpenAIClient
from ..utils.config import get_config
from ..utils.data_loader import LaptopDataLoader
from .conversation import ConversationManager
from .recommender import RecommendationEngine


class ShopAssistAI:
    """Main ShopAssist AI chatbot class."""

    def __init__(
        self,
        data_file_path: Optional[Path] = None,
        config_override: Optional[dict] = None,
    ) -> None:
        """Initialize ShopAssist AI chatbot."""
        # Get configuration
        self.config = get_config()
        if config_override:
            for key, value in config_override.items():
                setattr(self.config, key, value)

        # Set up data file path
        if data_file_path is None:
            data_file_path = self.config.laptop_data_path

        # Initialize components
        self.data_loader = LaptopDataLoader(data_file_path)
        self.openai_client = OpenAIClient(self.config.openai_config)
        self.recommendation_engine = RecommendationEngine(self.data_loader)
        self.conversation_manager = ConversationManager(
            self.openai_client, self.recommendation_engine
        )

    def start_conversation(self) -> str:
        """Start a new conversation."""
        return self.conversation_manager.initialize_conversation()

    def send_message(self, message: str) -> str:
        """Send a message and get response."""
        return self.conversation_manager.process_user_message(message)

    def reset(self) -> None:
        """Reset the conversation."""
        self.conversation_manager.reset_conversation()

    def get_conversation_history(self) -> list:
        """Get the conversation history."""
        return self.conversation_manager.get_conversation_history()

    def interactive_chat(self) -> None:
        """Run an interactive chat session."""
        print("ShopAssist AI 2.0 - Your Intelligent Laptop Recommendation Assistant")
        print("=" * 70)

        # Initialize conversation
        introduction = self.start_conversation()
        print(f"\nAssistant: {introduction}")

        # Main chat loop
        while True:
            try:
                user_input = input("\nYou: ").strip()

                if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
                    print("\nAssistant: Thank you for using ShopAssist AI! Goodbye!")
                    break

                if not user_input:
                    continue

                response = self.send_message(user_input)
                print(f"\nAssistant: {response}")

            except KeyboardInterrupt:
                print("\n\nAssistant: Thank you for using ShopAssist AI! Goodbye!")
                break
            except Exception as e:
                print(f"\nError: {e}")
                print("Please try again or type 'exit' to quit.")
