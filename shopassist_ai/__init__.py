"""ShopAssist AI - An intelligent laptop recommendation chatbot."""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"


# Import only when needed to avoid circular imports
def get_shopassist_ai():
    """Get ShopAssistAI class (lazy import)."""
    from .core.chatbot import ShopAssistAI

    return ShopAssistAI


# Make ShopAssistAI available for direct import
try:
    from .core.chatbot import ShopAssistAI
except ImportError:
    # Handle missing dependencies gracefully
    ShopAssistAI = None

__all__ = ["ShopAssistAI", "get_shopassist_ai"]
