# Testing Guide: Filler Filter Interrupt Handler

This guide will walk you through setting up, running, and testing the filler filter implementation.

## Prerequisites

1. **Python 3.9+** installed
2. **LiveKit Server** (cloud or self-hosted)
3. **API Keys** for:
   - OpenAI (for LLM)
   - Deepgram (for STT)
   - Cartesia (for TTS)
   - LiveKit (URL, API Key, API Secret)

## Step 1: Install Dependencies

### Option A: Using pip

```bash
cd /Users/mohitmongia/Documents/salescode2.0

# Install the core package in development mode
pip install -e livekit-agents

# Install required plugins
pip install "livekit-agents[openai,cartesia,deepgram,silero,turn-detector]>=1.0"

# Install additional dependencies
pip install python-dotenv
```

### Option B: Using uv (recommended for this project)

```bash
cd /Users/mohitmongia/Documents/salescode2.0

# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv pip install -e livekit-agents
uv pip install "livekit-agents[openai,cartesia,deepgram,silero,turn-detector]>=1.0"
uv pip install python-dotenv
```

## Step 2: Set Up Environment Variables

Create a `.env` file in the `examples/voice_agents/` directory:

```bash
cd examples/voice_agents
nano .env  # or use your preferred editor
```

Add the following environment variables:

```bash
# LiveKit Configuration
LIVEKIT_URL=wss://your-livekit-server.com
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret

# OpenAI (for LLM)
OPENAI_API_KEY=your-openai-api-key

# Deepgram (for STT)
DEEPGRAM_API_KEY=your-deepgram-api-key

# Cartesia (for TTS) - Optional, can use other TTS providers
CARTESIA_API_KEY=your-cartesia-api-key

# Filler Filter Configuration (OPTIONAL - defaults to "uh,umm,hmm,haan")
IGNORED_WORDS=uh,umm,hmm,haan,arey
```

**Note**: The `IGNORED_WORDS` variable is optional. If not set, it defaults to `"uh,umm,hmm,haan"`.

## Step 3: Run the Agent

### Option A: Development Mode (with hot reload)

```bash
cd examples/voice_agents
python basic_agent.py dev
```

This will:
- Start the agent server
- Enable hot reloading when files change
- Connect to your LiveKit server

### Option B: Console Mode (for local testing)

```bash
cd examples/voice_agents
python basic_agent.py console
```

This runs the agent in terminal mode with local audio input/output (useful for quick testing without a LiveKit server).

### Option C: Production Mode

```bash
cd examples/voice_agents
python basic_agent.py start
```

## Step 4: Connect to the Agent

### Using LiveKit Playground (Easiest)

