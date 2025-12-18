# 🚀 Quick Start - Image Prompt Generator

Get started in 60 seconds!

## Choose Your Method

### 🐍 Method 1: Python Script (Local)

```bash
# Run the script
python3 prompt_generator.py

# Follow the interactive prompts
# Your results will be saved to generated_prompts.json
```

**That's it!** The script will guide you through the rest.

---

### 💬 Method 2: Use with Claude

1. Open [Claude.ai](https://claude.ai)
2. Start a new conversation
3. Copy this message and send it:

```
I want you to act as a Nano Banana Pro Image Prompt Generator.

Your job:
1. I'll describe what I want to create or modify
2. Ask me 3-5 clarifying questions about style, goal, and use case
3. Analyze the Nano Banana Pro prompt library (you have context from the awesome-nanobanana-pro repository)
4. Generate 2 completely different approaches from different categories
5. Output them as JSON prompts I can use directly

The output format should be:
{
  "approach_1": {
    "category": "...",
    "title": "...",
    "rationale": "...",
    "prompt": "..."
  },
  "approach_2": {
    "category": "...",
    "title": "...",
    "rationale": "...",
    "prompt": "..."
  }
}

Ready? Here's what I want: [DESCRIBE YOUR VISION HERE]
```

Replace `[DESCRIBE YOUR VISION HERE]` with your actual request.

---

### 🤖 Method 3: Use with ChatGPT

1. Open [ChatGPT](https://chat.openai.com)
2. Copy the entire content of `SYSTEM_PROMPT.md`
3. Paste it as your first message
4. Add your request at the end
5. Get your custom prompts!

---

## Example Request

**Good request example:**
```
I want to create a professional LinkedIn photo from my casual bathroom selfie.
I work in tech and want to look approachable but professional.
```

**What happens next:**
1. The system asks clarifying questions (style, background color, attire, etc.)
2. You answer them
3. You receive 2 completely different prompt approaches
4. Both are ready to use with Nano Banana Pro!

---

## Quick Tips

✅ **DO:**
- Be specific about your goal
- Mention your use case (LinkedIn, Instagram, business card, etc.)
- Describe the desired mood (professional, playful, artistic)
- Say if you're modifying an existing image or creating new

❌ **DON'T:**
- Be too vague ("make something cool")
- Forget to mention important constraints
- Skip the clarifying questions - they improve results!

---

## What You'll Get

Each approach includes:
- **Category**: Which prompt library category it's from
- **Title**: Descriptive name for the approach
- **Rationale**: Why this approach works for your request
- **Prompt**: Complete, ready-to-use prompt for Nano Banana Pro

Example output: See `example_output.json`

---

## Need Help?

- 📖 Full Guide: `PROMPT_GENERATOR_GUIDE.md`
- 🔧 System Prompt: `SYSTEM_PROMPT.md`
- 🐛 Issues: Open an issue on GitHub
- 💡 Examples: Check `example_output.json`

---

**Happy Creating! 🍌**
