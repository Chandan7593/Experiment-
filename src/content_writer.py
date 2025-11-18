"""Content Writer - Generates platform-specific social media content"""

import anthropic
import os
from typing import Dict, List
from enum import Enum


class Platform(Enum):
    """Social media platforms"""
    TWITTER = "twitter"
    LINKEDIN = "linkedin"


class ContentWriter:
    """Generates optimized content for different social media platforms"""

    def __init__(self, api_key: str = None):
        """Initialize the content writer with Anthropic API"""
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY must be set in environment or passed directly")
        self.client = anthropic.Anthropic(api_key=self.api_key)

    def write_twitter_post(self, topic: str, context: str = None, style: str = "professional") -> Dict:
        """
        Write a Twitter post (tweet)

        Args:
            topic: The topic to write about
            context: Optional context or market insights
            style: Writing style (professional, casual, thought-leadership, etc.)

        Returns:
            Dictionary with the tweet and metadata
        """
        prompt = f"""Write an engaging Twitter post (tweet) about the following topic:

Topic: {topic}
{f"Context: {context}" if context else ""}
Style: {style}

Guidelines:
- Keep it under 280 characters
- Make it engaging and valuable
- Use appropriate hashtags (2-3 max)
- Include a hook or compelling opening
- Consider adding a call-to-action if relevant
- Make it shareable

Provide ONLY the tweet text, nothing else."""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=300,
            messages=[{"role": "user", "content": prompt}]
        )

        tweet = message.content[0].text.strip()

        return {
            "platform": "twitter",
            "topic": topic,
            "content": tweet,
            "character_count": len(tweet),
            "style": style
        }

    def write_twitter_thread(self, topic: str, context: str = None, num_tweets: int = 5, style: str = "professional") -> Dict:
        """
        Write a Twitter thread

        Args:
            topic: The topic to write about
            context: Optional context or market insights
            num_tweets: Number of tweets in the thread
            style: Writing style

        Returns:
            Dictionary with the thread and metadata
        """
        prompt = f"""Write an engaging Twitter thread about the following topic:

Topic: {topic}
{f"Context: {context}" if context else ""}
Style: {style}
Number of tweets: {num_tweets}

Guidelines:
- Each tweet should be under 280 characters
- Start with a compelling hook in the first tweet
- Build a logical narrative through the thread
- Each tweet should add value
- End with a strong conclusion or call-to-action
- Use numbers (1/, 2/, etc.) to indicate thread position
- Include relevant hashtags in the first and last tweets

Provide each tweet on a separate line, prefixed with the tweet number (1/, 2/, etc.)."""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        thread_text = message.content[0].text.strip()
        tweets = self._parse_thread(thread_text)

        return {
            "platform": "twitter",
            "topic": topic,
            "thread": tweets,
            "tweet_count": len(tweets),
            "style": style
        }

    def write_linkedin_post(self, topic: str, context: str = None, style: str = "professional", length: str = "medium") -> Dict:
        """
        Write a LinkedIn post

        Args:
            topic: The topic to write about
            context: Optional context or market insights
            style: Writing style
            length: Post length (short: ~150 words, medium: ~300 words, long: ~500 words)

        Returns:
            Dictionary with the post and metadata
        """
        length_guidelines = {
            "short": "approximately 150 words",
            "medium": "approximately 300 words",
            "long": "approximately 500 words"
        }

        prompt = f"""Write a compelling LinkedIn post about the following topic:

Topic: {topic}
{f"Context: {context}" if context else ""}
Style: {style}
Target Length: {length_guidelines.get(length, length_guidelines["medium"])}

Guidelines:
- Start with a hook that grabs attention
- Use short paragraphs and line breaks for readability
- Share valuable insights or actionable advice
- Include a personal touch or story if relevant
- End with engagement prompt (question or call-to-action)
- Use relevant hashtags (3-5) at the end
- Professional but conversational tone
- Format for easy mobile reading

Provide ONLY the post text, nothing else."""

        max_tokens = {"short": 500, "medium": 800, "long": 1200}.get(length, 800)

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}]
        )

        post = message.content[0].text.strip()
        word_count = len(post.split())

        return {
            "platform": "linkedin",
            "topic": topic,
            "content": post,
            "word_count": word_count,
            "style": style,
            "length": length
        }

    def write_linkedin_article(self, topic: str, context: str = None, style: str = "professional") -> Dict:
        """
        Write a LinkedIn article (long-form content)

        Args:
            topic: The topic to write about
            context: Optional context or market insights
            style: Writing style

        Returns:
            Dictionary with the article and metadata
        """
        prompt = f"""Write a comprehensive LinkedIn article about the following topic:

Topic: {topic}
{f"Context: {context}" if context else ""}
Style: {style}

Guidelines:
- Create an attention-grabbing title
- Write 800-1200 words
- Include clear sections with subheadings
- Start with a compelling introduction
- Provide valuable insights and actionable advice
- Use examples or case studies
- Include a strong conclusion
- Add relevant hashtags at the end

Format:
TITLE: [Article title]

[Article content with sections]

HASHTAGS: [hashtags]"""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=3000,
            messages=[{"role": "user", "content": prompt}]
        )

        article_text = message.content[0].text.strip()
        article_data = self._parse_article(article_text)

        return {
            "platform": "linkedin",
            "topic": topic,
            "title": article_data.get("title", ""),
            "content": article_data.get("content", ""),
            "hashtags": article_data.get("hashtags", []),
            "word_count": len(article_data.get("content", "").split()),
            "style": style
        }

    def _parse_thread(self, thread_text: str) -> List[str]:
        """Parse tweets from a thread"""
        tweets = []
        current_tweet = ""

        for line in thread_text.split('\n'):
            line = line.strip()
            if not line:
                continue

            # Check if line starts with a thread number
            if line[:3].rstrip('/').rstrip(')').rstrip('.').isdigit():
                if current_tweet:
                    tweets.append(current_tweet.strip())
                current_tweet = line
            else:
                current_tweet += " " + line if current_tweet else line

        if current_tweet:
            tweets.append(current_tweet.strip())

        return tweets

    def _parse_article(self, article_text: str) -> Dict:
        """Parse article components"""
        lines = article_text.split('\n')
        title = ""
        content_lines = []
        hashtags = []

        in_content = False

        for line in lines:
            line_stripped = line.strip()

            if line_stripped.startswith('TITLE:'):
                title = line_stripped.split(':', 1)[1].strip()
            elif line_stripped.startswith('HASHTAGS:'):
                hashtags_text = line_stripped.split(':', 1)[1].strip()
                hashtags = [tag.strip() for tag in hashtags_text.replace('#', '').split()]
            elif title and not in_content and line_stripped and not line_stripped.startswith('TITLE'):
                in_content = True
                content_lines.append(line)
            elif in_content and not line_stripped.startswith('HASHTAGS'):
                content_lines.append(line)

        content = '\n'.join(content_lines).strip()

        return {
            "title": title,
            "content": content,
            "hashtags": hashtags
        }
