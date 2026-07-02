# -*- coding: utf-8 -*-
from build import page, ICONS, TG_USERNAME

def render():
    body = f"""
<section class="page-hero">
  <div class="container">
    <div class="page-hero__crumbs"><a href="index.html">Главная</a> / Контакты</div>
    <h1>Обсудим ваш проект</h1>
    <p class="lead">Оставьте заявку — заполнение формы займёт меньше минуты, я отвечу в течение дня.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="contact-wrap">
      <div>
        <form class="form" id="leadForm">
          <h3 style="margin-bottom:24px;">Оставить заявку</h3>

          <div class="field">
            <label for="name">Как к вам обращаться?</label>
            <input type="text" id="name" name="name" placeholder="Ваше имя" required>
          </div>

          <div class="field">
            <label for="contact">Telegram, телефон или почта</label>
            <input type="text" id="contact" name="contact" placeholder="@username, +7... или email" required>
          </div>

          <div class="field">
            <label for="service">Что вас интересует?</label>
            <select id="service" name="service">
              <option value="Лендинг">Лендинг</option>
              <option value="Сайт-визитка">Сайт-визитка</option>
              <option value="Корпоративный сайт">Корпоративный сайт</option>
              <option value="Интернет-магазин">Интернет-магазин</option>
              <option value="Доработка / редизайн">Доработка / редизайн существующего сайта</option>
              <option value="Не знаю, нужна консультация">Не знаю, нужна консультация</option>
            </select>
          </div>

          <div class="field">
            <label for="message">Расскажите о задаче (необязательно)</label>
            <textarea id="message" name="message" placeholder="Например: нужен сайт для салона красоты с онлайн-записью"></textarea>
          </div>

          <!-- honeypot от ботов -->
          <input type="text" name="website" id="website" style="position:absolute; left:-9999px;" tabindex="-1" autocomplete="off">

          <button type="submit" class="btn btn-primary btn-block btn-lg">Отправить заявку {ICONS['arrow']}</button>
          <div class="form__status"></div>
          <p class="form__note">Нажимая кнопку, вы соглашаетесь с <a href="privacy.html">политикой обработки персональных данных</a></p>
        </form>
      </div>

      <div>
        <div class="contact-info-card">
          <h3 style="color:#fff; margin-bottom:20px;">Как со мной связаться</h3>
          <div class="contact-info-row">
            <div class="icon">{ICONS['tg']}</div>
            <div>
              <strong>Telegram</strong>
              <span><a href="https://t.me/{TG_USERNAME}" target="_blank" rel="noopener" style="color:#fff;">@{TG_USERNAME}</a></span>
            </div>
          </div>
          <div class="contact-info-row">
            <div class="icon">{ICONS['clock']}</div>
            <div>
              <strong>Время ответа</strong>
              <span>Обычно отвечаю в течение нескольких часов, ежедневно</span>
            </div>
          </div>
          <div class="contact-info-row">
            <div class="icon">{ICONS['map']}</div>
            <div>
              <strong>Формат работы</strong>
              <span>Удалённо, с клиентами по всей России</span>
            </div>
          </div>
        </div>

        <div class="card">
          <h3 style="margin-bottom:12px;">Быстрее всего — Telegram</h3>
          <p style="margin-bottom:20px;">Если удобнее сразу написать напрямую, а не заполнять форму — пишите в Telegram, отвечаю там быстрее всего.</p>
          <a href="https://t.me/{TG_USERNAME}" target="_blank" rel="noopener" class="btn btn-outline btn-block">{ICONS['tg']} Написать в Telegram</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--gray">
  <div class="container">
    <div class="section-head">
      <div class="eyebrow">Перед обращением</div>
      <h2>Что стоит продумать заранее</h2>
      <p class="lead">Это ускорит обсуждение и поможет мне точнее посчитать стоимость</p>
    </div>
    <div class="grid grid-2">
      <div class="card">
        <h3>Какая цель у сайта?</h3>
        <p>Продажи, заявки, презентация компании или что-то другое — от этого зависит структура сайта.</p>
      </div>
      <div class="card">
        <h3>Кто ваша аудитория?</h3>
        <p>Понимание, кто будет заходить на сайт, помогает выбрать правильный дизайн и подачу текста.</p>
      </div>
      <div class="card">
        <h3>Есть ли референсы?</h3>
        <p>Сайты, которые вам нравятся по стилю — даже если это конкуренты — сильно помогают в работе.</p>
      </div>
      <div class="card">
        <h3>Какой бюджет и сроки?</h3>
        <p>Ориентировочный бюджет и желаемые сроки запуска помогут сразу предложить подходящий вариант.</p>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        title="Контакты — заказать разработку сайта | Даниил Чеботарёв",
        description="Свяжитесь со мной для обсуждения разработки сайта: оставьте заявку на сайте или напишите напрямую в Telegram.",
        active="contacts.html",
        body=body,
    )
