# -*- coding: utf-8 -*-
from build import page, ICONS

def render():
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="page-hero__crumbs"><a href="index.html">Главная</a> / Портфолио</div>
    <h1>Портфолио</h1>
    <p class="lead">Реальные проекты, которые я разработал самостоятельно — от структуры и дизайна до кода и запуска.</p>
  </div>
</section>

<section class="section">
  <div class="container">

    <div class="portfolio-card portfolio-card--split" style="margin-bottom:40px;">
      <div class="grid grid-2" style="gap:0;">
        <div class="portfolio-card__img">
          <span class="portfolio-card__tag">Full-stack: сайт + CRM</span>
          <img src="assets/portfolio/cover-autoservice.jpg" alt="Сайт и CRM для сети автосервисов" loading="lazy">
        </div>
        <div class="portfolio-card__body" style="padding:36px;">
          <h3 style="font-size:26px;">Сеть автосервисов: сайт + CRM для менеджеров</h3>
          <p class="muted" style="margin:14px 0 18px;">
            Полноценное full-stack приложение из двух частей: публичный сайт для клиентов с онлайн-записью
            и отдельная CRM-панель для менеджеров с Kanban-доской лидов, задачами и разграничением прав доступа.
          </p>
          <ul style="margin:0 0 20px; padding-left:20px; color:var(--ink-700); font-size:14.5px; line-height:1.8;">
            <li>Главная страница, каталог услуг с ценами, адреса точек обслуживания</li>
            <li>Форма онлайн-записи и личный кабинет клиента с историей записей</li>
            <li>CRM: авторизация по JWT, Kanban-доска лидов (5 статусов), карточки с комментариями</li>
            <li>Управление задачами с дедлайнами и подсветкой просроченных</li>
            <li>Роли пользователей: администратор и менеджер</li>
          </ul>
          <div class="portfolio-card__stack">
            <span class="chip">React 19 + TypeScript</span>
            <span class="chip">Tailwind CSS</span>
            <span class="chip">Node.js + Express</span>
            <span class="chip">PostgreSQL</span>
            <span class="chip">JWT + bcrypt</span>
          </div>
          <div class="portfolio-card__meta">
            <span class="muted" style="font-size:13.5px;">Учебный проект для портфолио</span>
            <a href="https://autoservice-pi.vercel.app/" target="_blank" rel="noopener">Смотреть демо {ICONS['arrow']}</a>
          </div>
        </div>
      </div>
    </div>

    <div class="portfolio-card portfolio-card--split" style="margin-bottom:40px;">
      <div class="grid grid-2" style="gap:0;">
        <div class="portfolio-card__img">
          <span class="portfolio-card__tag">Коммерческий проект</span>
          <img src="assets/portfolio/cover-keratin.jpg" alt="Сайт-визитка мастера по реконструкции волос" loading="lazy">
        </div>
        <div class="portfolio-body portfolio-card__body" style="padding:36px;">
          <h3 style="font-size:26px;">KeratinEclat — сайт-визитка бьюти-мастера</h3>
          <p class="muted" style="margin:14px 0 18px;">
            Коммерческий лендинг для мастера по реконструкции волос из Воронежа. Презентует услуги,
            считает стоимость процедуры и принимает онлайн-записи. Сейчас используется реальным клиентом.
          </p>
          <ul style="margin:0 0 20px; padding-left:20px; color:var(--ink-700); font-size:14.5px; line-height:1.8;">
            <li>Современный адаптивный дизайн под все устройства</li>
            <li>Интерактивный калькулятор стоимости процедуры</li>
            <li>Слайдер «до / после» и блок отзывов клиентов</li>
            <li>Онлайн-запись через сервис Dikidi</li>
            <li>Интеграция с Яндекс.Картами и разделом обучающих курсов</li>
          </ul>
          <div class="portfolio-card__stack">
            <span class="chip">HTML5</span>
            <span class="chip">CSS3 (Grid/Flexbox)</span>
            <span class="chip">JavaScript</span>
            <span class="chip">Dikidi</span>
            <span class="chip">Яндекс.Карты</span>
          </div>
          <div class="portfolio-card__meta">
            <span class="muted" style="font-size:13.5px;">✅ Используется реальным клиентом</span>
            <a href="https://keratineclat.netlify.app/" target="_blank" rel="noopener">Смотреть сайт {ICONS['arrow']}</a>
          </div>
        </div>
      </div>
    </div>

    <div class="portfolio-card" style="opacity:0.8;">
      <div class="portfolio-card__body" style="padding:40px; text-align:center;">
        <div class="card__icon" style="margin:0 auto 16px;">{ICONS['tool']}</div>
        <h3>Новый проект в разработке</h3>
        <p class="muted" style="max-width:480px; margin:10px auto 0;">Сейчас работаю над ещё одним проектом — скоро добавлю его в портфолио. Если хотите стать следующим кейсом — пишите, обсудим задачу.</p>
      </div>
    </div>

  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="cta-band">
      <div>
        <h2>Хотите такой же результат?</h2>
        <p>Расскажите про свой проект — обсудим задачу и предложу решение.</p>
      </div>
      <a href="contacts.html" class="btn btn-white btn-lg">Обсудить проект {ICONS['arrow']}</a>
    </div>
  </div>
</section>
"""
    return page(
        title="Портфолио — примеры реализованных сайтов | Даниил Чеботарёв",
        description="Портфолио веб-разработчика Даниила Чеботарёва: сайт и CRM для сети автосервисов, сайт-визитка бьюти-мастера и другие проекты.",
        active="portfolio.html",
        body=body,
    )
