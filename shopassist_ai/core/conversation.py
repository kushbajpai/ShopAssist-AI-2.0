"""Conversation management for ShopAssist AI."""

import json

from ..services.openai_client import OpenAIClient
from .recommender import RecommendationEngine


class ConversationManager:
    """Manages conversation flow and state."""

    def __init__(
        self, openai_client: OpenAIClient, recommendation_engine: RecommendationEngine
    ) -> None:
        """Initialize conversation manager."""
        self.openai_client = openai_client
        self.recommendation_engine = recommendation_engine
        self.conversation: list[dict] = []

    def initialize_conversation(self) -> str:
        """Initialize conversation with system message."""
        system_message = self.openai_client.create_system_message()
        self.conversation = [{"role": "system", "content": system_message}]

        # Get initial assistant message
        response = self.openai_client.get_chat_completion(self.conversation)
        introduction = response.choices[0].message.content

        if introduction:
            self.conversation.append({"role": "assistant", "content": introduction})

        return (
            introduction or "Hello! How can I help you find the perfect laptop today?"
        )

    def process_user_message(self, user_input: str) -> str:
        """Process user message and return assistant response."""
        # Add user message to conversation
        self.conversation.append({"role": "user", "content": user_input})

        # Get assistant response
        response = self.openai_client.get_chat_completion(self.conversation)
        assistant_message = response.choices[0].message

        # Check if function call is needed
        if (
            hasattr(assistant_message, "function_call")
            and assistant_message.function_call
        ):
            return self._handle_function_call(assistant_message)
        else:
            # Regular conversation
            content = assistant_message.content or ""
            self.conversation.append({"role": "assistant", "content": content})
            return content

    def _handle_function_call(self, assistant_message) -> str:
        """Handle function call for laptop recommendations."""
        try:
            # Extract function arguments
            function_name = assistant_message.function_call.name
            function_args = json.loads(assistant_message.function_call.arguments)

            # Get recommendations
            top_laptops = self.recommendation_engine.compare_laptops_with_user(
                function_args
            )
            validated_recommendations = (
                self.recommendation_engine.validate_recommendations(top_laptops)
            )

            # Check if any valid recommendations found
            if not validated_recommendations or validated_recommendations == "[]":
                return (
                    "Sorry, we do not have laptops that match your requirements. "
                    "Please consider adjusting your budget or requirements."
                )

            # Add function call and response to conversation
            self.conversation.append({
                "role": assistant_message.role if hasattr(assistant_message, "role") else "assistant",
                "content": assistant_message.content if hasattr(assistant_message, "content") else "",
                "function_call": {
                    "name": assistant_message.function_call.name,
                    "arguments": assistant_message.function_call.arguments,
                } if hasattr(assistant_message, "function_call") and assistant_message.function_call else None,
            })
            self.conversation.append(
                {
                    "role": "function",
                    "name": function_name,
                    "content": validated_recommendations,
                }
            )

            # Get final recommendation message
            final_response = self.openai_client.get_chat_completion(self.conversation)
            final_content = final_response.choices[0].message.content or ""

            self.conversation.append({"role": "assistant", "content": final_content})

            return f"Here are my recommendations based on your requirements:\n\n{final_content}"

        except Exception as e:
            return f"I encountered an error processing your request: {str(e)}"

    def get_conversation_history(self) -> list[dict]:
        """Get conversation history."""
        return self.conversation.copy()

    def reset_conversation(self) -> None:
        """Reset conversation to initial state."""
        self.conversation = []
