"""
NOVA Fitness — Blog Post Generator
Generates a new SEO-optimized blog article from a template.
Usage: python generate-blog-post.py --title "Your Title" --keyword "target keyword" --category "Workouts"
"""

import argparse
import os
import re
from datetime import datetime

# Template for blog articles
ARTICLE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{seo_title} | NOVA Fitness</title>
  <meta name="description" content="{meta_description}">
  <meta name="keywords" content="{keyword}, fitness, workout, NOVA fitness, {category_lower}">
  <link rel="canonical" href="https://novafitness.com/blog/{slug}.html">
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../css/style.css">

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "{title}",
    "description": "{meta_description}",
    "author": {{
      "@type": "Organization",
      "name": "NOVA Fitness",
      "description": "AI-generated virtual fitness coach"
    }},
    "publisher": {{
      "@type": "Organization",
      "name": "NOVA Fitness"
    }},
    "datePublished": "{date_iso}",
    "dateModified": "{date_iso}"
  }}
  </script>
</head>
<body>

  <!-- Navigation -->
  <nav class="navbar">
    <div class="container">
      <a href="../index.html" class="navbar-brand">NOVA<span>.</span></a>
      <ul class="navbar-links">
        <li><a href="../index.html">Home</a></li>
        <li><a href="index.html">Blog</a></li>
        <li><a href="../product.html">Programs</a></li>
        <li><a href="../free-resources.html">Free Guide</a></li>
        <li><a href="../about.html">About</a></li>
      </ul>
      <button class="navbar-toggle" aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </nav>
  <div class="mobile-menu">
    <button class="mobile-menu-close" aria-label="Close menu">&times;</button>
    <a href="../index.html">Home</a>
    <a href="index.html">Blog</a>
    <a href="../product.html">Programs</a>
    <a href="../free-resources.html">Free Guide</a>
    <a href="../about.html">About</a>
  </div>

  <!-- Article Hero -->
  <section class="article-hero">
    <div class="container">
      <span class="section-label">{category}</span>
      <h1>{title}</h1>
      <p class="article-meta">By NOVA (AI Coach) &middot; {date_display} &middot; {read_time} min read</p>
    </div>
  </section>

  <!-- Article Content -->
  <div class="article-content">

    <div class="article-image-placeholder">
      [NOVA avatar — {image_description}]
    </div>

    <p><strong>{intro_hook}</strong></p>

    <p>{intro_paragraph}</p>

    <p><em>NOVA is an AI-generated virtual fitness coach. All content is created using artificial intelligence and is for informational purposes only.</em></p>

    <h2>{h2_1}</h2>
    <p>[Write your detailed content for this section here. Aim for 300+ words per H2 section. Include practical tips, actionable advice, and relevant examples.]</p>

    <h2>{h2_2}</h2>
    <p>[Continue with in-depth content. Include bullet points, numbered lists, and specific details that provide real value to the reader.]</p>

    <div class="article-image-placeholder">
      [NOVA avatar — demonstrating {keyword} technique in a bright home gym setting]
    </div>

    <h2>{h2_3}</h2>
    <p>[More detailed content. Reference other articles on the blog for internal linking. Include practical steps the reader can take today.]</p>

    <h2>{h2_4}</h2>
    <p>[Wrap up this section with actionable takeaways. Consider adding a FAQ-style subsection.]</p>

    <h3>Common Questions About {keyword_title}</h3>
    <p>[Add 3-4 common questions and brief answers related to the topic.]</p>

    <h2>Final Thoughts</h2>
    <p>[Concluding paragraph that summarizes key points and motivates the reader to take action. Reference the relevant product.]</p>

    <p>For more {category_lower} tips, check out our <a href="index.html">blog</a> or explore NOVA's <a href="../product.html">digital programs</a>.</p>

    <!-- Product CTA -->
    <div class="article-cta">
      <h3>Ready to Take the Next Step?</h3>
      <p>Get NOVA's complete {product_name} — a comprehensive guide with everything you need to {product_benefit}.</p>
      <a href="{product_url}" class="btn btn-primary" target="_blank" rel="noopener">Get {product_name} — {product_price}</a>
    </div>

    <!-- Affiliate Disclosure -->
    <div class="affiliate-disclosure">
      <strong>Disclaimer:</strong> NOVA is an AI-generated virtual fitness coach. This content is for informational purposes only and is not medical advice. Consult a healthcare professional before starting any exercise or nutrition program. Some links may be affiliate links — we may earn a commission at no extra cost to you.
    </div>

  </div>

  <!-- Footer -->
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <div class="footer-brand">NOVA<span>.</span></div>
          <p>Your AI-powered virtual fitness coach.</p>
          <p style="margin-top: 10px;" class="ai-badge">AI-Generated Content</p>
        </div>
        <div>
          <h4>Programs</h4>
          <ul class="footer-links">
            <li><a href="../product.html#glow-up">30-Day Glow Up</a></li>
            <li><a href="../product.html#meal-prep">Meal Prep Mastery</a></li>
            <li><a href="../product.html#workout-bible">Home Workout Bible</a></li>
          </ul>
        </div>
        <div>
          <h4>Resources</h4>
          <ul class="footer-links">
            <li><a href="index.html">Blog</a></li>
            <li><a href="../free-resources.html">Free Guide</a></li>
            <li><a href="../about.html">About NOVA</a></li>
          </ul>
        </div>
        <div>
          <h4>Connect</h4>
          <ul class="footer-links">
            <li><a href="https://instagram.com/" target="_blank" rel="noopener">Instagram</a></li>
            <li><a href="https://tiktok.com/" target="_blank" rel="noopener">TikTok</a></li>
            <li><a href="https://twitter.com/" target="_blank" rel="noopener">X / Twitter</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <p>&copy; 2026 NOVA Fitness. NOVA is an AI-generated virtual persona. | <a href="#">Privacy</a> | <a href="#">Terms</a></p>
      </div>
    </div>
  </footer>

  <script src="../js/main.js"></script>
