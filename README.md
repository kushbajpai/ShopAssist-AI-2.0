# ShopAssist AI 2.0

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![OpenAI](https://img.shields.io/badge/OpenAI-Function%20Calling-412991) ![Tests](https://img.shields.io/badge/tests-pytest-green) ![License: MIT](https://img.shields.io/badge/License-MIT-blue)

An intelligent laptop recommendation chatbot leveraging OpenAI's Function Calling API for streamlined and efficient product recommendations.

## Features

- 🤖 **AI-Powered Conversations**: Natural language understanding using GPT-4
- 🔧 **Function Calling Integration**: Leverages OpenAI's Function Calling API for improved performance
- 📊 **Smart Recommendations**: Analyzes user requirements across multiple dimensions:
  - GPU Intensity
  - Display Quality
  - Portability
  - Multitasking Capability
  - Processing Speed
  - Budget Constraints
- 🏗️ **Modular Architecture**: Clean, maintainable code following Python best practices
- 🛡️ **Input Validation**: Pydantic models for type safety and data validation
- 🎨 **Rich CLI Interface**: Beautiful command-line interface with colored output

## Architecture

The application follows a clean, modular architecture:

```
shopassist_ai/
├── core/           # Core business logic
├── models/         # Data models and schemas
├── services/       # External service integrations
├── utils/          # Utility functions
└── cli.py          # Command-line interface
```

### Key Components

1. **Function Calling Layer**: Direct integration with OpenAI's Function Calling API
2. **Recommendation Engine**: Smart laptop matching based on user requirements
3. **Conversation Manager**: Natural dialogue flow management
4. **Data Processor**: Laptop catalog processing and filtering

## Installation

### Prerequisites

- Python 3.9+
- OpenAI API Key

### Using uv (Recommended)

```bash
# Install uv if you haven't already
pip install uv

# Clone the repository
git clone https://github.com/kushbajpai/ShopAssist-AI-2.0.git
cd ShopAssist-AI-2.0

# Create virtual environment and install dependencies
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e ".[dev]"
```

### Using pip

```bash
# Clone the repository
git clone https://github.com/kushbajpai/ShopAssist-AI-2.0.git
cd ShopAssist-AI-2.0

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"
```

## Configuration

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Add your OpenAI API key to `.env` (it is git-ignored, so the key stays local):
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## Usage

### Command Line Interface

Start the chatbot:
```bash
shopassist chat
shopassist version
shopassist --help
shopassist --api-key <your api key(OpenAI API key (overrides .env file)>
shopassist --data-file <your laptop data file (Path to laptop data CSV file)>
```

### Python API

```python
from shopassist_ai import ShopAssistAI

# Initialize the chatbot
chatbot = ShopAssistAI()

# Start conversation
chatbot.start_conversation()
```

### Jupyter Notebook

See `notebooks\shopassist_ai-demo.ipynb` for an interactive example.

## Development

### Setup Development Environment

```bash
# Run tests
pytest tests

# Run linting
ruff check .

# Format code
black .

# Type checking
mypy .
```

### Testing

```bash
# Run all tests
pytest tests

# Run with coverage
pytest --cov=shopassist_ai

# Run specific test file
pytest tests/test_core.py
```

### Code Quality

This project uses several tools to maintain code quality:

- **Black**: Code formatting
- **Ruff**: Fast Python linter
- **MyPy**: Static type checking
- **Pytest**: Testing framework

### Using Tox

Run tests across multiple Python versions:

```bash
tox
```

## Project Structure

```
ShopAssist-AI/
├── shopassist_ai/           # Main package
│   ├── __init__.py
│   ├── cli.py              # Command-line interface
│   ├── core/               # Core business logic
│   │   ├── __init__.py
│   │   ├── chatbot.py      # Main chatbot class
│   │   ├── conversation.py # Conversation management
│   │   └── recommender.py  # Recommendation engine
│   ├── models/             # Data models
│   │   ├── __init__.py
│   │   ├── laptop.py       # Laptop data models
│   │   └── user.py         # User requirement models
│   ├── services/           # External services
│   │   ├── __init__.py
│   │   └── openai_client.py # OpenAI API client
│   └── utils/              # Utilities
│       ├── __init__.py
│       ├── config.py       # Configuration management
│       └── data_loader.py  # Data loading utilities
├── data/                   # Data files
│   └── updated_laptop.csv
├── notebooks/              # Jupyter notebooks
│   └── shopassist_ai-demo.ipynb
├── tests/                  # Test files
├── .gitignore
├── README.md
├── pyproject.toml         # Project configuration
└── tox.ini               # Tox configuration
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Changelog

### Version 1.0.0
- Initial release with Function Calling API integration
- Modular architecture implementation
- CLI interface
- Comprehensive testing suite
- Development tooling setup

## Support

For questions or issues, please open an issue on GitHub.

---

Built by [Kushagra Bajpai](https://kushagrabajpai.lovable.app/) · [GitHub](https://github.com/kushbajpai) · [LinkedIn](https://www.linkedin.com/in/kushbajpai/)
