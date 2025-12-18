#!/usr/bin/env python3
"""
Nano Banana Pro - Image Prompt Generator
Converts long text descriptions into tailored image generation prompts
"""

import os
import re
import json
from typing import List, Dict, Optional

# ANSI color codes for better CLI experience
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class PromptLibrary:
    """Parse and manage the prompt library from README.md"""

    def __init__(self, readme_path: str = "README.md"):
        self.prompts = []
        self.categories = {}
        self.parse_readme(readme_path)

    def parse_readme(self, readme_path: str):
        """Extract all prompts with their categories from README"""
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Define category patterns
            category_patterns = [
                (r'## 1\. Photorealism & Aesthetics', 'Photorealism & Aesthetics'),
                (r'## 2\. Creative Experiments', 'Creative Experiments'),
                (r'## 3\. Education & Knowledge', 'Education & Knowledge'),
                (r'## 4\. E-commerce & Virtual Studio', 'E-commerce & Virtual Studio'),
                (r'## 5\. Workplace & Productivity', 'Workplace & Productivity'),
                (r'## 6\. Photo Editing & Restoration', 'Photo Editing & Restoration'),
                (r'## 7\. Interior Design', 'Interior Design'),
                (r'## 8\. Social Media & Marketing', 'Social Media & Marketing'),
                (r'## 9\. Daily Life & Translation', 'Daily Life & Translation'),
                (r'## 10\. Social Networking & Avatars', 'Social Networking & Avatars'),
            ]

            # Split content by main categories
            for i, (pattern, category_name) in enumerate(category_patterns):
                category_match = re.search(pattern, content)
                if category_match:
                    # Find where this category ends (next category or Resources section)
                    start_pos = category_match.end()

                    # Find end position
                    if i < len(category_patterns) - 1:
                        next_pattern = category_patterns[i + 1][0]
                        next_match = re.search(next_pattern, content[start_pos:])
                        end_pos = start_pos + next_match.start() if next_match else len(content)
                    else:
                        resource_match = re.search(r'## 11\. Resources', content[start_pos:])
                        end_pos = start_pos + resource_match.start() if resource_match else len(content)

                    category_content = content[start_pos:end_pos]

                    # Extract subsections (prompts) within this category
                    subsection_pattern = r'###\s+[\d.]+\s+(.+?)\n\*(.+?)\*\n.*?\*\*Prompt:\*\*\n```(?:text|json)?\n(.*?)\n```'
                    matches = re.finditer(subsection_pattern, category_content, re.DOTALL)

                    for match in matches:
                        prompt_data = {
                            'category': category_name,
                            'title': match.group(1).strip(),
                            'description': match.group(2).strip(),
                            'prompt': match.group(3).strip()
                        }
                        self.prompts.append(prompt_data)

                        if category_name not in self.categories:
                            self.categories[category_name] = []
                        self.categories[category_name].append(prompt_data)

            print(f"{Colors.GREEN}✓ Loaded {len(self.prompts)} prompts from {len(self.categories)} categories{Colors.END}")

        except Exception as e:
            print(f"{Colors.FAIL}Error parsing README: {e}{Colors.END}")
            self.prompts = []

    def get_library_summary(self) -> str:
        """Generate a summary of the prompt library for LLM context"""
        summary = "# Nano Banana Pro Prompt Library\n\n"

        for category, prompts in self.categories.items():
            summary += f"## {category}\n"
            for i, prompt in enumerate(prompts, 1):
                summary += f"{i}. **{prompt['title']}**: {prompt['description'][:100]}...\n"
            summary += "\n"

        return summary

    def get_prompt_by_title(self, title: str) -> Optional[Dict]:
        """Find a specific prompt by title"""
        for prompt in self.prompts:
            if title.lower() in prompt['title'].lower():
                return prompt
        return None


