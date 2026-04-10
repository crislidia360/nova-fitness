# NOVA Fitness — Operations Manual

## Daily SOP (~15-20 minutes)

### Morning Routine (10 min)
1. **Check metrics** — Open Instagram, TikTok, and Google Analytics. Note any spikes or drops.
2. **Engage with comments** — Reply to all comments from the last 24 hours. Keep NOVA's voice: direct, motivational, science-friendly.
3. **Post today's content** — Refer to `content/instagram-30-days.json` and `content/tiktok-30-days.json`. Post at the scheduled time.
4. **Story/Reel** — Post 1-2 Instagram stories (workout clip, poll, or tip of the day).

### Evening Check (5 min)
1. **Respond to new comments/DMs** — Keep response time under 12 hours.
2. **Track content** — Run: `python scripts/content-tracker.py add --platform instagram --title "Post Title" --status published`
3. **Note wins** — Any post that performed well? Note it for future reference.

---

## Weekly SOP (Every Sunday, ~45 min)

### Content Production (30 min)
1. **Generate next week's blog post:**
   ```bash
   python scripts/generate-blog-post.py --title "Your New Title" --keyword "target keyword" --category "Workouts"
   ```
   Edit the generated HTML to fill in the article body (1500+ words).

2. **Generate captions for the week:**
   ```bash
   python scripts/generate-captions.py --batch 7 --output content/week-captions.json
   ```
   Review and customize the generated captions.

3. **Generate AI images:** Use the prompts from `content/image-prompts.json` in Midjourney or Leonardo AI. Maintain NOVA's consistent look.

4. **Schedule posts:** Use Later, Buffer, or Meta Business Suite to schedule the week's Instagram and TikTok content.

### Analytics Review (15 min)
1. **Google Analytics:** Check weekly traffic, top pages, traffic sources.
2. **Instagram Insights:** Engagement rate, follower growth, top posts.
3. **TikTok Analytics:** Video views, profile visits, follower growth.
4. **Gumroad Dashboard:** Sales, revenue, conversion rate.
5. **Update tracker:**
   ```bash
   python scripts/content-tracker.py stats
   ```

### Weekly Tasks Checklist
- [ ] Published 1 new blog article
- [ ] Posted 7 Instagram posts
- [ ] Posted 7 TikTok videos
- [ ] Responded to all comments/DMs
- [ ] Reviewed analytics
- [ ] Updated content tracker
- [ ] Generated next week's image prompts

---

## Monthly SOP (1st of each month, ~1 hour)

1. **Content audit:** Review which posts performed best. Double down on what works.
2. **SEO check:** Search your target keywords on Google. Track ranking positions.
3. **Product review:** Check Gumroad sales data. Consider price adjustments or new products.
4. **Email newsletter:** Send monthly email with top content and product highlight.
5. **Affiliate check:** Review affiliate earnings. Apply to new programs if needed.
6. **Update sitemap:** If new blog posts were added, update `website/sitemap.xml`.

---

## Affiliate Programs — Apply Here

| Program | Commission | Apply Link | Notes |
|---------|-----------|------------|-------|
| Amazon Associates | 1-10% | https://affiliate-program.amazon.com/ | Fitness equipment, supplements, books |
| MyProtein | 8-10% | https://www.myprotein.com/affiliate-program.html | Protein, supplements, activewear |
| Gymshark | 5-10% | https://www.gymshark.com/pages/affiliate | Workout clothing, accessories |
| Alo Yoga | 7% | https://www.aloyoga.com/pages/affiliates | Premium activewear |
| Lululemon | 5-7% | https://shop.lululemon.com/story/affiliate-program | Activewear, yoga gear |
| iHerb | 5-10% | https://www.iherb.com/info/affiliates | Supplements, health foods |
| Transparent Labs | 15% | https://www.transparentlabs.com/pages/affiliates | Clean supplements |
| Bowflex | 3-7% | Apply via CJ Affiliate or ShareASale | Home gym equipment |
| Nike | 1-11% | Apply via Awin or Impact | Shoes, sportswear |
| Fitbit / Garmin | 3-8% | Apply via CJ Affiliate or ShareASale | Fitness trackers |

