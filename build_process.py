# -*- coding: utf-8 -*-
from build import page, ICONS

def render():
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="page-hero__crumbs"><a href="index.html">Главная</a> / Как я работаю</div>
    <h1>Как проходит разработка сайта</h1>
    <p class="lead">Понятный процесс с фиксированными этапами — вы всегда знаете, на каком шаге находится проект.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="steps" style="max-width:820px; margin:0 auto;">
      <div class="step">
        <div class="step__num">1</div>
        <div>
          <h3>Заявка и обсуждение задачи</h3>
          <p>Вы оставляете заявку на сайте или пишете в Telegram. Обсуждаем цели сайта, целевую аудиторию, желаемый функционал и сроки.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">2</div>
        <div>
          <h3>Коммерческое предложение и договор</h3>
          <p>Присылаю смету с точной стоимостью и сроками. После согласования фиксируем условия в договоре и вносится предоплата.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">3</div>
        <div>
          <h3>Структура и прототип</h3>
          <p>Разрабатываю структуру страниц сайта — что и где будет расположено, какие блоки нужны для решения задачи.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">4</div>
        <div>
          <h3>Дизайн-макет</h3>
          <p>Создаю визуальный дизайн сайта с учётом фирменного стиля. Вносим правки до тех пор, пока дизайн полностью вас не устроит.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">5</div>
        <div>
          <h3>Вёрстка и программирование</h3>
          <p>Собираю сайт на основе утверждённого дизайна: адаптивная вёрстка, функционал форм, нужные интеграции и анимации.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">6</div>
        <div>
          <h3>Наполнение контентом</h3>
          <p>Размещаю на сайте тексты, фотографии и другие материалы — ваши или подготовленные мной по согласованию.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">7</div>
        <div>
          <h3>Тестирование</h3>
          <p>Проверяю работу сайта на разных устройствах, браузерах и разрешениях экрана, чтобы всё отображалось корректно.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">8</div>
        <div>
          <h3>Запуск на хостинге</h3>
          <p>Размещаю сайт на хостинге, подключаю домен, настраиваю SSL-сертификат (https) и базовую SEO-разметку.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">9</div>
        <div>
          <h3>Сдача проекта и обучение</h3>
          <p>Показываю готовый сайт, при необходимости обучаю вас или ваших сотрудников работе с админ-панелью. Вносится финальная оплата.</p>
        </div>
      </div>
      <div class="step">
        <div class="step__num">10</div>
        <div>
          <h3>Поддержка после запуска</h3>
          <p>Остаюсь на связи для консультаций, правок и доработок — сайт не остаётся без внимания после сдачи.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Гарантии</div>
      <h2>Что вы получаете</h2>
    </div>
    <div class="grid grid-3">
      <div class="card">
        <div class="card__icon">{ICONS['file']}</div>
        <h3>Договор</h3>
        <p>Официальное закрепление условий сотрудничества, сроков и стоимости работы.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['shield']}</div>
        <h3>Гарантия на сайт</h3>
        <p>Бесплатно исправляю технические ошибки в течение гарантийного периода после сдачи проекта.</p>
      </div>
      <div class="card">
        <div class="card__icon">{ICONS['lock']}</div>
        <h3>Права на сайт</h3>
        <p>После полной оплаты все права на сайт и исходный код передаются вам.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band">
      <div>
        <h2>Готовы начать?</h2>
        <p>Опишите свою задачу — и я предложу оптимальный план разработки.</p>
      </div>
      <a href="contacts.html" class="btn btn-white btn-lg">Оставить заявку {ICONS['arrow']}</a>
    </div>
  </div>
</section>
"""
    return page(
        title="Как я работаю — этапы разработки сайта | Даниил Чеботарёв",
        description="Прозрачный процесс разработки сайта: от заявки и договора до запуска на хостинге и поддержки после сдачи проекта.",
        active="process.html",
        body=body,
    )
