"""Market Research Module - Analyzes markets and identifies trends"""

import anthropic
import os
from typing import Dict, List


class MarketResearcher:
    """Conducts AI-powered market research and trend analysis"""

    def __init__(self, api_key: str = None):
        """Initialize the market researcher with Anthropic API"""
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY must be set in environment or passed directly")
        self.client = anthropic.Anthropic(api_key=self.api_key)

    def analyze_market(self, industry: str, target_audience: str = None, focus_areas: List[str] = None) -> Dict:
        """
        Analyze a market and identify key trends, pain points, and opportunities

        Args:
            industry: The industry or niche to research
            target_audience: Optional specific audience to focus on
            focus_areas: Optional list of specific areas to research

        Returns:
            Dictionary containing market insights
        """
        prompt = f"""You are a market research analyst. Conduct comprehensive market research on the following:

Industry/Niche: {industry}
{f"Target Audience: {target_audience}" if target_audience else ""}
{f"Focus Areas: {', '.join(focus_areas)}" if focus_areas else ""}

Provide a detailed analysis including:
1. Current market trends and dynamics
2. Key challenges and pain points
3. Emerging opportunities
4. Content themes that would resonate with this audience
5. Tone and messaging recommendations

Format your response as a structured analysis."""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        analysis = message.content[0].text

        return {
            "industry": industry,
            "target_audience": target_audience,
            "analysis": analysis,
            "raw_response": message
        }

    def identify_trending_topics(self, industry: str, count: int = 5) -> List[str]:
        """
        Identify trending topics in a given industry

        Args:
            industry: The industry to research
            count: Number of topics to return

        Returns:
            List of trending topics
        """
        prompt = f"""You are a trend analyst. Identify the top {count} trending topics and themes in the {industry} industry right now.

Consider:
- Current events and news
- Emerging technologies
- Common challenges
- Opportunities for thought leadership

Provide ONLY a numbered list of topics, one per line, without additional explanation."""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )

        topics_text = message.content[0].text
        topics = [line.strip() for line in topics_text.split('\n') if line.strip() and any(c.isalnum() for c in line)]

        # Clean up numbering
        topics = [topic.split('.', 1)[-1].strip() if '.' in topic[:5] else topic for topic in topics]

        return topics[:count]
