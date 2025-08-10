"""Tests for core chatbot functionality."""

from unittest.mock import Mock, patch

from shopassist_ai.core.chatbot import ShopAssistAI


class TestShopAssistAI:
    """Test cases for ShopAssistAI class."""

    @patch("shopassist_ai.core.chatbot.LaptopDataLoader")
    @patch("shopassist_ai.core.chatbot.OpenAIClient")
    def test_initialization(self, mock_openai_client, mock_data_loader):
        """Test chatbot initialization."""
        chatbot = ShopAssistAI()
        assert chatbot is not None
        assert chatbot.data_loader is not None
        assert chatbot.openai_client is not None
        assert chatbot.recommendation_engine is not None
        assert chatbot.conversation_manager is not None

    @patch("shopassist_ai.core.chatbot.LaptopDataLoader")
    @patch("shopassist_ai.core.chatbot.OpenAIClient")
    def test_start_conversation(self, mock_openai_client, mock_data_loader):
        """Test conversation initialization."""
        mock_conversation_manager = Mock()
        mock_conversation_manager.initialize_conversation.return_value = "Hello!"

        chatbot = ShopAssistAI()
        chatbot.conversation_manager = mock_conversation_manager

        result = chatbot.start_conversation()
        assert result == "Hello!"
        mock_conversation_manager.initialize_conversation.assert_called_once()

    @patch("shopassist_ai.core.chatbot.LaptopDataLoader")
    @patch("shopassist_ai.core.chatbot.OpenAIClient")
    def test_send_message(self, mock_openai_client, mock_data_loader):
        """Test sending a message."""
        mock_conversation_manager = Mock()
        mock_conversation_manager.process_user_message.return_value = "Response"

        chatbot = ShopAssistAI()
        chatbot.conversation_manager = mock_conversation_manager

        result = chatbot.send_message("Hello")
        assert result == "Response"
        mock_conversation_manager.process_user_message.assert_called_once_with("Hello")
