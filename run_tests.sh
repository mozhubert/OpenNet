#!/bin/bash
# Simple script to run the Twitch test automation

echo "🚀 Starting Twitch Test Automation..."
echo ""

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "📦 Activating virtual environment..."
    source venv/bin/activate
fi

# Install/upgrade dependencies
echo "📥 Installing dependencies..."
python3 -m pip install -q -r requirements.txt

# Run tests
echo ""
echo "🧪 Running tests..."
echo ""
python3 -m pytest -v tests/test_twitch_streamer.py
# python3 -m pytest -v tests/test_twitch_trial.py

echo ""
echo "✅ Test execution completed!"
echo "📸 Check the screenshots/ directory for captured screenshots"

