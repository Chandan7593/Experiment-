#!/usr/bin/env python3
"""
Example usage of the Social Media Content Writer
"""

import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.orchestrator import ContentOrchestrator
from src.market_research import MarketResearcher
from src.theme_generator import ThemeGenerator
from src.content_writer import ContentWriter


def example_1_full_workflow():
    """Example: Full workflow from research to content"""
    print("\n" + "=" * 80)
    print("EXAMPLE 1: Full Workflow")
    print("=" * 80)

    orchestrator = ContentOrchestrator()

    results = orchestrator.full_workflow(
        industry="AI/ML SaaS for developers",
        target_audience="Software engineers and tech leads",
        num_themes=2,
        num_topics_per_theme=3,
        content_types=["twitter_post", "linkedin_post"]
    )

    print(f"\n✅ Generated {len(results['themes'])} themes")
    print(f"✅ Generated {sum(len(topics) for topics in results['topics'].values())} topics")
    print(f"✅ Generated {len(results['sample_content'])} pieces of content")


def example_2_quick_twitter():
    """Example: Quick Twitter post generation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Quick Twitter Post")
    print("=" * 80)

    orchestrator = ContentOrchestrator()

    content = orchestrator.quick_content(
        topic="Why code reviews are essential for team productivity",
        platform="twitter",
        content_format="post"
    )

    print(f"\nGenerated tweet ({content['character_count']} chars):")
    print("-" * 80)
    print(content['content'])


def example_3_quick_linkedin():
    """Example: Quick LinkedIn post generation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 3: Quick LinkedIn Post")
    print("=" * 80)

    orchestrator = ContentOrchestrator()

    content = orchestrator.quick_content(
        topic="How AI is transforming software development workflows",
        platform="linkedin",
        content_format="post"
    )

    print(f"\nGenerated LinkedIn post ({content['word_count']} words):")
    print("-" * 80)
    print(content['content'])


def example_4_twitter_thread():
    """Example: Twitter thread generation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Twitter Thread")
    print("=" * 80)

    writer = ContentWriter()

    thread = writer.write_twitter_thread(
        topic="5 ways to improve your code quality",
        num_tweets=5
    )

    print(f"\nGenerated thread with {thread['tweet_count']} tweets:")
    print("-" * 80)
    for i, tweet in enumerate(thread['thread'], 1):
        print(f"\n{i}. {tweet}")


def example_5_market_research():
    """Example: Market research only"""
    print("\n" + "=" * 80)
    print("EXAMPLE 5: Market Research")
    print("=" * 80)

    researcher = MarketResearcher()

    analysis = researcher.analyze_market(
        industry="Cybersecurity for small businesses",
        target_audience="Non-technical business owners"
    )

    print("\nMarket Analysis:")
    print("-" * 80)
    print(analysis['analysis'][:500] + "...")  # Print first 500 chars


def example_6_theme_generation():
    """Example: Theme generation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 6: Theme Generation")
    print("=" * 80)

    orchestrator = ContentOrchestrator()

    themes = orchestrator.themes_only(
        industry="E-commerce for fashion brands",
        num_themes=3
    )

    print(f"\nGenerated {len(themes)} themes:")
    for i, theme in enumerate(themes, 1):
        print(f"\n{i}. {theme.get('title')}")
        print(f"   {theme.get('description')}")


if __name__ == "__main__":
    # Check for API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("❌ Please set ANTHROPIC_API_KEY environment variable")
        sys.exit(1)

    print("\n" + "=" * 80)
    print("SOCIAL MEDIA CONTENT WRITER - EXAMPLES")
    print("=" * 80)

    # Run examples (comment out the ones you don't want to run)
    try:
        # example_1_full_workflow()
        # example_2_quick_twitter()
        # example_3_quick_linkedin()
        # example_4_twitter_thread()
        # example_5_market_research()
        example_6_theme_generation()

        print("\n" + "=" * 80)
        print("✅ Examples completed!")
        print("=" * 80 + "\n")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
