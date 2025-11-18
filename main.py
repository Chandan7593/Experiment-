#!/usr/bin/env python3
"""
Social Media Content Writer
AI-powered content generation for Twitter and LinkedIn
"""

import os
import sys
import argparse
import json
from pathlib import Path
from dotenv import load_dotenv

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.orchestrator import ContentOrchestrator


def load_environment():
    """Load environment variables"""
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ Error: ANTHROPIC_API_KEY not found in environment")
        print("Please set it in a .env file or export it as an environment variable")
        print("\nExample .env file:")
        print("ANTHROPIC_API_KEY=your_api_key_here")
        sys.exit(1)
    return api_key


def print_divider():
    """Print a visual divider"""
    print("\n" + "=" * 80 + "\n")


def display_market_analysis(analysis: str):
    """Display market analysis results"""
    print_divider()
    print("📊 MARKET ANALYSIS")
    print_divider()
    print(analysis)


def display_themes(themes: list):
    """Display generated themes"""
    print_divider()
    print("🎨 CONTENT THEMES")
    print_divider()

    for i, theme in enumerate(themes, 1):
        print(f"\n{i}. {theme.get('title', 'Untitled')}")
        print(f"   Description: {theme.get('description', 'N/A')}")
        if 'why_it_matters' in theme:
            print(f"   Why it matters: {theme.get('why_it_matters')}")


def display_topics(all_topics: dict):
    """Display generated topics"""
    print_divider()
    print("📝 CONTENT TOPICS")
    print_divider()

    for theme, topics in all_topics.items():
        print(f"\n🎯 {theme}")
        for i, topic in enumerate(topics, 1):
            print(f"   {i}. {topic}")


def display_content(content_list: list):
    """Display generated content"""
    print_divider()
    print("✍️  SAMPLE CONTENT")
    print_divider()

    for content in content_list:
        platform = content.get('platform', 'unknown').upper()
        print(f"\n{'─' * 80}")
        print(f"Platform: {platform}")

        if platform == "TWITTER":
            if 'thread' in content:
                print(f"Type: Thread ({content.get('tweet_count')} tweets)")
                print(f"\n{'-' * 80}\n")
                for tweet in content['thread']:
                    print(tweet)
                    print()
            else:
                print(f"Type: Single Tweet")
                print(f"Characters: {content.get('character_count')}")
                print(f"\n{'-' * 80}\n")
                print(content['content'])

        elif platform == "LINKEDIN":
            if 'title' in content:
                print(f"Type: Article")
                print(f"Title: {content.get('title')}")
                print(f"Words: {content.get('word_count')}")
                print(f"\n{'-' * 80}\n")
                print(content['content'])
                if content.get('hashtags'):
                    print(f"\nHashtags: {' '.join(['#' + tag for tag in content['hashtags']])}")
            else:
                print(f"Type: Post")
                print(f"Words: {content.get('word_count')}")
                print(f"\n{'-' * 80}\n")
                print(content['content'])


def save_results(results: dict, output_file: str):
    """Save results to a JSON file"""
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)

    print(f"\n💾 Results saved to: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="AI-powered social media content writer for Twitter and LinkedIn",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full workflow - research, themes, topics, and content
  python main.py full --industry "AI/ML SaaS" --audience "Software Engineers"

  # Quick content generation
  python main.py quick --topic "The future of AI agents" --platform twitter --format post

  # Research only
  python main.py research --industry "E-commerce" --audience "Small business owners"

  # Generate themes only
  python main.py themes --industry "Cybersecurity"
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Command to run')

    # Full workflow command
    full_parser = subparsers.add_parser('full', help='Run full content creation workflow')
    full_parser.add_argument('--industry', '-i', required=True, help='Industry or niche')
    full_parser.add_argument('--audience', '-a', help='Target audience')
    full_parser.add_argument('--themes', type=int, default=3, help='Number of themes (default: 3)')
    full_parser.add_argument('--topics', type=int, default=5, help='Topics per theme (default: 5)')
    full_parser.add_argument('--content-types', nargs='+',
                           choices=['twitter_post', 'twitter_thread', 'linkedin_post', 'linkedin_article'],
                           default=['twitter_post', 'linkedin_post'],
                           help='Types of content to generate')
    full_parser.add_argument('--output', '-o', help='Save results to JSON file')

    # Quick content command
    quick_parser = subparsers.add_parser('quick', help='Quickly generate content for a topic')
    quick_parser.add_argument('--topic', '-t', required=True, help='Topic to write about')
    quick_parser.add_argument('--platform', '-p', choices=['twitter', 'linkedin'], default='twitter',
                            help='Platform (default: twitter)')
    quick_parser.add_argument('--format', '-f', choices=['post', 'thread', 'article'], default='post',
                            help='Content format (default: post)')
    quick_parser.add_argument('--context', '-c', help='Additional context')
    quick_parser.add_argument('--output', '-o', help='Save results to JSON file')

    # Research only command
    research_parser = subparsers.add_parser('research', help='Run market research only')
    research_parser.add_argument('--industry', '-i', required=True, help='Industry or niche')
    research_parser.add_argument('--audience', '-a', help='Target audience')
    research_parser.add_argument('--output', '-o', help='Save results to JSON file')

    # Themes only command
    themes_parser = subparsers.add_parser('themes', help='Generate content themes')
    themes_parser.add_argument('--industry', '-i', required=True, help='Industry or niche')
    themes_parser.add_argument('--count', type=int, default=5, help='Number of themes (default: 5)')
    themes_parser.add_argument('--output', '-o', help='Save results to JSON file')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # Load environment
    load_environment()

    # Initialize orchestrator
    orchestrator = ContentOrchestrator()

    try:
        if args.command == 'full':
            results = orchestrator.full_workflow(
                industry=args.industry,
                target_audience=args.audience,
                num_themes=args.themes,
                num_topics_per_theme=args.topics,
                content_types=args.content_types
            )

            display_market_analysis(results['market_analysis'])
            display_themes(results['themes'])
            display_topics(results['topics'])
            display_content(results['sample_content'])

            if args.output:
                save_results(results, args.output)

        elif args.command == 'quick':
            content = orchestrator.quick_content(
                topic=args.topic,
                platform=args.platform,
                content_format=args.format,
                context=args.context
            )

            display_content([content])

            if args.output:
                save_results(content, args.output)

        elif args.command == 'research':
            analysis = orchestrator.research_only(
                industry=args.industry,
                target_audience=args.audience
            )

            display_market_analysis(analysis['analysis'])

            if args.output:
                save_results(analysis, args.output)

        elif args.command == 'themes':
            themes = orchestrator.themes_only(
                industry=args.industry,
                num_themes=args.count
            )

            display_themes(themes)

            if args.output:
                save_results({"themes": themes}, args.output)

        print_divider()
        print("✅ Complete!")
        print_divider()

    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
