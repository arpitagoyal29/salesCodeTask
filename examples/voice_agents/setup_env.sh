#!/bin/bash
# Quick setup script for testing filler filter

echo "🔧 Setting up environment for filler filter testing..."
echo ""

# Check if .env exists
if [ -f .env ]; then
    echo "✅ .env file already exists"
    echo ""
    echo "Current IGNORED_WORDS setting:"
    grep IGNORED_WORDS .env || echo "  (not set, will use default: uh,umm,hmm,haan)"
else
    echo "📝 Creating .env file template..."
    cat > .env << 'ENVEOF'
# LiveKit Configuration (REQUIRED)
LIVEKIT_URL=wss://your-livekit-server.com
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret

# Groq (for LLM) - FREE TIER! Get key from https://console.groq.com/
GROQ_API_KEY=your-groq-api-key

# Alternative: Google Gemini (also free tier)
# GOOGLE_API_KEY=your-google-api-key

# Deepgram (for STT) - REQUIRED (free tier available)
DEEPGRAM_API_KEY=your-deepgram-api-key

# Cartesia (for TTS) - REQUIRED (free tier available)
CARTESIA_API_KEY=your-cartesia-api-key

# Filler Filter Configuration (OPTIONAL)
# Default: uh,umm,hmm,haan
IGNORED_WORDS=uh,umm,hmm,haan
ENVEOF
    echo "✅ Created .env file template"
    echo ""
    echo "⚠️  Please edit .env and add your API keys!"
fi

echo ""
echo "📋 Required API Keys:"
echo "  1. LiveKit (URL, API Key, API Secret)"
echo "  2. Groq (for LLM) - FREE! https://console.groq.com/"
echo "  3. Deepgram (for STT) - Free tier: https://console.deepgram.com/"
echo "  4. Cartesia (for TTS) - Free tier: https://cartesia.ai/"
echo ""
echo "💡 Free Alternatives:"
echo "  - Groq: https://console.groq.com/ (FREE, very fast!)"
echo "  - Google Gemini: https://aistudio.google.com/app/apikey (FREE)"
echo ""