### How to Apply:
1. Visit the apply link above
2. Fill in your website URL, traffic info, and content description
3. Mention that you're a fitness/wellness content creator
4. Once approved, replace `[AFFILIATE_LINK]` placeholders in the HTML files with your actual affiliate links

---

## Gumroad Setup (Step-by-Step)

1. **Create account:** Go to [gumroad.com](https://gumroad.com) and sign up (free)
2. **Set up profile:**
   - Display name: NOVA Fitness
   - Bio: "AI-powered virtual fitness coach. Train smart. Live bold."
   - Profile image: Use NOVA avatar
3. **Add Product 1 — The 30-Day Glow Up:**
   - Click "New Product"
   - Name: The 30-Day Glow Up
   - Price: $12.99
   - Description: Copy from `website/product.html`
   - Upload: `products/30-day-glow-up.pdf`
   - Cover image: Generate with NOVA branding
   - Enable: "Pay what you want" with $12.99 minimum (optional)
4. **Add Product 2 — Meal Prep Mastery:** Same process, $9.99
5. **Add Product 3 — Home Workout Bible:** Same process, $7.99
6. **Create Bundle:**
   - New product with all 3 PDFs
   - Price: $24.99 (saves 19%)
7. **Customize checkout:** Add your brand colors, logo
8. **Set up payouts:** Connect Stripe or PayPal
9. **Get product links:** Copy each product URL and update the `product.html` buy buttons
10. **Enable analytics:** Track views, conversion rates in Gumroad dashboard

---

## Instagram Business Account Setup

1. **Create Instagram account:** @novafitness (or similar available handle)
2. **Switch to Business Account:**
   - Settings > Account > Switch to Professional Account > Business
   - Category: Health/Beauty or Fitness
3. **Optimize profile:**
   - Name: NOVA | AI Fitness Coach
   - Bio: "Your AI-powered fitness coach\nWorkouts. Meal Plans. Results.\nFree guide below\nAI-generated virtual coach"
   - Link: Use Linktree or direct link to `free-resources.html`
   - Profile pic: NOVA avatar (consistent with all content)
4. **Connect Facebook Page** (for ads and cross-posting)
5. **Enable insights** (comes with business account)
6. **Set up auto-replies** for common DMs (optional)

---

## Launch Checklist

### Pre-Launch
- [ ] Website deployed to Netlify/Vercel
- [ ] All 10 blog articles published and proofread
- [ ] 3 PDF products uploaded to Gumroad
- [ ] Gumroad buy buttons linked correctly on website
- [ ] Product bundle created on Gumroad
- [ ] Instagram business account created and optimized
- [ ] TikTok account created
- [ ] X/Twitter account created
- [ ] Email marketing platform connected (Mailchimp/ConvertKit)
- [ ] Lead magnet (free guide) set up in email platform
- [ ] Google Analytics installed on all pages
- [ ] All [AFFILIATE_LINK] placeholders noted (replace when approved)
- [ ] All disclaimers and AI disclosures in place
- [ ] Mobile responsiveness tested
- [ ] All internal links working

### Launch Week
- [ ] Post first Instagram content (Day 1 from content calendar)
- [ ] Post first TikTok
- [ ] Publish first Twitter thread
- [ ] Share website on all platforms
- [ ] Send first email to subscribers (welcome + free guide)
- [ ] Submit sitemap to Google Search Console
- [ ] Apply to 3+ affiliate programs

### Post-Launch (Week 2+)
- [ ] Follow daily SOP
- [ ] Follow weekly SOP
- [ ] Monitor Google Search Console for indexing
- [ ] Apply for Google AdSense (when traffic qualifies)
- [ ] Start A/B testing captions and post times
- [ ] Explore paid promotion ($5-10/day on best-performing posts)
