# Quick Start: Testing the Filler Filter

## 🚀 Fastest Way to Test (5 minutes)

### 1. Install Dependencies

```bash
cd /Users/mohitmongia/Documents/salescode2.0

# Install the package in development mode
pip install -e livekit-agents

# Install required plugins
pip install "livekit-agents[openai,cartesia,deepgram,silero,turn-detector]>=1.0"
pip install python-dotenv
```

### 2. Set Up Environment

Create `examples/voice_agents/.env`:

```bash
cd examples/voice_agents
cat > .env << EOF
LIVEKIT_URL=wss://your-livekit-server.com
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret
OPENAI_API_KEY=your-openai-key
DEEPGRAM_API_KEY=your-deepgram-key
CARTESIA_API_KEY=your-cartesia-key
IGNORED_WORDS=uh,umm,hmm,haan
EOF
```

### 3. Run the Agent

```bash
python basic_agent.py dev
```

### 4. Connect and Test

1. **Connect** using [Agents Playground](https://agents-playground.livekit.io/) or any LiveKit client
2. **Wait** for agent to start speaking
3. **Say "umm"** while agent is speaking → Should be ignored ✅
4. **Say "stop"** while agent is speaking → Should interrupt ✅

### 5. Check Logs

Look for these in the terminal:
```
[INFO] [IGNORED_FILLER] transcript="umm" confidence=0.85
[INFO] [VALID_INTERRUPT] transcript="stop" confidence=0.92
```

## 🧪 Unit Test (No LiveKit Required)

```bash
# Install first
pip install -e livekit-agents

# Run unit test
python test_filler_filter.py
```

## 📋 Test Checklist

- [ ] Agent runs without errors
- [ ] "umm" ignored when agent speaking
- [ ] "stop" interrupts when agent speaking
- [ ] Logs show `[IGNORED_FILLER]` and `[VALID_INTERRUPT]`
- [ ] Unit tests pass

## 📚 Full Documentation

See `TESTING_GUIDE.md` for comprehensive testing instructions.

