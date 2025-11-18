"""Theme and Topic Generator - Creates content themes and specific topics"""

import anthropic
import os
from typing import Dict, List


class ThemeGenerator:
    """Generates content themes and topics based on market research"""

    def __init__(self, api_key: str = None):
        """Initialize the theme generator with Anthropic API"""
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY must be set in environment or passed directly")
        self.client = anthropic.Anthropic(api_key=self.api_key)

    def generate_themes(self, market_analysis: str, count: int = 5) -> List[Dict]:
        """
        Generate content themes based on market analysis

        Args:
            market_analysis: The market research analysis text
            count: Number of themes to generate

        Returns:
            List of theme dictionaries with title and description
        """
        prompt = f"""Based on the following market analysis, generate {count} compelling content themes that would resonate with the target audience.

Market Analysis:
{market_analysis}

For each theme, provide:
1. A catchy theme title
2. A brief description of the theme
3. Why it matters to the audience

Format each theme as:
THEME [number]: [Title]
DESCRIPTION: [Description]
WHY IT MATTERS: [Explanation]

Separate each theme with a blank line."""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}]
        )

        themes_text = message.content[0].text
        themes = self._parse_themes(themes_text)

        return themes[:count]

    def generate_topics(self, theme: str, count: int = 10) -> List[str]:
        """
        Generate specific topics for a given theme

        Args:
            theme: The theme to generate topics for
            count: Number of topics to generate

        Returns:
            List of specific topic ideas
        """
        prompt = f"""Generate {count} specific, actionable content topic ideas for the following theme:

Theme: {theme}

Each topic should be:
- Specific and focused
- Interesting and engaging
- Suitable for social media content
- Valuable to the audience

Provide ONLY a numbered list of topics, one per line."""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=800,
            messages=[{"role": "user", "content": prompt}]
        )

        topics_text = message.content[0].text
        topics = [line.strip() for line in topics_text.split('\n') if line.strip() and any(c.isalnum() for c in line)]

        # Clean up numbering
        topics = [topic.split('.', 1)[-1].strip() if '.' in topic[:5] else topic for topic in topics]

        return topics[:count]

    def _parse_themes(self, themes_text: str) -> List[Dict]:
        """Parse the themes from the AI response"""
        themes = []
        current_theme = {}

        for line in themes_text.split('\n'):
            line = line.strip()
            if not line:
                if current_theme:
                    themes.append(current_theme)
                    current_theme = {}
                continue

            if line.startswith('THEME'):
                # Extract theme title
                if ':' in line:
                    title = line.split(':', 1)[1].strip()
                    current_theme['title'] = title
            elif line.startswith('DESCRIPTION:'):
                current_theme['description'] = line.split(':', 1)[1].strip()
            elif line.startswith('WHY IT MATTERS:'):
                current_theme['why_it_matters'] = line.split(':', 1)[1].strip()

        # Add the last theme if exists
        if current_theme:
            themes.append(current_theme)

        return themes
