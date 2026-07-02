# -*- coding: utf-8 -*-
"""
Генератор статического сайта: Даниил Чеботарёв — веб-разработчик.
Запуск: python3 build.py  (собирает *.html в папке site/)
"""
import os

SITE_URL = "https://danilchebotarev.ru"  # заменить на реальный домен после покупки
PHONE_DISPLAY = ""  # телефон не используется по требованию — только Telegram
TG_USERNAME = "danidmit"  # ваш юзернейм Telegram для ссылок на сайте

PAGES = []  # заполняется ниже (path, title) для навигации/сайтмапа

ICONS = {
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>',
    "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>',
    "tg": '<svg viewBox="0 0 240 240" fill="currentColor"><path d="M120 0C53.7 0 0 53.7 0 120s53.7 120 120 120 120-53.7 120-120S186.3 0 120 0zm55.6 82.1-19.4 91.5c-1.5 6.6-5.3 8.2-10.7 5.1l-29.6-21.8-14.3 13.8c-1.6 1.6-2.9 2.9-6 2.9l2.1-30.3 55.2-49.9c2.4-2.1-.5-3.3-3.7-1.2L92.3 138.4l-29.2-9.1c-6.3-2-6.4-6.3 1.4-9.3l114.3-44.1c5.3-1.9 9.9 1.3 8.3 9.1z"/></svg>',
    "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>',
    "layout": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"></rect><line x1="3" y1="9" x2="21" y2="9"></line><line x1="9" y1="21" x2="9" y2="9"></line></svg>',
    "cart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="21" r="1"></circle><circle cx="20" cy="21" r="1"></circle><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path></svg>',
    "gauge": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16z"></path><path d="M12 12l4-4"></path><path d="M12 12v0"></path></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16v16H4z" opacity="0"></path><path d="M22 6l-10 7L2 6"></path><rect x="2" y="4" width="20" height="16" rx="2"></rect></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>',
    "map": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>',
    "refresh": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><polyline points="1 20 1 14 7 14"></polyline><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"></path></svg>',
    "tool": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.77z"></path></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>',
    "briefcase": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2"></rect><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path></svg>',
    "monitor": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>',
    "smartphone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2"></rect><line x1="12" y1="18" x2="12.01" y2="18"></line></svg>',
    "server": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="8" rx="2"></rect><rect x="2" y="14" width="20" height="8" rx="2"></rect><line x1="6" y1="6" x2="6.01" y2="6"></line><line x1="6" y1="18" x2="6.01" y2="18"></line></svg>',
    "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>',
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path></svg>',
    "target": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle></svg>',
    "layers": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>',
    "rocket": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"></path><path d="M12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"></path><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"></path><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"></path></svg>',
    "file": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg>',
}

NAV_ITEMS = [
    ("index.html", "Главная"),
    ("about.html", "Обо мне"),
    ("services.html", "Услуги"),
    ("portfolio.html", "Портфолио"),
    ("pricing.html", "Цены"),
    ("process.html", "Как я работаю"),
    ("faq.html", "FAQ"),
    ("contacts.html", "Контакты"),
]

def header(active):
    links = ""
    for href, label in NAV_ITEMS:
        cls = " class=\"active\"" if href == active else ""
        links += f'<a href="{href}"{cls}>{label}</a>\n'
    mobile_links = ""
    for href, label in NAV_ITEMS:
        mobile_links += f'<a href="{href}">{label}</a>\n'
    return f"""
<header class="header">
  <div class="header__inner">
    <a href="index.html" class="brand">
      <span class="brand__mark">ДЧ</span>
      <span class="brand__text">Даниил Чеботарёв<small>Веб-разработчик</small></span>
    </a>
    <nav class="nav">{links}</nav>
    <div class="header__actions">
      <a href="contacts.html" class="btn btn-primary">Обсудить проект</a>
      <button class="burger" id="burgerBtn" aria-label="Меню">{ICONS['menu']}</button>
    </div>
  </div>
</header>
<div class="mobile-nav" id="mobileNav">
  <div class="mobile-nav__top">
    <a href="index.html" class="brand"><span class="brand__mark">ДЧ</span><span class="brand__text">Даниил Чеботарёв</span></a>
    <button class="burger" id="closeMobileNav" aria-label="Закрыть">{ICONS['close']}</button>
  </div>
  {mobile_links}
  <a href="contacts.html" class="btn btn-primary btn-lg">Обсудить проект</a>
</div>
"""

def footer():
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer__grid">
      <div>
        <a href="index.html" class="brand"><span class="brand__mark">ДЧ</span><span class="brand__text">Даниил Чеботарёв</span></a>
        <p class="muted-light">Разрабатываю сайты, которые приносят клиентов: лендинги, сайты-визитки, корпоративные сайты и интернет-магазины под ключ.</p>
        <div class="footer__socials" style="margin-top:22px;">
          <a href="https://t.me/{TG_USERNAME}" target="_blank" rel="noopener" aria-label="Telegram">{ICONS['tg']}</a>
        </div>
      </div>
      <div>
        <h4>Навигация</h4>
        <ul>
          <li><a href="about.html">Обо мне</a></li>
          <li><a href="services.html">Услуги</a></li>
          <li><a href="portfolio.html">Портфолио</a></li>
          <li><a href="process.html">Как я работаю</a></li>
        </ul>
      </div>
      <div>
        <h4>Информация</h4>
        <ul>
          <li><a href="pricing.html">Цены</a></li>
          <li><a href="faq.html">Вопросы и ответы</a></li>
          <li><a href="privacy.html">Политика конфиденциальности</a></li>
        </ul>
      </div>
      <div>
        <h4>Связаться</h4>
        <ul>
          <li><a href="https://t.me/{TG_USERNAME}" target="_blank" rel="noopener">Telegram: @{TG_USERNAME}</a></li>
          <li><a href="contacts.html">Оставить заявку</a></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      <span>&copy; 2026 Даниил Чеботарёв. Все права защищены.</span>
      <span>Разработка и дизайн сайта — собственная работа</span>
    </div>
  </div>
</footer>
<script src="assets/js/main.js"></script>
"""

def page(title, description, active, body, extra_head="", canonical=None):
    canon = canonical or f"{SITE_URL}/{active}"
    og_image = f"{SITE_URL}/assets/img/og-cover.png"
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{og_image}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="ru_RU">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32">
<link rel="icon" href="assets/img/favicon-64.png" sizes="64x64">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
{extra_head}
</head>
<body>
{header(active)}
{body}
{footer()}
</body>
</html>"""

os.makedirs("assets/js", exist_ok=True)

if __name__ == "__main__":
    import build_home, build_about, build_services, build_portfolio
    import build_pricing, build_process, build_faq, build_contacts, build_privacy

    pages = {
        "index.html": build_home.render(),
        "about.html": build_about.render(),
        "services.html": build_services.render(),
        "portfolio.html": build_portfolio.render(),
        "pricing.html": build_pricing.render(),
        "process.html": build_process.render(),
        "faq.html": build_faq.render(),
        "contacts.html": build_contacts.render(),
        "privacy.html": build_privacy.render(),
    }

    for filename, html in pages.items():
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"generated {filename}")

    # robots.txt
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")

    # sitemap.xml
    urls = "\n".join(
        f"  <url><loc>{SITE_URL}/{fn}</loc></url>" for fn in pages.keys()
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>"""
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap)

    print("Done. robots.txt and sitemap.xml generated.")
