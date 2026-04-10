# NOVA Fitness — Setup Guide

## Prerequisites

- A computer with internet access
- A GitHub account (free) — [github.com](https://github.com)
- Python 3.8+ installed (for automation scripts)
- An email address for business accounts

---

## 1. Website Deployment

### Option A: Netlify (Recommended)

1. Push the project to GitHub:
   ```bash
   cd nova-fitness
   git init
   git add .
   git commit -m "Initial NOVA Fitness launch"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/nova-fitness.git
   git push -u origin main
   ```

2. Deploy on Netlify:
   - Go to [netlify.com](https://netlify.com) and sign up with GitHub
   - Click **"Add new site" > "Import an existing project"**
   - Select your `nova-fitness` repository
   - **Base directory:** `website`
   - **Build command:** (leave empty)
   - **Publish directory:** `website`
   - Click **"Deploy site"**

3. Your site is live at `https://[random-name].netlify.app`

### Option B: Vercel

1. Go to [vercel.com](https://vercel.com) and sign up with GitHub
2. Import your repository
3. Set root directory to `website`
4. Deploy

### Option C: GitHub Pages

1. Go to your repo Settings > Pages
2. Set source to `main` branch, folder `/website`
3. Save — site deploys to `https://username.github.io/nova-fitness`

### Custom Domain

1. Buy a domain (recommended: Namecheap, Cloudflare, Google Domains)
2. In Netlify: Domain settings > Add custom domain
3. Follow DNS setup instructions (typically add a CNAME record)
4. HTTPS is automatic on Netlify
5. Update `canonical` URLs in all HTML files to match your domain

---

## 2. Email Marketing Setup

### Option A: Mailchimp (Free up to 500 contacts)

1. Sign up at [mailchimp.com](https://mailchimp.com)
2. Create an audience (list)
3. Create a signup form
4. Get the embed code:
   - Audience > Signup forms > Embedded forms
   - Copy the form action URL
5. Replace the form `action="#"` in these files:
   - `website/index.html` (newsletter section)
   - `website/free-resources.html` (lead magnet form)
   - `website/blog/index.html` (newsletter section)
6. Set up a welcome email automation:
   - Trigger: New subscriber
   - Email 1: Welcome + free guide PDF attachment
   - Email 2 (3 days later): Top blog articles
   - Email 3 (7 days later): Product showcase

### Option B: ConvertKit (Free up to 1,000 contacts)

1. Sign up at [convertkit.com](https://convertkit.com)
2. Create a form for the lead magnet
3. Get the embed code and replace form actions in HTML files
4. Set up automation sequence similar to Mailchimp

---

## 3. Gumroad Product Setup

See `OPERATIONS.md` for detailed Gumroad step-by-step instructions.

Quick summary:
1. Create account at [gumroad.com](https://gumroad.com)
2. Upload each PDF from `products/` folder
3. Set prices: $12.99, $9.99, $7.99
4. Create bundle at $24.99
5. Copy product URLs
6. Update buy buttons in `website/product.html`

---

## 4. Google Analytics

1. Go to [analytics.google.com](https://analytics.google.com)
2. Create a property for your domain
3. Get Measurement ID (G-XXXXXXXXXX)
4. Add tracking code to `<head>` of every HTML file:
   ```html
   <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
   <script>
     window.dataLayer = window.dataLayer || [];
     function gtag(){dataLayer.push(arguments);}
     gtag('js', new Date());
     gtag('config', 'G-XXXXXXXXXX');
   </script>
   ```

---

## 5. Google Search Console

1. Go to [search.google.com/search-console](https://search.google.com/search-console)
2. Add your property (URL prefix method)
3. Verify ownership (Netlify: DNS verification or HTML file)
4. Submit your sitemap: `https://yourdomain.com/sitemap.xml`
5. Monitor indexing status over the next few weeks

---

## 6. Social Media Accounts

### Instagram
1. Create account with a fitness-related handle
2. Switch to Business Account (Settings > Account > Professional)
3. Optimize bio with NOVA branding
4. Add link to website or Linktree

### TikTok
1. Create account
2. Switch to Business Account
3. Add website link in bio

### X (Twitter)
1. Create account
2. Set up profile with NOVA branding
3. Pin a thread introducing NOVA

---

## 7. Python Scripts Setup

```bash
# Install dependencies
pip install fpdf2

# Test the scripts
python scripts/generate-blog-post.py --title "Test Post" --keyword "test" --category "Workouts"
python scripts/generate-captions.py --batch 7
python scripts/content-tracker.py stats
```

---

## 8. Affiliate Links

Once approved by affiliate programs (see OPERATIONS.md for list):

1. Search all HTML files for `[AFFILIATE_LINK]`:
   ```bash
   grep -r "AFFILIATE_LINK" website/
   ```
2. Replace each placeholder with your actual affiliate URL
3. Ensure each affiliate link has `rel="nofollow sponsored"` attribute

---

## Quick Reference

| Service | URL | Purpose |
|---------|-----|---------|
| Netlify | netlify.com | Website hosting |
| Gumroad | gumroad.com | Product sales |
| Mailchimp | mailchimp.com | Email marketing |
| Google Analytics | analytics.google.com | Traffic tracking |
| Search Console | search.google.com/search-console | SEO monitoring |
| Midjourney | midjourney.com | AI image generation |
| Leonardo AI | leonardo.ai | AI image generation (free tier) |
| Canva | canva.com | Quick graphics and stories |
| Later | later.com | Social media scheduling |