1. Go to [Agents Playground](https://agents-playground.livekit.io/)
2. Enter your LiveKit credentials
3. Connect to your agent

### Using a LiveKit Client

You can use any LiveKit client SDK. For example, with the JavaScript SDK:

```javascript
import { Room, RoomEvent } from 'livekit-client';

const room = new Room();
await room.connect('wss://your-livekit-server.com', 'your-token');
```

### Using Telephony (Phone Call)

If you have LiveKit SIP configured, you can call the agent via phone.

## Step 5: Test the Filler Filter

### Test 1: Filler Ignored While Agent Speaks ✅

**Steps:**
1. Start a conversation with the agent
2. Wait for the agent to start speaking (you'll hear the TTS output)
3. **While the agent is speaking**, say one of these fillers:
   - "umm"
   - "hmm"
   - "uh"
   - "haan"

**Expected Result:**
- ✅ Agent continues speaking (not interrupted)
- ✅ Log shows: `[IGNORED_FILLER] transcript="umm" confidence=0.8`
- ✅ No interruption occurs

**Check Logs:**
```bash
# In the terminal where you ran the agent, you should see:
[INFO] [IGNORED_FILLER] transcript="umm" confidence=0.85
```

### Test 2: Real Command Interrupts Agent ✅

**Steps:**
1. Start a conversation with the agent
2. Wait for the agent to start speaking
3. **While the agent is speaking**, say:
   - "stop"
   - "wait"
   - "hold on"
   - "pause"

**Expected Result:**
- ✅ Agent stops speaking immediately
- ✅ Log shows: `[VALID_INTERRUPT] transcript="stop" confidence=0.9`
- ✅ Agent transitions to listening state

**Check Logs:**
```bash
[INFO] [VALID_INTERRUPT] transcript="stop" confidence=0.92
```

### Test 3: Mixed Filler + Command ✅

**Steps:**
1. Start a conversation with the agent
2. Wait for the agent to start speaking
3. **While the agent is speaking**, say:
   - "umm stop"
   - "hmm wait"
   - "uh hold on"

**Expected Result:**
- ✅ Agent stops speaking (because "stop"/"wait"/"hold on" are not fillers)
- ✅ Log shows: `[VALID_INTERRUPT] transcript="umm stop" confidence=0.88`
- ✅ Interruption occurs because transcript contains non-filler words

### Test 4: Filler When Agent Silent ✅

**Steps:**
1. Start a conversation with the agent
2. Wait for the agent to finish speaking
3. Say "umm" or "hmm" (when agent is NOT speaking)

**Expected Result:**
- ✅ Filler is processed as normal speech
- ✅ Agent responds to the filler word
- ✅ No `[IGNORED_FILLER]` log (filter only applies when agent is speaking)

### Test 5: Low Confidence Murmur ✅

**Steps:**
1. Start a conversation with the agent
2. Wait for the agent to start speaking
3. Make unclear sounds or murmurs (low confidence < 0.5)

**Expected Result:**
- ✅ If confidence < 0.5, treated as filler and ignored
- ✅ Agent continues speaking
- ✅ Log shows: `[IGNORED_FILLER] transcript="..." confidence=0.3`

## Step 6: Monitor Logs

### Real-time Log Monitoring

Watch the logs in real-time to see filler filter activity:

```bash
# If running in dev mode, logs appear in the terminal
# Look for these patterns:

[INFO] [IGNORED_FILLER] transcript="umm" confidence=0.85
[INFO] [VALID_INTERRUPT] transcript="stop" confidence=0.92
```

### Log Format

The logs include:
- **`[IGNORED_FILLER]`**: When a filler-only transcript is ignored
- **`[VALID_INTERRUPT]`**: When a valid interruption is detected
- **`transcript`**: The transcript text
- **`confidence`**: The confidence score (if available)

## Step 7: Test Runtime Configuration

### Update Ignored Words at Runtime

You can test updating the filler list programmatically:

```python
# In a Python shell or add to your agent code
from livekit.agents.voice.filler_filter import update_ignored_words, get_ignored_words

# Check current ignored words
print(get_ignored_words())  # ['uh', 'umm', 'hmm', 'haan']

# Update the list
update_ignored_words(["uh", "umm", "hmm", "haan", "arey", "accha"])

# Verify update
print(get_ignored_words())  # ['uh', 'umm', 'hmm', 'haan', 'arey', 'accha']
```

## Step 8: Verify Integration Points

### Check Code Integration

Verify that the filler filter is properly integrated:

1. **Check imports:**
   ```bash
   grep -n "filler_filter" livekit-agents/livekit/agents/voice/agent_activity.py
   # Should show: from .filler_filter import is_filler_only
   ```

2. **Check function calls:**
   ```bash
   grep -n "is_filler_only" livekit-agents/livekit/agents/voice/agent_activity.py
   # Should show the filter being called in _interrupt_by_audio_activity()
   ```

3. **Check logging:**
   ```bash
   grep -n "IGNORED_FILLER\|VALID_INTERRUPT" livekit-agents/livekit/agents/voice/agent_activity.py
   # Should show the log statements
   ```

## Troubleshooting

### Issue: Filler filter not working

**Check:**
1. Is the agent actually speaking? (Check `agent_state == "speaking"`)
2. Are logs appearing? (Check log level is INFO or lower)
3. Is `IGNORED_WORDS` set correctly? (Check environment variable)

**Debug:**
```python
# Add debug logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Issue: All interruptions are ignored

**Possible causes:**
1. All your test words are in the ignored list
2. Confidence scores are all < 0.5
3. Agent state is not "speaking"

**Solution:**
- Test with words NOT in the ignored list (e.g., "stop", "wait")
- Check agent state: `session.agent_state`

### Issue: No confidence scores

**Note:** Some STT providers may not provide confidence scores. The filter gracefully handles this by:
- Using confidence when available
- Falling back to word-based filtering when confidence is None

### Issue: Can't connect to LiveKit

**Check:**
1. `LIVEKIT_URL` is correct (should start with `wss://`)
2. `LIVEKIT_API_KEY` and `LIVEKIT_API_SECRET` are valid
3. LiveKit server is running and accessible

## Quick Test Script

A test script is already created at `test_filler_filter.py` in the root directory.

**Important:** You must install the package first before running the test:

```bash
# Install in development mode
cd /Users/mohitmongia/Documents/salescode2.0
pip install -e livekit-agents

# Then run the test
python test_filler_filter.py
```

The test script verifies:
- ✅ Pure fillers are detected
- ✅ Non-fillers are not treated as fillers
- ✅ Mixed filler + command is not treated as filler
- ✅ Low confidence handling works
- ✅ Empty/whitespace handling works
- ✅ Runtime word updates work

## Expected Test Results Summary

| Test Case | Input (while agent speaking) | Expected Behavior | Log Output |
|-----------|------------------------------|-------------------|------------|
| Pure filler | "umm" | Ignored | `[IGNORED_FILLER]` |
| Pure filler | "hmm" | Ignored | `[IGNORED_FILLER]` |
| Real command | "stop" | Interrupts | `[VALID_INTERRUPT]` |
| Real command | "wait" | Interrupts | `[VALID_INTERRUPT]` |
| Mixed | "umm stop" | Interrupts | `[VALID_INTERRUPT]` |
| Low confidence | Murmur (<0.5) | Ignored | `[IGNORED_FILLER]` |
| Filler (agent silent) | "umm" | Processed normally | No special log |

## Next Steps

After testing:
1. ✅ Verify all test cases pass
2. ✅ Check logs for proper `[IGNORED_FILLER]` and `[VALID_INTERRUPT]` entries
3. ✅ Test with different STT providers
4. ✅ Test with different languages (if applicable)
5. ✅ Monitor performance (should be low latency)

## Additional Resources

- [LiveKit Agents Documentation](https://docs.livekit.io/agents/)
- [Agents Playground](https://agents-playground.livekit.io/)
- [LiveKit Discord Community](https://livekit.io/join-slack)