</body>
</html>"""

# Product mapping based on category
PRODUCT_MAP = {
    "Workouts": {
        "name": "Home Workout Bible",
        "price": "$7.99",
        "url": "https://novafitness.gumroad.com/l/home-workout-bible",
        "benefit": "master bodyweight training with 50 exercises and 12 complete routines"
    },
    "Nutrition": {
        "name": "Meal Prep Mastery",
        "price": "$9.99",
        "url": "https://novafitness.gumroad.com/l/meal-prep-mastery",
        "benefit": "simplify your nutrition with 28 easy recipes and weekly grocery lists"
    },
    "Beginners": {
        "name": "The 30-Day Glow Up",
        "price": "$12.99",
        "url": "https://novafitness.gumroad.com/l/30-day-glow-up",
        "benefit": "transform your fitness in 30 days with a progressive, beginner-friendly plan"
    },
    "Mindset": {
        "name": "The 30-Day Glow Up",
        "price": "$12.99",
        "url": "https://novafitness.gumroad.com/l/30-day-glow-up",
        "benefit": "build lasting fitness habits with our comprehensive 30-day program"
    },
    "Recovery": {
        "name": "Home Workout Bible",
        "price": "$7.99",
        "url": "https://novafitness.gumroad.com/l/home-workout-bible",
        "benefit": "learn proper warm-up and cool-down protocols with 50+ exercise descriptions"
    }
}


def slugify(text):
    """Convert text to URL-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-+', '-', text)
    return text


def generate_article(title, keyword, category):
    """Generate a blog article HTML file from the template."""
    slug = slugify(title)
    now = datetime.now()
    product = PRODUCT_MAP.get(category, PRODUCT_MAP["Workouts"])

    # Generate section headings based on keyword
    keyword_title = keyword.title()
    h2_sections = [
        f"Why {keyword_title} Matters for Your Fitness Journey",
        f"How to Get Started with {keyword_title}",
        f"Step-by-Step Guide to {keyword_title}",
        f"Tips for Making {keyword_title} a Habit"
    ]

    html = ARTICLE_TEMPLATE.format(
        title=title,
        seo_title=f"{title} | NOVA Fitness",
        meta_description=f"Learn about {keyword} with NOVA, your AI fitness coach. Science-based tips, step-by-step guides, and actionable advice for women.",
        keyword=keyword,
        keyword_title=keyword_title,
        slug=slug,
        category=category,
        category_lower=category.lower(),
        date_iso=now.strftime("%Y-%m-%d"),
        date_display=now.strftime("%B %d, %Y"),
        read_time="7",
        intro_hook=f"Looking for the best {keyword} advice? You're in the right place.",
        intro_paragraph=f"Whether you're just starting out or looking to level up, this guide covers everything you need to know about {keyword}. NOVA breaks it down into simple, actionable steps you can start using today.",
        image_description=f"athletic woman in workout clothes related to {keyword}",
        h2_1=h2_sections[0],
        h2_2=h2_sections[1],
        h2_3=h2_sections[2],
        h2_4=h2_sections[3],
        product_name=product["name"],
        product_price=product["price"],
        product_url=product["url"],
        product_benefit=product["benefit"]
    )

    # Write file
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "website", "blog")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{slug}.html")

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"Article generated: {output_path}")
    print(f"  Title: {title}")
    print(f"  Keyword: {keyword}")
    print(f"  Category: {category}")
    print(f"  Slug: {slug}")
    print(f"  Product CTA: {product['name']} ({product['price']})")
    print(f"\nNote: The article contains placeholder content in [brackets].")
    print(f"Edit the file to add your full article content (aim for 1500+ words).")
    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a NOVA Fitness blog article")
    parser.add_argument("--title", required=True, help="Article title")
    parser.add_argument("--keyword", required=True, help="Target SEO keyword")
    parser.add_argument("--category", default="Workouts",
                        choices=["Workouts", "Nutrition", "Beginners", "Mindset", "Recovery"],
                        help="Content category")
    args = parser.parse_args()
    generate_article(args.title, args.keyword, args.category)
