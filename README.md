# Social Media Content Writer 🚀

AI-powered content generation tool for Twitter and LinkedIn that analyzes markets, creates themes, generates topics, and writes engaging social media content.

## Features ✨

- **Market Research**: AI-driven analysis of industries, trends, and target audiences
- **Theme Generation**: Automatically creates compelling content themes based on market insights
- **Topic Creation**: Generates specific, actionable topic ideas for each theme
- **Multi-Platform Content**: Creates optimized content for Twitter and LinkedIn
- **Multiple Formats**:
  - Twitter posts (single tweets)
  - Twitter threads (multi-tweet stories)
  - LinkedIn posts (short to long-form)
  - LinkedIn articles (comprehensive thought leadership)

## Installation 📦

1. **Clone the repository**
```bash
git clone <repository-url>
cd Experiment-
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up your API key**

Create a `.env` file in the project root:
```bash
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=your_api_key_here
```

Get your API key from: https://console.anthropic.com/

## Quick Start 🏃

### Full Workflow
Run the complete workflow from market research to content generation:

```bash
python main.py full --industry "AI/ML SaaS" --audience "Software Engineers"
```

### Quick Content Generation
Generate content for a specific topic:

```bash
# Twitter post
python main.py quick --topic "The future of AI agents" --platform twitter

# LinkedIn post
python main.py quick --topic "Building better APIs" --platform linkedin

# Twitter thread
python main.py quick --topic "5 tips for code reviews" --platform twitter --format thread
```

### Market Research Only
Analyze a market without generating content:

```bash
python main.py research --industry "Cybersecurity" --audience "Small businesses"
```

### Theme Generation Only
Generate content themes for an industry:

```bash
python main.py themes --industry "E-commerce" --count 5
```

## Usage Guide 📖

### Command Line Interface

The tool provides four main commands:

#### 1. Full Workflow (`full`)
Runs the complete content creation pipeline.

```bash
python main.py full [options]
```

**Options:**
- `--industry, -i`: Industry or niche (required)
- `--audience, -a`: Target audience (optional)
- `--themes`: Number of themes to generate (default: 3)
- `--topics`: Number of topics per theme (default: 5)
- `--content-types`: Types of content to generate (default: twitter_post, linkedin_post)
- `--output, -o`: Save results to JSON file (optional)

**Example:**
```bash
python main.py full \
  --industry "DevTools for Python developers" \
  --audience "Backend engineers" \
  --themes 3 \
  --topics 5 \
  --content-types twitter_post twitter_thread linkedin_post \
  --output results.json
```

#### 2. Quick Content (`quick`)
Quickly generate content for a specific topic.

```bash
python main.py quick [options]
```

**Options:**
- `--topic, -t`: Topic to write about (required)
- `--platform, -p`: Platform - twitter or linkedin (default: twitter)
- `--format, -f`: Content format - post, thread, or article (default: post)
- `--context, -c`: Additional context (optional)
- `--output, -o`: Save results to JSON file (optional)

**Examples:**
```bash
# Twitter post
python main.py quick -t "Why TypeScript is worth learning" -p twitter

# Twitter thread
python main.py quick -t "10 Python tips" -p twitter -f thread

# LinkedIn article
python main.py quick -t "The future of cloud computing" -p linkedin -f article
```

#### 3. Research (`research`)
Perform market research and analysis.

```bash
python main.py research --industry "FinTech" --audience "Millennials"
```

**Options:**
- `--industry, -i`: Industry or niche (required)
- `--audience, -a`: Target audience (optional)
- `--output, -o`: Save results to JSON file (optional)

#### 4. Themes (`themes`)
Generate content themes for an industry.

```bash
python main.py themes --industry "SaaS for education" --count 5
```

**Options:**
- `--industry, -i`: Industry or niche (required)
- `--count`: Number of themes (default: 5)
- `--output, -o`: Save results to JSON file (optional)

### Python API

You can also use the tool programmatically:

```python
from src.orchestrator import ContentOrchestrator
from src.content_writer import ContentWriter

# Initialize
orchestrator = ContentOrchestrator()

# Full workflow
results = orchestrator.full_workflow(
    industry="AI/ML SaaS",
    target_audience="Data Scientists",
    num_themes=3,
    num_topics_per_theme=5,
    content_types=["twitter_post", "linkedin_post"]
)

