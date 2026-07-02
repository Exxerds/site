# -*- coding: utf-8 -*-
from build import page, ICONS

def render():
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="page-hero__crumbs"><a href="index.html">Главная</a> / Услуги</div>
    <h1>Разработка сайтов под ключ</h1>
    <p class="lead">От простого лендинга до интернет-магазина — подберу формат под вашу задачу и бюджет.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid grid-2">

      <div class="service-card">
        <div class="service-card__img"><img src="assets/portfolio/cover-keratin.jpg" alt="Пример лендинга" loading="lazy"></div>
        <div class="service-card__body">
          <div class="service-card__price">от 25 000 ₽ · от 5 дней</div>
          <h3>Лендинг</h3>
          <p>Одностраничный сайт с фокусом на одно предложение: услугу, товар или акцию. Идеален для запуска рекламы в Яндекс.Директ и соцсетях — приводит посетителя сразу к заявке или покупке.</p>
          <a href="pricing.html" class="service-card__link">Узнать стоимость {ICONS['arrow']}</a>
        </div>
      </div>

      <div class="service-card">
        <div class="service-card__img"><img src="assets/img/about-illustration.png" alt="Сайт-визитка" loading="lazy"></div>
        <div class="service-card__body">
          <div class="service-card__price">от 20 000 ₽ · от 4 дней</div>
          <h3>Сайт-визитка</h3>
          <p>Компактный сайт на несколько страниц: о компании, услуги, портфолио и контакты. Хорошее решение, чтобы быстро появиться в интернете и выглядеть профессионально.</p>
          <a href="pricing.html" class="service-card__link">Узнать стоимость {ICONS['arrow']}</a>
        </div>
      </div>

      <div class="service-card">
        <div class="service-card__img"><img src="assets/portfolio/cover-autoservice.jpg" alt="Корпоративный сайт" loading="lazy"></div>
        <div class="service-card__body">
          <div class="service-card__price">от 60 000 ₽ · от 14 дней</div>
          <h3>Корпоративный сайт</h3>
          <p>Многостраничный сайт компании: каталог услуг или продукции, команда, новости, блог. Укрепляет доверие клиентов и партнёров, полностью отражает деятельность бизнеса.</p>
          <a href="pricing.html" class="service-card__link">Узнать стоимость {ICONS['arrow']}</a>
        </div>
      </div>

      <div class="service-card">
        <div class="service-card__img"><img src="assets/portfolio/cover-autoservice-crm.jpg" alt="Интернет-магазин" loading="lazy"></div>
        <div class="service-card__body">
          <div class="service-card__price">от 90 000 ₽ · от 21 дня</div>
          <h3>Интернет-магазин</h3>
          <p>Каталог товаров, корзина, оформление заказа, личный кабинет клиента и админ-панель для управления заказами. Готов к масштабированию под рост бизнеса.</p>
          <a href="pricing.html" class="service-card__link">Узнать стоимость {ICONS['arrow']}</a>
        </div>
      </div>

    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Дополнительно</div>
      <h2>Что ещё можно сделать с сайтом</h2>
    </div>
    <div class="grid grid-3">
      <div class="card">
        <div class="card__icon">{ICONS['refresh']}</div>
        <h3>Редизайн сайта</h3>
        <p>Обновлю внешний вид существующего сайта под современные тренды, сохранив узнаваемость бренда.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['tool']}</div>
        <h3>Доработка функционала</h3>
        <p>Добавлю новые разделы, формы, интеграции или улучшу существующий функционал сайта.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['smartphone']}</div>
        <h3>Адаптивная вёрстка</h3>
        <p>Приведу старый сайт к корректному отображению на телефонах и планшетах.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['search']}</div>
        <h3>SEO-базовая настройка</h3>
        <p>Настрою мета-теги, заголовки, скорость загрузки и техническую основу для продвижения в поиске.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['tg']}</div>
        <h3>Интеграция с Telegram</h3>
        <p>Настрою приём заявок с сайта прямо в Telegram-бота, чтобы не пропускать ни одного клиента.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['gauge']}</div>
        <h3>Ускорение сайта</h3>
        <p>Оптимизирую изображения, код и загрузку страниц, чтобы сайт открывался быстро.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Функционал</div>
      <h2>Что можно подключить к сайту</h2>
    </div>
    <div class="grid grid-4">
      <div class="card">
        <div class="card__icon">{ICONS['mail']}</div>
        <h3>Формы заявок</h3>
        <p>С отправкой на почту, в Telegram или в CRM.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['map']}</div>
        <h3>Карты и адреса</h3>
        <p>Интеграция с Яндекс.Картами и 2ГИС.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['lock']}</div>
        <h3>Личный кабинет</h3>
        <p>Регистрация, авторизация, история заказов.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['cart']}</div>
        <h3>Онлайн-оплата</h3>
        <p>Подключение платёжных систем для приёма оплаты на сайте.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="cta-band">
      <div>
        <h2>Не знаете, какой формат выбрать?</h2>
        <p>Расскажите о задаче — подскажу оптимальное решение и посчитаю стоимость.</p>
      </div>
      <a href="contacts.html" class="btn btn-white btn-lg">Получить консультацию {ICONS['arrow']}</a>
    </div>
  </div>
</section>
"""
    return page(
        title="Услуги — разработка лендингов, сайтов-визиток, интернет-магазинов",
        description="Разработка лендингов, сайтов-визиток, корпоративных сайтов и интернет-магазинов под ключ. Редизайн, доработка функционала, SEO-настройка, интеграция с Telegram.",
        active="services.html",
        body=body,
    )
