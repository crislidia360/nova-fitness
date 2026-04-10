# NOVA Fitness — AI-Powered Virtual Fitness Coach

**Train Smart. Live Bold.**

NOVA is a fully automated fitness brand built around an AI-generated virtual coach. The platform includes a static website, digital products, social media content, and automation scripts — all designed for rapid deployment and monetization.

> **Transparency:** NOVA is explicitly declared as an AI-generated persona across all content and platforms.

---

## Quick Start

### 1. Deploy to Netlify (Free)

**Option A — Deploy via GitHub (Recommended):**

1. Create a new GitHub repository
2. Push this project:
   ```bash
   cd nova-fitness
   git init
   git add .
   git commit -m "Initial commit — NOVA Fitness launch"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/nova-fitness.git
   git push -u origin main
   ```
3. Go to [netlify.com](https://netlify.com) and sign up (free)
4. Click **"Add new site" > "Import an existing project"**
5. Connect your GitHub account and select the `nova-fitness` repo
6. Set these build settings:
   - **Base directory:** `website`
   - **Build command:** *(leave empty — it's a static site)*
   - **Publish directory:** `website`
7. Click **"Deploy site"**
8. Your site is live at `https://random-name.netlify.app`

**Option B — Drag & Drop:**

1. Go to [app.netlify.com/drop](https://app.netlify.com/drop)
2. Drag the entire `website/` folder onto the page
3. Done — your site is live instantly

### 2. Configure Custom Domain (Optional)

1. In Netlify dashboard, go to **Domain settings**
2. Click **"Add custom domain"**
3. Enter your domain (e.g., `novafitness.com`)
4. Update your domain's DNS:
   - Add a **CNAME** record pointing to `your-site.netlify.app`
   - OR use Netlify DNS (they walk you through it)
5. Enable **HTTPS** (automatic with Netlify)
6. Update all `canonical` URLs in HTML files to match your domain

### 3. Add Google Analytics

1. Create a Google Analytics 4 property at [analytics.google.com](https://analytics.google.com)
2. Get your Measurement ID (starts with `G-`)
3. Add this snippet to the `<head>` of every HTML file (before `</head>`):
   ```html
   <!-- Google Analytics -->
   <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
   <script>
     window.dataLayer = window.dataLayer || [];
     function gtag(){dataLayer.push(arguments);}
     gtag('js', new Date());
     gtag('config', 'G-XXXXXXXXXX');
   </script>
   ```
4. Replace `G-XXXXXXXXXX` with your actual Measurement ID

### 4. Add Google AdSense (When Ready)

> **Note:** AdSense requires consistent traffic. Apply after your site has 20-30 articles and at least 1,000 monthly visits.

1. Apply at [adsense.google.com](https://adsense.google.com)
2. Once approved, add the AdSense script to your `<head>`:
   ```html
   <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXX" crossorigin="anonymous"></script>
   ```
3. Place ad units in blog articles (between sections) and sidebar areas
4. Recommended placements: after the first H2, before the CTA, and in the footer area

---

## Project Structure

```
nova-fitness/
├── website/                 # Static site — deploy this folder
│   ├── index.html           # Homepage
│   ├── product.html         # Product/programs page
│   ├── about.html           # About NOVA (AI transparency)
│   ├── free-resources.html  # Lead magnet / email capture
│   ├── blog/
│   │   ├── index.html       # Blog listing page
│   │   └── *.html           # 10 SEO-optimized articles
│   ├── css/style.css        # Main stylesheet
│   ├── js/main.js           # Navigation, FAQ, popup logic
│   ├── sitemap.xml          # SEO sitemap
│   └── robots.txt           # Search engine directives
├── products/                # Digital products (PDFs)
│   ├── 30-day-glow-up.pdf
│   ├── meal-prep-mastery.pdf
│   └── home-workout-bible.pdf
├── content/                 # Social media content calendar
│   ├── instagram-30-days.json
│   ├── tiktok-30-days.json
│   ├── twitter-threads.json
│   └── image-prompts.json
├── scripts/                 # Python automation
│   ├── generate-blog-post.py
│   ├── generate-captions.py
│   └── content-tracker.py
├── docs/                    # Operations & setup guides
│   ├── OPERATIONS.md
│   ├── SETUP.md
│   └── MONETIZATION.md
├── .env.example             # Environment variable template
└── README.md                # This file
```

---

## Monetization Channels

| Channel | Platform | Status |
|---------|----------|--------|
| Digital Products | Gumroad | Ready — upload PDFs |
| Affiliate Links | Amazon, MyProtein | Placeholders in HTML |
| Display Ads | Google AdSense | Apply when traffic qualifies |
| Email Marketing | Mailchimp/ConvertKit | Forms embedded, connect account |
| Social Traffic | Instagram, TikTok, X | Content calendar ready |

---

## Tech Stack

- **Frontend:** Pure HTML/CSS/JS (no framework, no build step)
- **Hosting:** Netlify / Vercel / GitHub Pages (free tier)
- **Products:** Gumroad (handles payments, delivery, refunds)
- **Email:** Mailchimp or ConvertKit (free tier)
- **Analytics:** Google Analytics 4
- **Automation:** Python scripts for content generation

---

## Legal & Compliance

- All content declares NOVA as an AI-generated virtual persona
- Products include health/fitness disclaimers
- Affiliate links have proper FTC disclosure
- No medical or nutritional claims are made
- Cookie consent can be added via a free tool like [Osano](https://www.osano.com/) or [CookieYes](https://www.cookieyes.com/)

---

## License

This project and all its content are proprietary. All rights reserved.