# Quick content generation
content = orchestrator.quick_content(
    topic="Best practices for API design",
    platform="linkedin",
    content_format="post"
)

# Direct content writer usage
writer = ContentWriter()
tweet = writer.write_twitter_post(
    topic="The power of small improvements",
    style="inspirational"
)
```

## Project Structure 📁

```
Experiment-/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── market_research.py    # Market analysis and trend identification
│   ├── theme_generator.py    # Content theme and topic generation
│   ├── content_writer.py     # Platform-specific content writing
│   └── orchestrator.py       # Main workflow coordinator
├── examples/
│   └── example_usage.py      # Usage examples
├── main.py                   # CLI interface
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variable template
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## How It Works 🔧

The tool follows a structured workflow:

1. **Market Research** 🔍
   - Analyzes the specified industry and target audience
   - Identifies current trends, challenges, and opportunities
   - Provides insights on effective messaging

2. **Theme Generation** 🎨
   - Creates overarching content themes based on market insights
   - Each theme includes a title, description, and relevance explanation
   - Themes are designed to resonate with the target audience

3. **Topic Creation** 📝
   - Generates specific, actionable topics for each theme
   - Topics are tailored for social media engagement
   - Provides variety and depth within each theme

4. **Content Writing** ✍️
   - Creates platform-optimized content (Twitter/LinkedIn)
   - Follows best practices for each platform
   - Maintains consistent voice and messaging
   - Includes relevant hashtags and CTAs

## Content Types 📱

### Twitter
- **Single Posts**: Concise, engaging tweets (up to 280 characters)
- **Threads**: Multi-tweet narratives with logical flow

### LinkedIn
- **Posts**: Professional posts (150-500 words)
- **Articles**: Long-form thought leadership content (800-1200 words)

## Examples 💡

Check out `examples/example_usage.py` for detailed code examples including:
- Full workflow execution
- Quick Twitter post generation
- Quick LinkedIn post generation
- Twitter thread creation
- Market research analysis
- Theme generation

Run an example:
```bash
python examples/example_usage.py
```

## Output Formats 💾

Save results to JSON for later use:

```bash
python main.py full --industry "SaaS" --output results.json
```

The JSON output includes:
- Market analysis
- Generated themes
- Topic ideas
- Sample content
- Metadata (character counts, word counts, etc.)

## Best Practices 🎯

1. **Be Specific**: Provide detailed industry and audience information for better results
2. **Iterate**: Use the research and theme commands to refine your content strategy
3. **Customize**: Edit the generated content to match your brand voice
4. **Test**: Generate multiple variations and A/B test what works
5. **Save Results**: Use `--output` to save results for future reference

## Tips for Better Content 💡

- **Target Audience**: Always specify your target audience for more relevant content
- **Context**: Provide additional context when using quick content generation
- **Themes First**: Run the themes command to explore different angles before committing to a full workflow
- **Iterate**: Generate multiple versions and pick the best one
- **Brand Voice**: Use the content as a starting point and adjust to match your brand

## Troubleshooting 🔧

### API Key Issues
```
Error: ANTHROPIC_API_KEY not found
```
**Solution**: Make sure you've created a `.env` file with your API key or exported it as an environment variable.

### Import Errors
```
ModuleNotFoundError: No module named 'anthropic'
```
**Solution**: Install dependencies with `pip install -r requirements.txt`

### Rate Limits
If you hit API rate limits, the tool will show an error. Wait a few moments and try again.

## Requirements 📋

- Python 3.7+
- Anthropic API key
- Dependencies listed in `requirements.txt`

## License 📄

This project is open source and available under the MIT License.

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

## Support 💬

For issues, questions, or suggestions, please open an issue on GitHub.

## Roadmap 🗺️

Future enhancements planned:
- [ ] Support for more social media platforms (Instagram, Facebook)
- [ ] Content calendar planning
- [ ] Image generation for posts
- [ ] Analytics integration
- [ ] Content performance tracking
- [ ] Multi-language support
- [ ] Custom templates and styles
- [ ] Batch content generation
- [ ] Integration with social media APIs for direct posting

## Acknowledgments 🙏

Built with:
- [Anthropic Claude](https://www.anthropic.com/) - AI-powered content generation
- Python - Core programming language

---

Made with ❤️ for content creators and marketers
