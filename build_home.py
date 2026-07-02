# -*- coding: utf-8 -*-
from build import page, ICONS

def render():
    body = f"""
<section class="hero">
  <div class="container hero__grid">
    <div>
      <div class="hero__badge"><span class="dot"></span> Свободен для новых проектов</div>
      <h1>Сайт, который приносит <span>заявки и клиентов</span>, а не просто красиво выглядит</h1>
      <p class="lead">Я — Даниил Чеботарёв, веб-разработчик. Делаю лендинги, сайты-визитки, корпоративные сайты и интернет-магазины под ключ: от идеи и дизайна до запуска и настройки заявок.</p>
      <div class="hero__cta">
        <a href="contacts.html" class="btn btn-primary btn-lg">Обсудить проект {ICONS['arrow']}</a>
        <a href="portfolio.html" class="btn btn-outline btn-lg">Смотреть портфолио</a>
      </div>
      <div class="hero__meta">
        <div>{ICONS['check']} Работаю по договору</div>
        <div>{ICONS['check']} Сроки фиксируем заранее</div>
        <div>{ICONS['check']} Поддержка после запуска</div>
      </div>
    </div>
    <div class="hero__art">
      <img src="assets/img/hero-illustration.png" alt="Разработка сайтов под ключ" loading="eager">
    </div>
  </div>
</section>

<section class="section--dark">
  <div class="container">
    <div class="stats">
      <div class="stats__item"><span class="stats__num">2+</span><span class="stats__label">лет в разработке</span></div>
      <div class="stats__item"><span class="stats__num">10+</span><span class="stats__label">реализованных проектов</span></div>
      <div class="stats__item"><span class="stats__num">100%</span><span class="stats__label">адаптивная вёрстка</span></div>
      <div class="stats__item"><span class="stats__num">14</span><span class="stats__label">дней средний срок лендинга</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Кому подойдёт</div>
      <h2>Сайт нужен, если вы...</h2>
      <p class="lead">Разберём частые ситуации, с которыми ко мне приходят клиенты</p>
    </div>
    <div class="grid grid-3">
      <div class="card">
        <div class="card__icon">{ICONS['briefcase']}</div>
        <h3>Начинаете бизнес или услугу</h3>
        <p>Нужен сайт-визитка или лендинг, чтобы клиенты находили вас в интернете и доверяли с первого экрана.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['target']}</div>
        <h3>Хотите больше заявок с рекламы</h3>
        <p>Запускаете рекламу в Яндекс.Директ или соцсетях, но старый сайт не конвертирует посетителей в клиентов.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['refresh']}</div>
        <h3>Сайт устарел и не работает на вас</h3>
        <p>Дизайн 2015 года, сайт не открывается с телефона, или вы просто хотите обновить всё с нуля.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Услуги</div>
      <h2>Какой сайт вам нужен?</h2>
      <p class="lead">Делаю проекты любой сложности — от простого лендинга до интернет-магазина с личным кабинетом</p>
    </div>
    <div class="grid grid-4">
      <div class="card">
        <div class="card__icon">{ICONS['layout']}</div>
        <h3>Лендинг</h3>
        <p>Одностраничный сайт под рекламу и быстрый запуск продаж.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['monitor']}</div>
        <h3>Сайт-визитка</h3>
        <p>Компактное представление вас или компании в сети.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['layers']}</div>
        <h3>Корпоративный сайт</h3>
        <p>Многостраничный сайт с каталогом услуг, командой и блогом.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['cart']}</div>
        <h3>Интернет-магазин</h3>
        <p>Каталог, корзина, оплата и личный кабинет клиента.</p>
      </div>
    </div>
    <div class="text-center" style="margin-top:40px;">
      <a href="services.html" class="btn btn-outline">Подробнее об услугах {ICONS['arrow']}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Портфолио</div>
      <h2>Последние проекты</h2>
      <p class="lead">Реальные сайты, которые я разработал от идеи до запуска</p>
    </div>
    <div class="grid grid-2">
      <div class="portfolio-card">
        <div class="portfolio-card__img">
          <span class="portfolio-card__tag">Full-stack: сайт + CRM</span>
          <img src="assets/portfolio/cover-autoservice.jpg" alt="Сайт и CRM для сети автосервисов" loading="lazy">
        </div>
        <div class="portfolio-card__body">
          <h3>Сеть автосервисов: сайт + CRM для менеджеров</h3>
          <p class="muted">Публичный сайт с онлайн-записью и личным кабинетом клиента + отдельная CRM-панель с Kanban-доской лидов для менеджеров.</p>
          <div class="portfolio-card__stack">
            <span class="chip">React + TypeScript</span>
            <span class="chip">Node.js / Express</span>
            <span class="chip">PostgreSQL</span>
            <span class="chip">JWT-авторизация</span>
          </div>
          <div class="portfolio-card__meta">
            <span class="muted" style="font-size:13.5px;">Учебный проект для портфолио</span>
            <a href="portfolio.html">Подробнее {ICONS['arrow']}</a>
          </div>
        </div>
      </div>
      <div class="portfolio-card">
        <div class="portfolio-card__img">
          <span class="portfolio-card__tag">Коммерческий проект</span>
          <img src="assets/portfolio/cover-keratin.jpg" alt="Сайт-визитка мастера по реконструкции волос" loading="lazy">
        </div>
        <div class="portfolio-card__body">
          <h3>KeratinEclat — сайт-визитка бьюти-мастера</h3>
          <p class="muted">Лендинг для мастера по реконструкции волос: калькулятор стоимости услуги, слайдер «до/после», онлайн-запись и интеграция с Яндекс.Картами.</p>
          <div class="portfolio-card__stack">
            <span class="chip">HTML5 / CSS3</span>
            <span class="chip">JavaScript</span>
            <span class="chip">Онлайн-запись Dikidi</span>
          </div>
          <div class="portfolio-card__meta">
            <span class="muted" style="font-size:13.5px;">Используется реальным клиентом</span>
            <a href="portfolio.html">Подробнее {ICONS['arrow']}</a>
          </div>
        </div>
      </div>
    </div>
    <div class="text-center" style="margin-top:40px;">
      <a href="portfolio.html" class="btn btn-primary">Все проекты {ICONS['arrow']}</a>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Процесс</div>
      <h2>Как проходит работа над сайтом</h2>
      <p class="lead">Прозрачный процесс без сюрпризов — вы всегда знаете, что происходит с проектом</p>
    </div>
    <div class="steps">
      <div class="step">
        <div class="step__num">1</div>
        <div><h3>Бриф и цели</h3><p>Обсуждаем задачу, целевую аудиторию и то, что должен делать сайт — привлекать заявки, продавать или представлять компанию.</p></div>
      </div>
      <div class="step">
        <div class="step__num">2</div>
        <div><h3>Прототип и дизайн</h3><p>Собираю структуру страниц и делаю дизайн-макет, согласовываем внешний вид до начала вёрстки.</p></div>
      </div>
      <div class="step">
        <div class="step__num">3</div>
        <div><h3>Вёрстка и разработка</h3><p>Собираю сайт: адаптивная вёрстка под все устройства, форма заявок, нужный функционал и интеграции.</p></div>
      </div>
      <div class="step">
        <div class="step__num">4</div>
        <div><h3>Тестирование и запуск</h3><p>Проверяю сайт на разных устройствах и браузерах, размещаю на хостинге, настраиваю домен.</p></div>
      </div>
      <div class="step">
        <div class="step__num">5</div>
        <div><h3>Поддержка</h3><p>Остаюсь на связи после запуска: правки, доработки и консультации по продвижению.</p></div>
      </div>
    </div>
    <div class="text-center" style="margin-top:36px;">
      <a href="process.html" class="btn btn-outline">Подробнее о процессе {ICONS['arrow']}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <div>
        <h2>Готовы обсудить свой проект?</h2>
        <p>Напишите мне в Telegram или оставьте заявку на сайте — отвечаю в течение дня.</p>
      </div>
      <a href="contacts.html" class="btn btn-white btn-lg">Оставить заявку {ICONS['arrow']}</a>
    </div>
  </div>
</section>
"""
    return page(
        title="Даниил Чеботарёв — разработка сайтов под ключ | Веб-разработчик",
        description="Разработка лендингов, сайтов-визиток, корпоративных сайтов и интернет-магазинов под ключ. Веб-разработчик Даниил Чеботарёв — качественно, быстро и по адекватным ценам.",
        active="index.html",
        body=body,
    )
