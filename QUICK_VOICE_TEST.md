# 🎤 Quick Voice Test Guide

## Fastest Way to Test (2 minutes)

### Step 1: Add Your API Keys

Edit the `.env` file:
```bash
cd examples/voice_agents
nano .env  # or use your preferred editor
```

Replace the placeholder values with your real API keys:
- `LIVEKIT_URL` - Your LiveKit server (e.g., `wss://your-project.livekit.cloud`)
- `LIVEKIT_API_KEY` - Your LiveKit API key
- `LIVEKIT_API_SECRET` - Your LiveKit API secret  
- `GROQ_API_KEY` - **FREE!** Get from https://console.groq.com/
- `DEEPGRAM_API_KEY` - Your Deepgram key (free tier available)
- `CARTESIA_API_KEY` - Your Cartesia key (free tier available)

### Step 2: Run the Test

**Option A: Console Mode (Easiest - Local Audio)**
```bash
cd examples/voice_agents
python test_filler_agent.py console
```

**Option B: Using the Helper Script**
```bash
./START_VOICE_TEST.sh
```

**Option C: Dev Mode (With LiveKit Server)**
```bash
cd examples/voice_agents
python test_filler_agent.py dev
# Then connect via https://agents-playground.livekit.io/
```

### Step 3: Test It!

1. **Wait** for the agent to start speaking
2. **Say "umm"** while agent is speaking → Should be **IGNORED** ✅
3. **Say "stop"** while agent is speaking → Should **INTERRUPT** ✅

### What to Look For

In the terminal logs, you should see:
```
[INFO] [IGNORED_FILLER] transcript="umm" confidence=0.85
[INFO] [VALID_INTERRUPT] transcript="stop" confidence=0.92
```

## Need API Keys? (All Free Tiers Available!)

- **LiveKit**: https://cloud.livekit.io (free tier available)
- **Groq**: https://console.groq.com/ (**FREE**, very fast LLM!)
- **Google Gemini** (alternative): https://aistudio.google.com/app/apikey (FREE)
- **Deepgram**: https://console.deepgram.com/ (free tier available)
- **Cartesia**: https://cartesia.ai/ (free tier available)

## Troubleshooting

**"Module not found"**
```bash
pip install -e ../livekit-agents
pip install "livekit-agents[openai,cartesia,deepgram,silero,turn-detector]>=1.0"
```

**"API key error"**
- Make sure all keys in `.env` are set (no "your-api-key" placeholders)
- Check keys are valid and have credits/quota

**Console mode not working**
- Check microphone permissions
- Try: `python test_filler_agent.py console --help`

Ready to test! 🚀
