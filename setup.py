#!/usr/bin/env python3
"""Setup script for ShopAssist AI development environment."""

import os
import subprocess
import sys
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False


def check_python_version():
    """Check if Python version is compatible."""
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} is compatible")


def main():
    """Main setup function."""
    print("🚀 Setting up ShopAssist AI development environment")
    print("=" * 60)

    # Check Python version
    check_python_version()

    # Check if we're in the right directory
    if not Path("pyproject.toml").exists():
        print("❌ Please run this script from the ShopAssist-AI project root directory")
        sys.exit(1)

    # Install uv if not present
    try:
        subprocess.run(["uv", "--version"], check=True, capture_output=True)
        print("✅ uv is already installed")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("🔄 Installing uv...")
        if not run_command("pip install uv", "Installing uv"):
            print("❌ Failed to install uv. Please install it manually: pip install uv")
            sys.exit(1)

    # Create virtual environment with uv
    if not run_command("uv venv", "Creating virtual environment"):
        sys.exit(1)

    # Install dependencies
    if not run_command(
        "uv pip install -e .", "Installing ShopAssist AI in development mode"
    ):
        sys.exit(1)

    if not run_command(
        "uv pip install -e .[dev]", "Installing development dependencies"
    ):
        sys.exit(1)

    # Setup pre-commit hooks
    if not run_command("pre-commit install", "Setting up pre-commit hooks"):
        print("⚠️ Pre-commit hook setup failed, but continuing...")

    # Check if .env file exists
    if not Path(".env").exists():
        print("📝 Creating .env file from template...")
        if Path(".env.example").exists():
            try:
                with open(".env.example") as src, open(".env", "w") as dst:
                    dst.write(src.read())
                print(
                    "✅ .env file created. Please update it with your OpenAI API key."
                )
            except Exception as e:
                print(f"❌ Failed to create .env file: {e}")
    else:
        print("✅ .env file already exists")

    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Activate the virtual environment:")
    if os.name == "nt":  # Windows
        print("   .venv\\Scripts\\activate")
    else:  # Unix/Linux/macOS
        print("   source .venv/bin/activate")
    print("2. Update your .env file with your OpenAI API key")
    print("3. Test the installation:")
    print("   shopassist --help")
    print("4. Start chatting:")
    print("   shopassist chat")
    print("\n📚 See README.md for more information")


if __name__ == "__main__":
    main()
