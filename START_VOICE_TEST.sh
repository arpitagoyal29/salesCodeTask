#!/bin/bash
# Quick script to start voice testing

cd "$(dirname "$0")/examples/voice_agents"

echo "🎤 Starting Filler Filter Voice Test"
echo "======================================"
echo ""

# Check if .env has real API keys
if grep -q "your-api-key" .env 2>/dev/null; then
    echo "⚠️  WARNING: You need to set up your API keys in .env file!"
    echo ""
    echo "Required API keys:"
    echo "  - LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET"
    echo "  - OPENAI_API_KEY"
    echo "  - DEEPGRAM_API_KEY"
    echo "  - CARTESIA_API_KEY"
    echo ""
    echo "Edit .env file and add your keys, then run this script again."
    echo ""
    read -p "Press Enter to open .env file in editor, or Ctrl+C to cancel..."
    ${EDITOR:-nano} .env
    echo ""
fi

echo "🚀 Starting agent..."
echo ""
echo "Testing Instructions:"
echo "  1. Wait for agent to start speaking"
echo "  2. Say 'umm' or 'hmm' while agent speaks → Should be IGNORED"
echo "  3. Say 'stop' while agent speaks → Should INTERRUPT"
echo ""
echo "Watch the logs for [IGNORED_FILLER] and [VALID_INTERRUPT] messages"
echo ""
echo "Press Ctrl+C to stop"
echo ""

# Try console mode first (easier, no LiveKit needed)
if [ "$1" == "dev" ]; then
    python test_filler_agent.py dev
else
    echo "Starting in CONSOLE mode (local audio)..."
    echo "Use './START_VOICE_TEST.sh dev' for LiveKit server mode"
    echo ""
    python test_filler_agent.py console
fi

