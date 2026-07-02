<?php
/**
 * Обработчик формы заявок: принимает данные с сайта и отправляет их
 * в виде сообщения в Telegram через Bot API.
 *
 * НАСТРОЙКА (сделать один раз перед запуском сайта):
 * 1. Создайте бота через @BotFather в Telegram, получите TOKEN.
 * 2. Напишите вашему боту любое сообщение (просто "Привет"), это обязательно.
 * 3. Откройте в браузере: https://api.telegram.org/bot<TOKEN>/getUpdates
 *    и найдите в ответе "chat":{"id": ЧИСЛО, ...} — это ваш CHAT_ID.
 * 4. Впишите TOKEN и CHAT_ID в переменные ниже (или, лучше, через переменные окружения хостинга).
 */

header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST');
header('Access-Control-Allow-Headers: Content-Type');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['ok' => false, 'error' => 'Method not allowed']);
    exit;
}

// ==== НАСТРОЙКИ TELEGRAM ====
$BOT_TOKEN = getenv('TG_BOT_TOKEN') ?: '8547312804:AAF39gZ0MDSsoVABTbRQxCyhallbgMHk_IM';
$CHAT_ID   = getenv('TG_CHAT_ID')   ?: '1096793729';
// =============================

$raw = file_get_contents('php://input');
$data = json_decode($raw, true);

if (!$data) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Bad request']);
    exit;
}

// Honeypot-защита от ботов
if (!empty($data['website'])) {
    echo json_encode(['ok' => true]); // делаем вид, что всё ок, чтобы бот не понял
    exit;
}

$name    = trim(strip_tags($data['name'] ?? ''));
$contact = trim(strip_tags($data['contact'] ?? ''));
$service = trim(strip_tags($data['service'] ?? ''));
$message = trim(strip_tags($data['message'] ?? ''));
$page    = trim(strip_tags($data['page'] ?? ''));

if ($name === '' || $contact === '') {
    http_response_code(422);
    echo json_encode(['ok' => false, 'error' => 'Заполните имя и контакт']);
    exit;
}

// Простая защита от спама: ограничение длины полей
$name = mb_substr($name, 0, 100);
$contact = mb_substr($contact, 0, 150);
$service = mb_substr($service, 0, 100);
$message = mb_substr($message, 0, 1500);

function esc_html_tg($s) {
    return htmlspecialchars($s, ENT_QUOTES, 'UTF-8');
}

$text = "🆕 <b>Новая заявка с сайта</b>\n\n";
$text .= "👤 <b>Имя:</b> " . esc_html_tg($name) . "\n";
$text .= "📞 <b>Контакт:</b> " . esc_html_tg($contact) . "\n";
if ($service !== '') $text .= "🧩 <b>Услуга:</b> " . esc_html_tg($service) . "\n";
if ($message !== '') $text .= "💬 <b>Сообщение:</b> " . esc_html_tg($message) . "\n";
if ($page !== '')    $text .= "🔗 <b>Страница:</b> " . esc_html_tg($page) . "\n";
$text .= "🕒 " . date('d.m.Y H:i');

if ($BOT_TOKEN === 'ВАШ_ТОКЕН_БОТА' || $CHAT_ID === 'ВАШ_CHAT_ID') {
    // Бот ещё не настроен — сообщаем об этом в логах, но не ломаем форму для пользователя
    error_log('Telegram bot is not configured: set TG_BOT_TOKEN and TG_CHAT_ID');
    http_response_code(500);
    echo json_encode(['ok' => false, 'error' => 'Форма пока не подключена к Telegram. Напишите напрямую в Telegram.']);
    exit;
}

$url = "https://api.telegram.org/bot{$BOT_TOKEN}/sendMessage";
$postFields = [
    'chat_id' => $CHAT_ID,
    'text' => $text,
    'parse_mode' => 'HTML',
];

$ch = curl_init($url);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, http_build_query($postFields));
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_TIMEOUT, 10);
$response = curl_exec($ch);
$httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
$curlError = curl_error($ch);
curl_close($ch);

if ($httpCode >= 200 && $httpCode < 300) {
    echo json_encode(['ok' => true]);
} else {
    error_log('Telegram send error: ' . $curlError . ' response: ' . $response);
    http_response_code(502);
    echo json_encode(['ok' => false, 'error' => 'Не удалось отправить сообщение в Telegram']);
}
