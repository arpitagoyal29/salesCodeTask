# Voice Testing Guide - Filler Filter

## Quick Start (3 Steps)

### Step 1: Set Up API Keys

Edit `examples/voice_agents/.env` and add your API keys:

```bash
cd examples/voice_agents
nano .env  # or use your preferred editor
```

**Required:**
- `LIVEKIT_URL` - Your LiveKit server URL (e.g., `wss://your-project.livekit.cloud`)
- `LIVEKIT_API_KEY` - Your LiveKit API key
- `LIVEKIT_API_SECRET` - Your LiveKit API secret
- `OPENAI_API_KEY` - Your OpenAI API key
- `DEEPGRAM_API_KEY` - Your Deepgram API key
- `CARTESIA_API_KEY` - Your Cartesia API key

**Optional:**
- `IGNORED_WORDS=uh,umm,hmm,haan` - Custom filler words (default is already set)

### Step 2: Run the Agent

**Option A: Console Mode (Easiest - No LiveKit Server Needed!)**

```bash
cd examples/voice_agents
python test_filler_agent.py console
```

This runs the agent locally with your microphone and speakers. Perfect for quick testing!

**Option B: Dev Mode (With LiveKit Server)**

```bash
cd examples/voice_agents
python test_filler_agent.py dev
```

Then connect using [Agents Playground](https://agents-playground.livekit.io/) or any LiveKit client.

### Step 3: Test the Filler Filter

#### Test 1: Filler Ignored ✅
1. Wait for agent to start speaking
2. **While agent is speaking**, say: **"umm"** or **"hmm"**
3. **Expected:** Agent continues speaking (not interrupted)
4. **Check logs:** Should see `[IGNORED_FILLER]`

#### Test 2: Real Command Interrupts ✅
1. Wait for agent to start speaking
2. **While agent is speaking**, say: **"stop"** or **"wait"**
3. **Expected:** Agent stops immediately
4. **Check logs:** Should see `[VALID_INTERRUPT]`

#### Test 3: Mixed Filler + Command ✅
1. Wait for agent to start speaking
2. **While agent is speaking**, say: **"umm stop"**
3. **Expected:** Agent stops (because "stop" is not a filler)
4. **Check logs:** Should see `[VALID_INTERRUPT]`

## What to Look For in Logs

When testing, you should see logs like:

```
[INFO] 📝 User said: 'umm' (final: False)
[INFO] [IGNORED_FILLER] transcript="umm" confidence=0.85
```

or

```
[INFO] 📝 User said: 'stop' (final: False)
[INFO] [VALID_INTERRUPT] transcript="stop" confidence=0.92
```

## Troubleshooting

### "No module named 'livekit'"
```bash
pip install -e ../../livekit-agents
pip install "livekit-agents[openai,cartesia,deepgram,silero,turn-detector]>=1.0"
```

### "API key not found"
Make sure your `.env` file has all required API keys set.

### "Can't connect to LiveKit"
- Check `LIVEKIT_URL` starts with `wss://`
- Verify API key and secret are correct
- Make sure LiveKit server is running

### Console mode not working
- Make sure you have microphone permissions
- Check your audio devices are working
- Try: `python test_filler_agent.py console --help`

## Tips for Testing

1. **Speak clearly** - Better STT accuracy = better filler detection
2. **Wait for agent to speak** - The filter only works when `agent_state == "speaking"`
3. **Watch the logs** - They show exactly what's happening
4. **Try different fillers** - Test "umm", "hmm", "uh", "haan"
5. **Try mixed phrases** - "umm stop", "hmm wait", etc.

## Expected Behavior

| What You Say | When | Expected Result |
|-------------|------|----------------|
| "umm" | Agent speaking | ✅ Ignored (continues speaking) |
| "hmm" | Agent speaking | ✅ Ignored (continues speaking) |
| "stop" | Agent speaking | ✅ Interrupts (stops speaking) |
| "umm stop" | Agent speaking | ✅ Interrupts (contains "stop") |
| "umm" | Agent silent | ✅ Processed normally |

Happy testing! 🎤

