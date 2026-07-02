# -*- coding: utf-8 -*-
from build import page, ICONS

def render():
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="page-hero__crumbs"><a href="index.html">Главная</a> / Обо мне</div>
    <h1>Обо мне</h1>
    <p class="lead">Разработчик, который отвечает за результат сайта, а не только за красивую картинку.</p>
  </div>
</section>

<section class="section">
  <div class="container hero__grid" style="align-items:center;">
    <div>
      <div class="eyebrow">Знакомство</div>
      <h2>Привет, я Даниил Чеботарёв</h2>
      <p class="lead" style="margin:20px 0 20px;">
        Занимаюсь веб-разработкой: делаю лендинги, сайты-визитки, корпоративные сайты и интернет-магазины под ключ —
        от первого наброска структуры до запуска на хостинге и передачи готового проекта.
      </p>
      <p style="color:var(--ink-700); margin-bottom:16px;">
        Для меня сайт — это не просто набор красивых страниц, а инструмент, который должен решать конкретную задачу бизнеса:
        привлекать заявки, продавать, укреплять доверие к компании. Поэтому перед тем как сесть за макет, я всегда разбираюсь,
        кто ваша аудитория и что должно происходить на сайте, чтобы посетитель стал клиентом.
      </p>
      <p style="color:var(--ink-700); margin-bottom:30px;">
        Работаю самостоятельно, без посредников — поэтому вы всегда общаетесь напрямую со мной, а не с менеджером,
        который передаёт задачу в другой отдел. Это ускоряет разработку и исключает испорченный телефон.
      </p>
      <div class="tag-list">
        <span class="tag">Frontend-разработка</span>
        <span class="tag">Backend / API</span>
        <span class="tag">Адаптивная вёрстка</span>
        <span class="tag">UI/UX дизайн</span>
        <span class="tag">SEO-оптимизация</span>
        <span class="tag">Базы данных</span>
      </div>
    </div>
    <div class="hero__art">
      <img src="assets/img/about-illustration.png" alt="Даниил Чеботарёв — веб-разработчик за работой" loading="lazy">
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Подход к работе</div>
      <h2>Почему со мной удобно работать</h2>
    </div>
    <div class="grid grid-3">
      <div class="card">
        <div class="card__icon">{ICONS['chat']}</div>
        <h3>Прямое общение</h3>
        <p>Никаких менеджеров-посредников. Все вопросы решаются напрямую со мной — быстро и без искажений.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['target']}</div>
        <h3>Фокус на результат</h3>
        <p>Разбираюсь в задаче бизнеса перед разработкой, чтобы сайт реально помогал получать клиентов.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['clock']}</div>
        <h3>Соблюдение сроков</h3>
        <p>Сроки фиксируем до старта работы и придерживаемся их, отчитываясь на каждом этапе.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['code']}</div>
        <h3>Чистый код</h3>
        <p>Пишу аккуратный, поддерживаемый код, который легко дорабатывать в будущем — вам не придётся всё переписывать.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['shield']}</div>
        <h3>Работаю по договору</h3>
        <p>Официально фиксируем условия сотрудничества, сроки и стоимость — это защищает обе стороны.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['refresh']}</div>
        <h3>Поддержка после запуска</h3>
        <p>Не исчезаю после сдачи проекта — помогаю с правками, доработками и вопросами по хостингу.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Стек технологий</div>
      <h2>С чем я работаю</h2>
      <p class="lead">Использую современные и надёжные инструменты в зависимости от задачи</p>
    </div>
    <div class="grid grid-4">
      <div class="card">
        <div class="card__icon">{ICONS['monitor']}</div>
        <h3>Frontend</h3>
        <p>HTML5, CSS3, JavaScript, React, TypeScript, Tailwind CSS</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['server']}</div>
        <h3>Backend</h3>
        <p>Node.js, Express, REST API, JWT-авторизация</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['layers']}</div>
        <h3>Базы данных</h3>
        <p>PostgreSQL, MySQL, проектирование структуры данных</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['search']}</div>
        <h3>SEO и аналитика</h3>
        <p>Базовая SEO-оптимизация, Яндекс.Метрика, Google Analytics</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Путь</div>
      <h2>Как я пришёл в разработку</h2>
    </div>
    <div style="max-width:720px; margin:0 auto;">
      <div class="timeline">
        <div class="timeline-item">
          <time>Начало пути</time>
          <h3>Первое знакомство с разработкой</h3>
          <p>Начал изучать HTML, CSS и JavaScript, собирал первые статичные сайты и вёрстки макетов.</p>
        </div>
        <div class="timeline-item">
          <time>Развитие</time>
          <h3>Изучение React и backend-разработки</h3>
          <p>Освоил React, TypeScript, Node.js и работу с базами данных — стал делать полноценные full-stack проекты.</p>
        </div>
        <div class="timeline-item">
          <time>Первые заказы</time>
          <h3>Коммерческие проекты для реальных клиентов</h3>
          <p>Разработал сайт-визитку для бьюти-мастера и учебный full-stack проект «сайт + CRM» для сети автосервисов.</p>
        </div>
        <div class="timeline-item">
          <time>Сегодня</time>
          <h3>Работаю с новыми клиентами</h3>
          <p>Продолжаю развиваться, беру в работу лендинги, сайты-визитки, корпоративные сайты и интернет-магазины.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <div>
        <h2>Обсудим ваш проект?</h2>
        <p>Расскажите, какой сайт вам нужен — отвечу и предложу решение в течение дня.</p>
      </div>
      <a href="contacts.html" class="btn btn-white btn-lg">Написать мне {ICONS['arrow']}</a>
    </div>
  </div>
</section>
"""
    return page(
        title="Обо мне — Даниил Чеботарёв | Веб-разработчик",
        description="Даниил Чеботарёв — веб-разработчик. Делаю сайты, которые решают задачи бизнеса: от идеи и дизайна до запуска и поддержки.",
        active="about.html",
        body=body,
    )
