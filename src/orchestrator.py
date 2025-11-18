"""Content Orchestrator - Main workflow coordinator"""

import os
from typing import Dict, List, Optional
from .market_research import MarketResearcher
from .theme_generator import ThemeGenerator
from .content_writer import ContentWriter


class ContentOrchestrator:
    """Orchestrates the entire content creation workflow"""

    def __init__(self, api_key: str = None):
        """Initialize the orchestrator with all components"""
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY must be set in environment or passed directly")

        self.researcher = MarketResearcher(api_key=self.api_key)
        self.theme_generator = ThemeGenerator(api_key=self.api_key)
        self.content_writer = ContentWriter(api_key=self.api_key)

    def full_workflow(
        self,
        industry: str,
        target_audience: str = None,
        num_themes: int = 3,
        num_topics_per_theme: int = 5,
        content_types: List[str] = None
    ) -> Dict:
        """
        Run the complete workflow: research -> themes -> topics -> content

        Args:
            industry: The industry or niche to focus on
            target_audience: Optional specific target audience
            num_themes: Number of themes to generate
            num_topics_per_theme: Number of topics per theme
            content_types: Types of content to generate (twitter_post, twitter_thread, linkedin_post, linkedin_article)

        Returns:
            Complete workflow results
        """
        if content_types is None:
            content_types = ["twitter_post", "linkedin_post"]

        print(f"\n🔍 Analyzing market: {industry}")
        print("=" * 60)

        # Step 1: Market Research
        market_analysis = self.researcher.analyze_market(
            industry=industry,
            target_audience=target_audience
        )
        print("\n✅ Market analysis complete")

        # Step 2: Generate Themes
        print(f"\n🎨 Generating {num_themes} content themes...")
        themes = self.theme_generator.generate_themes(
            market_analysis=market_analysis["analysis"],
            count=num_themes
        )
        print(f"✅ Generated {len(themes)} themes")

        # Step 3: Generate Topics for Each Theme
        all_topics = {}
        for i, theme in enumerate(themes, 1):
            print(f"\n📝 Generating topics for theme {i}: {theme['title']}")
            topics = self.theme_generator.generate_topics(
                theme=theme['title'] + ": " + theme.get('description', ''),
                count=num_topics_per_theme
            )
            all_topics[theme['title']] = topics
            print(f"✅ Generated {len(topics)} topics")

        # Step 4: Generate Sample Content
        print(f"\n✍️  Generating sample content...")
        sample_content = self._generate_sample_content(themes, all_topics, content_types)
        print(f"✅ Generated {len(sample_content)} pieces of content")

        return {
            "industry": industry,
            "target_audience": target_audience,
            "market_analysis": market_analysis["analysis"],
            "themes": themes,
            "topics": all_topics,
            "sample_content": sample_content
        }

    def quick_content(
        self,
        topic: str,
        platform: str = "twitter",
        content_format: str = "post",
        context: str = None
    ) -> Dict:
        """
        Quickly generate content for a specific topic

        Args:
            topic: The topic to write about
            platform: twitter or linkedin
            content_format: post, thread (twitter), or article (linkedin)
            context: Optional context

        Returns:
            Generated content
        """
        print(f"\n✍️  Generating {platform} {content_format}...")

        if platform == "twitter":
            if content_format == "thread":
                content = self.content_writer.write_twitter_thread(
                    topic=topic,
                    context=context
                )
            else:
                content = self.content_writer.write_twitter_post(
                    topic=topic,
                    context=context
                )
        else:  # linkedin
            if content_format == "article":
                content = self.content_writer.write_linkedin_article(
                    topic=topic,
                    context=context
                )
            else:
                content = self.content_writer.write_linkedin_post(
                    topic=topic,
                    context=context
                )

        print("✅ Content generated")
        return content

    def _generate_sample_content(
        self,
        themes: List[Dict],
        all_topics: Dict[str, List[str]],
        content_types: List[str]
    ) -> List[Dict]:
        """Generate sample content for each theme"""
        sample_content = []

        # Pick one topic from the first theme for each content type
        if themes and all_topics:
            first_theme = themes[0]['title']
            topics = all_topics.get(first_theme, [])

            if topics:
                topic = topics[0]
                context = f"Theme: {first_theme}. {themes[0].get('description', '')}"

                for content_type in content_types:
                    if content_type == "twitter_post":
                        content = self.content_writer.write_twitter_post(
                            topic=topic,
                            context=context
                        )
                        sample_content.append(content)
                    elif content_type == "twitter_thread":
                        content = self.content_writer.write_twitter_thread(
                            topic=topic,
                            context=context
                        )
                        sample_content.append(content)
                    elif content_type == "linkedin_post":
                        content = self.content_writer.write_linkedin_post(
                            topic=topic,
                            context=context
                        )
                        sample_content.append(content)
                    elif content_type == "linkedin_article":
                        content = self.content_writer.write_linkedin_article(
                            topic=topic,
                            context=context
                        )
                        sample_content.append(content)

        return sample_content

    def research_only(self, industry: str, target_audience: str = None) -> Dict:
        """Run only the market research phase"""
        print(f"\n🔍 Analyzing market: {industry}")
        analysis = self.researcher.analyze_market(
            industry=industry,
            target_audience=target_audience
        )
        print("✅ Market analysis complete")
        return analysis

    def themes_only(self, industry: str, num_themes: int = 5) -> List[Dict]:
        """Research market and generate themes"""
        print(f"\n🔍 Analyzing market: {industry}")
        analysis = self.researcher.analyze_market(industry=industry)
        print("✅ Market analysis complete")

        print(f"\n🎨 Generating {num_themes} content themes...")
        themes = self.theme_generator.generate_themes(
            market_analysis=analysis["analysis"],
            count=num_themes
        )
        print(f"✅ Generated {len(themes)} themes")

        return themes
