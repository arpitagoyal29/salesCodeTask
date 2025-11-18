# Free Alternatives for Testing Filler Filter

## ✅ Updated: Now Using Free LLM!

The test agent has been updated to use **Groq** instead of OpenAI - it's **completely FREE** and very fast!

## Free API Keys You Need

### 1. Groq (LLM) - **FREE & FAST!** ⚡
- **Get it**: https://console.groq.com/
- **Why**: Completely free, very fast responses
- **Model**: Uses Llama 3.3 70B (excellent quality)
- **Setup**: Just sign up and get your API key (no credit card needed!)

### 2. Google Gemini (Alternative LLM) - **FREE**
- **Get it**: https://aistudio.google.com/app/apikey
- **Why**: Also free, good quality
- **To use**: Uncomment the Google option in `test_filler_agent.py`

### 3. Deepgram (STT) - **Free Tier**
- **Get it**: https://console.deepgram.com/
- **Free tier**: 12,000 minutes/month
- **Why**: Best STT quality with confidence scores (needed for filler filter)

### 4. Cartesia (TTS) - **Free Tier**
- **Get it**: https://cartesia.ai/
- **Free tier**: Available
- **Why**: High-quality voice synthesis

### 5. LiveKit - **Free Tier**
- **Get it**: https://cloud.livekit.io
- **Free tier**: Available
- **Why**: Required for the agent infrastructure

## Quick Setup

1. **Get Groq API Key** (2 minutes):
   ```bash
   # Go to https://console.groq.com/
   # Sign up (free, no credit card)
   # Copy your API key
   ```

2. **Add to .env**:
   ```bash
   GROQ_API_KEY=your-groq-api-key-here
   ```

3. **That's it!** The agent is already configured to use Groq.

## Alternative: Use Google Gemini

If you prefer Google Gemini, edit `test_filler_agent.py`:

```python
# Change this line:
llm=groq.LLM(model="llama-3.3-70b-versatile"),

# To this:
from livekit.plugins import google
llm=google.LLM(model="gemini-2.0-flash-001"),
```

And add to `.env`:
```bash
GOOGLE_API_KEY=your-google-api-key
```

## Cost Comparison

| Provider | Cost | Speed | Quality |
|----------|------|-------|---------|
| **Groq** | **FREE** | ⚡⚡⚡ Very Fast | ⭐⭐⭐⭐ Excellent |
| Google Gemini | FREE | ⚡⚡ Fast | ⭐⭐⭐⭐ Excellent |
| OpenAI | Paid | ⚡⚡ Fast | ⭐⭐⭐⭐⭐ Best |

## Why Groq?

- ✅ **100% Free** - No credit card, no limits (reasonable use)
- ✅ **Very Fast** - Responses in milliseconds
- ✅ **Great Quality** - Llama 3.3 70B is excellent
- ✅ **Easy Setup** - Just get an API key

Perfect for testing the filler filter! 🎉

