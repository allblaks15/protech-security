"""December 2026 blog posts (keywords from the owner's keyword sheet), plus keyword tags for the
original posts. Each tag becomes an indexable page at /blog/tag/<slug> (see build_site.py)."""
import blog_posts
from blog2_a import POSTS as A
from blog2_b import POSTS as B
from blog2_c import POSTS as C
from blog2_d import POSTS as D

POSTS = A + B + C + D

OLD_TAGS = {
 "web-designers-in-kenya": ["web designers kenya", "website designers in kenya", "hire a web designer in kenya", "how to choose a web designer in kenya",
   "questions to ask a web designer before hiring kenya", "red flags when hiring web designers in kenya", "freelance vs agency web design kenya", "website design kenya prices"],
 "best-web-designers-in-kenya": ["best web designers in kenya", "top web design companies in kenya", "top 10 web designers in kenya", "best rated web designers kenya",
   "professional web designers kenya", "reliable web designers in kenya", "web designers kenya", "how to choose a web designer in kenya"],
 "website-designers-in-nairobi": ["web designers in nairobi", "best web designers in nairobi", "website design companies in nairobi", "web designers in westlands nairobi",
   "web designers in kilimani nairobi", "web designers in nairobi cbd", "website design packages nairobi", "cheap web designers in nairobi"],
 "website-design-in-nairobi": ["website design in nairobi", "web designers in nairobi", "website design companies in nairobi", "website design packages nairobi",
   "web designers in karen nairobi", "web designers in upper hill nairobi", "web design agency rates nairobi", "seo services nairobi"],
 "website-design-company-in-kenya": ["web design companies in kenya", "website design company in kenya", "web design firms in kenya", "digital agencies in kenya",
   "trusted web design company kenya", "corporate web design company kenya", "web designers kenya", "seo companies in kenya"],
 "website-design-in-kenya": ["website design in kenya", "website designers in kenya", "responsive web design kenya", "mobile friendly website design kenya",
   "how to get a website in kenya", "why my business needs a website in kenya", "website design kenya prices", "small business website packages kenya"],
 "web-developers-in-kenya": ["web developers in kenya", "website developers in kenya", "web development companies in kenya", "custom web development kenya",
   "wordpress developers in kenya", "web application development kenya", "web designers kenya", "ecommerce website design kenya"],
 "how-much-does-a-website-cost-in-kenya": ["how much does a website cost in kenya", "cost of website design in kenya", "average cost of a website in kenya",
   "cost of building a website in kenya", "website cost breakdown kenya", "website design kenya prices", "domain and hosting prices in kenya", "website design payment plans kenya"],
 "website-design-prices-in-kenya": ["website design kenya prices", "website design packages prices kenya", "website design price list kenya", "affordable website design kenya",
   "cheap website design in kenya", "website design charges in kenya", "small business website packages kenya", "how much does a website cost in kenya"],
 "ecommerce-website-developers-in-kenya": ["ecommerce website design kenya", "ecommerce website cost in kenya", "online shop design kenya", "online store developers kenya",
   "ecommerce website packages kenya", "website with mpesa integration kenya", "custom ecommerce development kenya", "web developers in kenya"],
 "e-commerce-companies-in-kenya": ["e-commerce companies in kenya", "best ecommerce platform in kenya", "online shop design kenya", "ecommerce website design kenya",
   "website like jumia cost in kenya", "website with mpesa integration kenya", "online store developers kenya", "ecommerce website cost in kenya"],
}
for _p in blog_posts.POSTS:
    _p.setdefault("tags", OLD_TAGS.get(_p["slug"], []))
