# -*- coding: utf-8 -*-
from build import page, ICONS

def render():
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="page-hero__crumbs"><a href="index.html">Главная</a> / Цены</div>
    <h1>Стоимость разработки сайта</h1>
    <p class="lead">Ориентировочные цены на популярные форматы. Точную стоимость назову после обсуждения задачи — она зависит от объёма и сложности функционала.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid grid-3">

      <div class="pricing-card">
        <h3>Лендинг</h3>
        <div class="pricing-card__price">от 25 000 ₽</div>
        <div class="pricing-card__desc">Срок: от 5 рабочих дней</div>
        <ul>
          <li>{ICONS['check']} Дизайн под ваш бренд</li>
          <li>{ICONS['check']} Адаптивная вёрстка</li>
          <li>{ICONS['check']} Форма заявки с отправкой в Telegram</li>
          <li>{ICONS['check']} Подключение Яндекс.Метрики</li>
          <li>{ICONS['check']} Базовая SEO-настройка</li>
          <li>{ICONS['check']} Размещение на хостинге</li>
        </ul>
        <a href="contacts.html" class="btn btn-outline btn-block">Обсудить проект</a>
      </div>

      <div class="pricing-card pricing-card--featured">
        <div class="pricing-card__badge">Популярный выбор</div>
        <h3>Сайт-визитка / корпоративный сайт</h3>
        <div class="pricing-card__price">от 45 000 ₽</div>
        <div class="pricing-card__desc">Срок: от 10 рабочих дней</div>
        <ul>
          <li>{ICONS['check']} До 6-8 страниц сайта</li>
          <li>{ICONS['check']} Индивидуальный дизайн</li>
          <li>{ICONS['check']} Каталог услуг / продукции</li>
          <li>{ICONS['check']} Формы заявок и обратной связи</li>
          <li>{ICONS['check']} Интеграция с картами и соцсетями</li>
          <li>{ICONS['check']} SEO-оптимизация страниц</li>
          <li>{ICONS['check']} Обучение работе с сайтом</li>
        </ul>
        <a href="contacts.html" class="btn btn-primary btn-block">Обсудить проект</a>
      </div>

      <div class="pricing-card">
        <h3>Интернет-магазин</h3>
        <div class="pricing-card__price">от 90 000 ₽</div>
        <div class="pricing-card__desc">Срок: от 21 рабочего дня</div>
        <ul>
          <li>{ICONS['check']} Каталог товаров с фильтрами</li>
          <li>{ICONS['check']} Корзина и оформление заказа</li>
          <li>{ICONS['check']} Личный кабинет клиента</li>
          <li>{ICONS['check']} Админ-панель управления заказами</li>
          <li>{ICONS['check']} Интеграция онлайн-оплаты</li>
          <li>{ICONS['check']} Уведомления о заказах в Telegram</li>
        </ul>
        <a href="contacts.html" class="btn btn-outline btn-block">Обсудить проект</a>
      </div>

    </div>

    <div class="section-head" style="margin-top:80px;">
      <div class="eyebrow">Доп. услуги</div>
      <h2>Отдельные работы</h2>
    </div>

    <table class="price-table">
      <thead>
        <tr><th>Услуга</th><th>Стоимость</th></tr>
      </thead>
      <tbody>
        <tr><td>Редизайн существующего сайта</td><td class="price">от 20 000 ₽</td></tr>
        <tr><td>Доработка функционала (форма, раздел, интеграция)</td><td class="price">от 5 000 ₽</td></tr>
        <tr><td>Адаптация сайта под мобильные устройства</td><td class="price">от 10 000 ₽</td></tr>
        <tr><td>Базовая SEO-оптимизация</td><td class="price">от 8 000 ₽</td></tr>
        <tr><td>Настройка формы заявок в Telegram</td><td class="price">от 3 000 ₽</td></tr>
        <tr><td>Ежемесячное сопровождение и поддержка сайта</td><td class="price">от 4 000 ₽ / мес.</td></tr>
      </tbody>
    </table>

    <p class="muted text-center" style="margin-top:30px; max-width:640px; margin-left:auto; margin-right:auto;">
      Цены ориентировочные и зависят от объёма работ, дизайна и нужных интеграций.
      После обсуждения задачи присылаю точную смету и сроки до начала работы.
    </p>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Оплата</div>
      <h2>Как проходит оплата</h2>
    </div>
    <div class="grid grid-3">
      <div class="card">
        <div class="card__icon">{ICONS['file']}</div>
        <h3>1. Договор</h3>
        <p>Фиксируем задачи, сроки и стоимость в договоре или письменном соглашении.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['clock']}</div>
        <h3>2. Предоплата 50%</h3>
        <p>Перед началом работы вносится предоплата — это подтверждает серьёзность намерений с обеих сторон.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['check']}</div>
        <h3>3. Оплата по факту сдачи</h3>
        <p>Оставшаяся часть оплачивается после того, как вы проверили и приняли готовый сайт.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <div>
        <h2>Хотите точный расчёт?</h2>
        <p>Опишите задачу — посчитаю стоимость именно под ваш проект бесплатно.</p>
      </div>
      <a href="contacts.html" class="btn btn-white btn-lg">Получить расчёт {ICONS['arrow']}</a>
    </div>
  </div>
</section>
"""
    return page(
        title="Цены на разработку сайта — Даниил Чеботарёв",
        description="Стоимость разработки лендинга, сайта-визитки, корпоративного сайта и интернет-магазина. Прозрачные цены и сроки без скрытых платежей.",
        active="pricing.html",
        body=body,
    )