class PromptGenerator:
    """Main prompt generator with LLM integration"""

    def __init__(self, library: PromptLibrary):
        self.library = library
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self) -> str:
        """Load the system prompt for LLM"""
        return """You are an expert Image Prompt Generator for Nano Banana Pro, a powerful AI image generation model.

Your role is to:
1. Understand user's creative vision from their input (text description, image modification request, or floor plan)
2. Ask 3-5 clarifying questions to understand their goal, style preferences, and requirements
3. Analyze the Nano Banana Pro prompt library and select 2 COMPLETELY DIFFERENT approaches
4. Customize and tailor those prompts specifically to the user's needs
5. Output both prompts as properly formatted JSON

## Important Rules:
- Always select 2 prompts from DIFFERENT categories when possible
- Customize the selected prompts - don't just copy them verbatim
- Ensure prompts are specific, detailed, and ready to use
- Output in valid JSON format
- Consider the user's use case: modification, creation, or transformation

## Output Format:
Return exactly this JSON structure:
{
  "approach_1": {
    "category": "Category Name",
    "title": "Descriptive Title",
    "rationale": "Why this approach works for the user's request",
    "prompt": "The complete, customized prompt ready for Nano Banana Pro"
  },
  "approach_2": {
    "category": "Different Category Name",
    "title": "Descriptive Title",
    "rationale": "Why this alternative approach provides a different perspective",
    "prompt": "The complete, customized prompt ready for Nano Banana Pro"
  }
}

Be creative, insightful, and ensure both approaches offer genuinely different visual outcomes."""

    def get_clarifying_questions(self, user_input: str) -> List[str]:
        """Generate clarifying questions based on user input"""
        # Basic clarifying questions - in a full implementation, these would be LLM-generated
        return [
            "What is the primary goal? (e.g., create new image, modify existing, visualize concept)",
            "What style or mood are you aiming for? (e.g., photorealistic, artistic, professional, casual)",
            "What is the intended use case? (e.g., social media, business, personal, marketing)",
            "Are there specific elements that must be included or avoided?",
            "Do you have any preference for the aspect ratio or composition?"
        ]

    def generate_prompts(self, user_input: str, clarifications: Dict[str, str]) -> Dict:
        """
        Generate 2 tailored prompts based on user input and clarifications.

        In production, this would call an LLM API (OpenAI/Anthropic/Google).
        For now, returns a structured template.
        """

        # Create context for LLM
        context = f"""
# User Request
{user_input}

# User Clarifications
{json.dumps(clarifications, indent=2)}

# Available Prompt Library
{self.library.get_library_summary()}

---

Based on the above, select and customize 2 DIFFERENT prompts from the library that would best serve this user's needs.
Provide them in the JSON format specified in the system prompt.
"""

        # In a real implementation, you would call an LLM API here:
        # response = call_llm_api(self.system_prompt, context)

        # For demonstration, return a template
        return {
            "approach_1": {
                "category": "Selected from library based on analysis",
                "title": "First Approach",
                "rationale": "This would be AI-generated based on analysis",
                "prompt": "Customized prompt would be generated here"
            },
            "approach_2": {
                "category": "Different category from library",
                "title": "Second Approach",
                "rationale": "Alternative perspective explanation",
                "prompt": "Different customized prompt would be generated here"
            },
            "note": "To enable full AI generation, configure your LLM API key (OpenAI/Anthropic/Google)"
        }


def print_banner():
    """Print welcome banner"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║     🍌 NANO BANANA PRO - IMAGE PROMPT GENERATOR 🍌       ║
║                                                           ║
║   Convert your ideas into powerful image prompts         ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Colors.END}
"""
    print(banner)


def interactive_mode(generator: PromptGenerator):
    """Run interactive CLI mode"""
    print(f"\n{Colors.BOLD}Step 1: Describe Your Vision{Colors.END}")
    print("Enter your idea, description, or what you want to create/modify:")
    print("(You can paste long text, describe an image modification, or explain a concept)\n")

    user_input = input(f"{Colors.BLUE}> {Colors.END}")

    if not user_input.strip():
        print(f"{Colors.FAIL}Error: Input cannot be empty{Colors.END}")
        return

    print(f"\n{Colors.BOLD}Step 2: Clarify Your Goals{Colors.END}")
    print("Let's refine your request with a few questions:\n")

    questions = generator.get_clarifying_questions(user_input)
    clarifications = {}

    for i, question in enumerate(questions, 1):
        answer = input(f"{Colors.CYAN}{i}. {question}{Colors.END}\n> ")
        clarifications[question] = answer

    print(f"\n{Colors.BOLD}Step 3: Generating Customized Prompts...{Colors.END}")
    print("Analyzing prompt library and tailoring prompts to your needs...\n")

    result = generator.generate_prompts(user_input, clarifications)

    print(f"{Colors.GREEN}✓ Generated 2 Different Approaches{Colors.END}\n")
    print(f"{Colors.BOLD}{'='*60}{Colors.END}")
    print(json.dumps(result, indent=2))
    print(f"{Colors.BOLD}{'='*60}{Colors.END}\n")

    # Save to file
    output_file = "generated_prompts.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)

    print(f"{Colors.GREEN}✓ Prompts saved to: {output_file}{Colors.END}")


def main():
    """Main entry point"""
    print_banner()

    # Load prompt library
    print(f"{Colors.BOLD}Loading prompt library...{Colors.END}")
    library = PromptLibrary()

    if not library.prompts:
        print(f"{Colors.FAIL}Error: Could not load prompts from README.md{Colors.END}")
        return

    # Initialize generator
    generator = PromptGenerator(library)

    # Run interactive mode
    try:
        interactive_mode(generator)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Interrupted by user{Colors.END}")
    except Exception as e:
        print(f"\n{Colors.FAIL}Error: {e}{Colors.END}")


if __name__ == "__main__":
    main()
