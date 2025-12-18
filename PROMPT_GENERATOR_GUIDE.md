# 🍌 Nano Banana Pro - Image Prompt Generator Guide

Transform your ideas into powerful, tailored image generation prompts using the extensive Nano Banana Pro prompt library.

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [Method 1: Python Script (Local)](#method-1-python-script-local)
3. [Method 2: Claude/ChatGPT/Gemini (Cloud)](#method-2-claudechatgptgemini-cloud)
4. [How It Works](#how-it-works)
5. [Use Cases](#use-cases)
6. [Examples](#examples)
7. [Tips for Best Results](#tips-for-best-results)

---

## Quick Start

This tool helps you convert long text, ideas, or modification requests into 2 perfectly tailored Nano Banana Pro prompts using different approaches.

**What you get:**
- 2 completely different prompt approaches from different categories
- Customized specifically to your needs
- Ready-to-use JSON format
- Clear rationale for each approach

---

## Method 1: Python Script (Local)

### Prerequisites

- Python 3.7 or higher
- The `prompt_generator.py` script
- The `README.md` file (prompt library)

### Installation

1. Clone or download this repository
2. Navigate to the directory:
```bash
cd awesome-nanobanana-pro
```

3. Make the script executable (optional):
```bash
chmod +x prompt_generator.py
```

### Usage

Run the script:
```bash
python3 prompt_generator.py
```

### Interactive Flow

The script will guide you through:

**Step 1: Describe Your Vision**
```
Enter your idea, description, or what you want to create/modify:
> I want to create a professional LinkedIn photo from my casual selfie
```

**Step 2: Clarify Your Goals**
The system asks 3-5 questions like:
- What is the primary goal?
- What style or mood are you aiming for?
- What is the intended use case?
- Specific elements to include/avoid?
- Aspect ratio preferences?

**Step 3: Generated Prompts**
You'll receive 2 different approaches in JSON format, saved to `generated_prompts.json`

### Advanced: API Integration (Optional)

To enable full AI-powered prompt generation, you can modify the `generate_prompts()` function to call:
- **OpenAI API** (GPT-4)
- **Anthropic API** (Claude)
- **Google AI API** (Gemini)

Example integration snippet:
```python
import openai

def generate_prompts(self, user_input: str, clarifications: Dict[str, str]) -> Dict:
    openai.api_key = os.getenv("OPENAI_API_KEY")

    context = f"""
    User Request: {user_input}
    Clarifications: {json.dumps(clarifications)}
    Library: {self.library.get_library_summary()}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": context}
        ]
    )

    return json.loads(response.choices[0].message.content)
```

---

## Method 2: Claude/ChatGPT/Gemini (Cloud)

This method doesn't require any coding - just use the system prompt with your preferred LLM.

### Option A: Claude Projects (Recommended)

1. Go to [Claude.ai](https://claude.ai)
2. Create a new Project
3. Click on "Project Knowledge"
4. Copy the entire content of `SYSTEM_PROMPT.md`
5. Paste it as custom instructions
6. Upload the `README.md` as project knowledge (optional but helpful)
7. Start chatting!

### Option B: ChatGPT Custom GPT

1. Go to [ChatGPT](https://chat.openai.com)
2. Click "Explore GPTs" → "Create a GPT"
3. In "Configure" tab:
   - **Name:** Nano Banana Pro Prompt Generator
   - **Description:** Converts ideas into tailored Nano Banana Pro image prompts
   - **Instructions:** Copy and paste entire `SYSTEM_PROMPT.md`
   - **Knowledge:** Upload `README.md` (optional)
4. Save and use!

### Option C: Google Gemini

1. Go to [Gemini](https://gemini.google.com)
2. Start a new chat
3. In your first message, paste the `SYSTEM_PROMPT.md` content
4. Prefix with: "Act according to these instructions for the rest of our conversation:"
5. Start using it!

### Option D: Direct Copy-Paste (Any LLM)

For any LLM, you can simply:
1. Copy the content of `SYSTEM_PROMPT.md`
2. Paste it as the first message
3. Add your request
4. Get tailored prompts!

---

## How It Works

### The Workflow

```
User Input (Text/Idea/Modification Request)
            ↓
    Clarifying Questions (3-5 questions)
            ↓
    AI Analysis of Prompt Library (10 categories, 80+ prompts)
            ↓
    Selection of 2 Different Approaches
            ↓
    Customization & Tailoring
            ↓
    JSON Output (Ready to use with Nano Banana Pro)
```

### Categories Available

1. **Photorealism & Aesthetics** - Professional photos, portraits, nostalgic styles
2. **Creative Experiments** - Artistic compositions, recursive effects, 3D renders
3. **Education & Knowledge** - Infographics, diagrams, visualizations
4. **E-commerce & Virtual Studio** - Product photography, try-ons, mockups
5. **Workplace & Productivity** - Presentations, UI designs, documents
6. **Photo Editing & Restoration** - Enhancement, background removal, expansion
7. **Interior Design** - Floor plans, 3D renders, design boards
8. **Social Media & Marketing** - Thumbnails, posters, viral content
9. **Daily Life & Translation** - Menu translation, localization
10. **Social Networking & Avatars** - Profile pictures, memes, personal branding

---

## Use Cases

### ✅ Creating New Images

**Input:** "I want to create a cozy coffee shop autumn promotional poster"

**Output:** 2 different approaches:
- Approach 1: Social Media & Marketing style
- Approach 2: Photorealistic product photography

### ✅ Modifying Existing Images

**Input:** "I have a casual photo and need it to look like a professional business headshot"

**Output:** 2 different approaches:
- Approach 1: Silicon Valley style professional photo
- Approach 2: Magazine cover portrait

### ✅ Visualizing Concepts

**Input:** "Turn my startup pitch deck text about AI automation into a visual"

**Output:** 2 different approaches:
- Approach 1: Educational infographic style
- Approach 2: 3D isometric illustration

### ✅ Floor Plans & Spaces

**Input:** "Convert this 2D floor plan into a realistic interior design visualization"

**Output:** 2 different approaches:
- Approach 1: Multiple perspective professional design board
- Approach 2: Single wide-angle photorealistic render

---

## Examples

### Example 1: Professional Photography

**User Request:**
```
I want to convert my bathroom selfie into a professional headshot for my resume.
The image should look corporate but approachable.
```

**Questions Asked:**
1. Primary goal? → Professional headshot creation
2. Style preference? → Corporate but friendly
3. Use case? → Resume and LinkedIn
4. Elements to include? → Neutral background, business attire
5. Aspect ratio? → Standard portrait (3:4)

**Generated Output:**
```json
{
  "approach_1": {
    "category": "Photorealism & Aesthetics",
    "title": "Silicon Valley Style Professional Headshot",
    "rationale": "This approach transforms casual photos into polished corporate headshots using studio lighting and professional composition techniques. Perfect for tech industry professionals who want a modern, approachable look.",
    "prompt": "Keep the facial features of the person in the uploaded image exactly consistent. Dress them in a professional navy blue business blazer with a white shirt. Background: Place the subject against a clean, solid dark gray studio photography backdrop with a subtle gradient, slightly lighter behind the subject and darker towards the edges (vignette effect). Photography Style: Shot on a Sony A7III with an 85mm f/1.4 lens, creating flattering portrait compression. Lighting: Use a classic three-point lighting setup. The main key light should create soft, defining shadows on the face. A subtle rim light should separate the subject's shoulders and hair from the dark background. Crucial Details: Render natural skin texture with visible pores, not an airbrushed look. Add natural catchlights to the eyes. The fabric of the blazer should show subtle wool texture. Compose with ample headroom, direct eye contact with camera, confident but friendly expression. Final image should be an ultra-realistic, 8k professional headshot suitable for corporate use."
  },
  "approach_2": {
    "category": "Social Media & Marketing",
    "title": "Modern Magazine Cover Portrait",
    "rationale": "An alternative approach that creates a more dynamic, editorial-style headshot with personality. This works well for creative professionals or those in client-facing roles who want to stand out while maintaining professionalism.",
    "prompt": "Create a photo of a glossy magazine cover featuring the person from the uploaded image. The person should be dressed in smart business casual attire - a well-fitted blazer in a rich color (charcoal, navy, or burgundy) over a crisp shirt. Position the subject slightly off-center, with a subtle confident smile and direct eye contact. Background: Clean, minimalist with a soft gradient from light to darker tones. Lighting: Bright, editorial-style lighting with soft shadows and natural skin texture. Shot with an 85mm f/1.8 lens with shallow depth of field. The overall aesthetic should be professional yet approachable - suitable for LinkedIn or a professional website. Add subtle text overlay in the corner with name and professional title in clean sans-serif font. High-resolution, magazine-quality finish with rich colors and excellent contrast. The result should feel both corporate-appropriate and memorable."
  }
}
```

---

### Example 2: Creative Visualization

**User Request:**
```
I'm writing a children's book about a banana that goes on adventures.
I need to visualize the banana character exploring Tokyo.
```

**Questions Asked:**
1. Primary goal? → Character illustration for children's book
2. Style preference? → Playful, colorful, child-friendly
3. Target age group? → Ages 4-8
4. Specific Tokyo landmarks? → Tokyo Tower, cherry blossoms, busy streets
5. Character personality? → Adventurous, curious, friendly

**Generated Output:**
```json
{
  "approach_1": {
    "category": "Creative Experiments",
    "title": "3D Isometric Tokyo Adventure Diorama",
    "rationale": "This approach creates a charming, toy-like 3D scene that children love. The isometric style makes complex city environments feel organized and fun to explore visually.",
    "prompt": "Create a high-detail 3D isometric diorama of Tokyo, featuring a cute anthropomorphic banana character as the main subject. The scene should show a miniature version of Tokyo with recognizable landmarks: Tokyo Tower in the background, cherry blossom trees with pink petals, a busy crossing (Shibuya-style), and traditional red torii gates. The banana character should have simple friendly facial features (big round eyes, small smile), wearing a tiny backpack, positioned in the center exploring the scene with excited body language. Art style: Soft pastel colors, clean materials, smooth rounded forms, gentle shadows, and subtle reflections - similar to a cute Pixar-style 3D city diorama. Everything should look like a miniature model world that's charming and polished. Include small details like tiny cars, miniature trees, and simple Japanese signage. Lighting should be warm and inviting, like a bright afternoon. The entire scene should feel magical, safe, and adventure-filled, perfect for a children's book illustration. Aspect ratio 16:9 for full spread page."
  },
  "approach_2": {
    "category": "Education & Knowledge",
    "title": "Kids' Crayon Travel Journal Style",
    "rationale": "This alternative approach uses a hand-drawn, crayon-style aesthetic that feels more personal and relatable to children. It mimics how a child might draw their own adventure, making the story more immersive.",
    "prompt": "Create a vibrant, child-like crayon-style illustration titled 'Banana's Tokyo Adventure'. The artwork should look as if it were drawn by a curious child using colorful crayons, featuring a soft, warm light-toned background (pale yellow), combined with bright reds, blues, greens, and other cheerful colors. Main Subject: A cute anthropomorphic banana character with simple facial features (big round happy eyes, small smile) wearing a little explorer's hat or backpack. The banana should be positioned on a winding, zigzagging travel route drawn with arrows and dotted lines connecting multiple Tokyo locations. Travel Route Stops: 'Stop 1: Tokyo Tower - so tall!', 'Stop 2: Cherry blossom park - pink everywhere!', 'Stop 3: Sushi restaurant - yummy!', 'Stop 4: Toy store in Harajuku - so many friends!'. Surrounding Elements: Add many cute doodles around the scene - hand-drawn Tokyo landmarks in Q-style, funny signboards saying things like 'This way to adventure!', sticker-style phrases like 'Tokyo fun!', cute food icons (sushi, ramen, mochi), childlike exclamations like 'Wow!' and 'Amazing!'. Style: The entire composition should feel like a young child's colorful travel diary entry, with handwritten-style text, cozy but lively composition, emphasizing the joy of exploration. Vertical 9:16 format suitable for a picture book page."
  }
}
```

---

## Tips for Best Results

### 💡 Input Tips

1. **Be Specific**: Instead of "make it look good", say "professional corporate aesthetic with warm tones"
2. **Mention Use Case**: Knowing if it's for social media, print, or web helps tailor the approach
3. **Include Constraints**: Mention must-have or must-avoid elements early
4. **Provide Context**: If modifying an image, describe what's wrong with the current version

### 💡 Clarification Tips

1. **Answer Thoughtfully**: Your answers directly affect the customization
2. **Use References**: "Like Apple's minimalist aesthetic" or "Similar to Wes Anderson films"
3. **Be Honest About Skills**: If you're not sure about technical terms, describe in your own words
4. **Mention Limitations**: Budget, time, or technical constraints help tailor realistic prompts

### 💡 Using the Output

1. **Test Both Approaches**: Try both prompts with Nano Banana Pro - sometimes the unexpected one works best
2. **Iterate**: You can always ask for refinements: "Make approach 1 more colorful"
3. **Combine Elements**: Feel free to mix elements from both approaches
4. **Save Your Favorites**: Build your own collection of what works for your style

### 💡 Categories Guide

**For Professional/Business:**
- → Photorealism & Aesthetics
- → Workplace & Productivity

**For Marketing/Sales:**
- → Social Media & Marketing
- → E-commerce & Virtual Studio

**For Creative Projects:**
- → Creative Experiments
- → Social Networking & Avatars

**For Technical/Educational:**
- → Education & Knowledge
- → Interior Design

**For Photo Enhancement:**
- → Photo Editing & Restoration

---

## Troubleshooting

### Python Script Issues

**Problem:** "Could not load prompts from README.md"
- **Solution:** Make sure `README.md` is in the same directory as `prompt_generator.py`

**Problem:** Script doesn't generate intelligent prompts
- **Solution:** The base script provides templates. For full AI generation, integrate an LLM API (see Advanced section)

### LLM Integration Issues

**Problem:** Claude/GPT not following the format
- **Solution:** Remind it: "Please provide the output in the exact JSON format specified"

**Problem:** Prompts are too generic
- **Solution:** Provide more specific details in your clarification answers

**Problem:** Both approaches are too similar
- **Solution:** Explicitly ask: "Please ensure the approaches are from different categories with distinct visual styles"

---

## Contributing

Found a bug or have a suggestion? Please open an issue or submit a PR!

---

## Support

- **Repository:** [awesome-nanobanana-pro](https://github.com/ZeroLu/awesome-nanobanana-pro)
- **Nano Banana Pro:** [Try prompts here](https://nanobananaprompts.com)
- **Questions:** Open an issue on GitHub

---

**Happy Prompting! 🍌**
