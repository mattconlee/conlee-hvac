<?php
/**
 * Conlee HVAC concept site: form handler.
 *
 * Validates every form on the site, discards uploads after checking them, and answers in JSON.
 * Delivery is off until a recipient is configured: set CONLEE_FORM_TO in the server environment,
 * or put  to = "inbox@example.com"  in conlee-forms.ini one level above the web root.
 * With no recipient, valid submissions get {"ok":true,"demo":true} and nothing is sent or stored.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

function out(int $code, array $body): void {
    http_response_code($code);
    echo json_encode($body, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    out(405, ['error' => 'This address only accepts form submissions.']);
}

/* same-origin only */
$host = strtolower($_SERVER['HTTP_HOST'] ?? '');
foreach (['HTTP_ORIGIN', 'HTTP_REFERER'] as $h) {
    if (!empty($_SERVER[$h])) {
        $oh = strtolower((string) parse_url($_SERVER[$h], PHP_URL_HOST));
        if ($oh !== '' && $host !== '' && $oh !== preg_replace('/:\d+$/', '', $host)) {
            out(403, ['error' => 'Please submit the form from the Conlee HVAC website.']);
        }
        break;
    }
}

/* rate limit: 8 submissions per 10 minutes per address, kept in the system temp folder */
$ip = $_SERVER['REMOTE_ADDR'] ?? '0';
$rl = rtrim(sys_get_temp_dir(), '/') . '/conlee-rl-' . hash('sha256', $ip . 'conlee-hvac');
$now = time();
$hits = [];
if (is_file($rl)) {
    $hits = array_filter(array_map('intval', explode(',', (string) @file_get_contents($rl))), fn($t) => $t > $now - 600);
}
if (count($hits) >= 8) {
    out(429, ['error' => 'Too many submissions from this connection. Please wait a few minutes, or call us.']);
}
$hits[] = $now;
@file_put_contents($rl, implode(',', $hits), LOCK_EX);

$in = fn(string $k): string => trim(is_string($_POST[$k] ?? null) ? $_POST[$k] : '');

/* bots: hidden field filled, or submitted faster than a person can type */
if ($in('website') !== '') {
    out(200, ['ok' => true]);
}
$t = (int) $in('_t');
if ($t > 0 && $t < 3) {
    out(400, ['error' => 'That was very quick. Please check your entries and send again.']);
}

$FORMS = [
    'booking'            => ['issue', 'date', 'window', 'address', 'zip', 'name', 'phone', 'consent'],
    'contact'            => ['topic', 'name', 'phone', 'email', 'message', 'consent'],
    'careers'            => ['role', 'name', 'phone', 'email', 'experience', 'location', 'consent'],
    'comfort-club'       => ['plan', 'systems', 'name', 'phone', 'address', 'zip', 'billing', 'email', 'consent'],
    'property-manager'   => ['company', 'name', 'phone', 'email', 'doors', 'consent'],
    'commercial-service' => ['priority', 'calltype', 'company', 'address', 'zip', 'problem', 'name', 'phone', 'email', 'consent'],
    'commercial-proposal'=> ['project', 'delivery', 'market', 'location', 'company', 'name', 'phone', 'email', 'consent'],
    'commercial-pm'      => ['company', 'sites', 'address', 'current', 'name', 'phone', 'email', 'consent'],
];
$form = $in('form');
if (!isset($FORMS[$form])) {
    out(400, ['error' => 'Unknown form. Please reload the page and try again.']);
}

$LABEL = ['issue' => 'the service you need', 'date' => 'a day', 'window' => 'an arrival window', 'address' => 'the address',
    'zip' => 'a ZIP code', 'name' => 'your name', 'phone' => 'a phone number', 'email' => 'an email address', 'consent' => 'the consent box',
    'message' => 'a message', 'topic' => 'a topic', 'role' => 'a role', 'experience' => 'your experience', 'location' => 'a service center',
    'plan' => 'a plan', 'systems' => 'the number of systems', 'billing' => 'billing', 'company' => 'the company', 'doors' => 'the portfolio size',
    'priority' => 'a priority', 'calltype' => 'the type of call', 'problem' => 'what’s happening', 'project' => 'the project name',
    'delivery' => 'the type of work', 'market' => 'the building type', 'sites' => 'the number of sites', 'current' => 'current maintenance'];
foreach ($FORMS[$form] as $k) {
    if ($in($k) === '') {
        out(422, ['error' => 'Please add ' . ($LABEL[$k] ?? $k) . '.']);
    }
}
foreach ($_POST as $k => $v) {
    if (!is_string($v) || mb_strlen($v) > 5000) {
        out(422, ['error' => 'One of the fields is too long.']);
    }
}
if ($in('email') !== '' && !filter_var($in('email'), FILTER_VALIDATE_EMAIL)) {
    out(422, ['error' => 'Please check the email address.']);
}
if ($in('phone') !== '') {
    $d = preg_replace('/\D/', '', $in('phone'));
    if (!(strlen($d) === 10 || (strlen($d) === 11 && $d[0] === '1'))) {
        out(422, ['error' => 'Please enter a 10-digit phone number.']);
    }
}
if ($in('zip') !== '' && !preg_match('/^\d{5}$/', $in('zip'))) {
    out(422, ['error' => 'Please enter a 5-digit ZIP code.']);
}
if ($in('docs') !== '' && !preg_match('#^https://#i', $in('docs'))) {
    out(422, ['error' => 'Plan room links must start with https://']);
}

/* uploads: checked, never kept */
$files = [];
$total = 0;
foreach ($_FILES as $f) {
    $names = (array) ($f['name'] ?? []);
    foreach ($names as $i => $n) {
        $err = is_array($f['error']) ? $f['error'][$i] : $f['error'];
        if ($err === UPLOAD_ERR_NO_FILE) continue;
        if ($err !== UPLOAD_ERR_OK) out(422, ['error' => 'A file didn’t upload completely. Try again, or send fewer files.']);
        $size = (int) (is_array($f['size']) ? $f['size'][$i] : $f['size']);
        $tmp = is_array($f['tmp_name']) ? $f['tmp_name'][$i] : $f['tmp_name'];
        if (!preg_match('/\.(pdf|jpe?g|png|heic|heif|webp|docx?)$/i', (string) $n)) out(422, ['error' => basename((string) $n) . ' is not a photo, PDF or Word file.']);
        if ($size > 8 * 1024 * 1024) out(422, ['error' => basename((string) $n) . ' is over 8 MB.']);
        $total += $size;
        $files[] = basename((string) $n) . ' (' . ceil($size / 1024) . ' KB)';
        if (is_uploaded_file($tmp)) @unlink($tmp);
    }
}
if (count($files) > 6) out(422, ['error' => 'Up to 6 files, please.']);
if ($total > 25 * 1024 * 1024) out(422, ['error' => 'Files total more than 25 MB.']);

/* recipient */
$to = getenv('CONLEE_FORM_TO') ?: '';
$ini = dirname(__DIR__, 2) . '/conlee-forms.ini';
if ($to === '' && is_file($ini)) {
    $cfg = @parse_ini_file($ini);
    $to = is_array($cfg) ? (string) ($cfg['to'] ?? '') : '';
}
if ($to === '' || !filter_var($to, FILTER_VALIDATE_EMAIL)) {
    out(200, ['ok' => true, 'demo' => true]);
}

$lines = ['Form: ' . $form, 'Sent: ' . gmdate('Y-m-d H:i') . ' UTC', ''];
foreach ($_POST as $k => $v) {
    if (in_array($k, ['form', '_t', 'website'], true)) continue;
    $lines[] = str_pad(ucfirst($k) . ':', 14) . preg_replace('/[\r\n]+/', "\n              ", (string) $v);
}
if ($files) $lines[] = 'Attachments checked and discarded: ' . implode(', ', $files);
$subject = 'Conlee HVAC website: ' . $form;
$from = 'no-reply@' . preg_replace('/[^a-z0-9.\-]/', '', preg_replace('/:\d+$/', '', $host) ?: 'localhost');
$headers = 'From: ' . $from . "\r\n" . 'Content-Type: text/plain; charset=utf-8';
if ($in('email') !== '') $headers .= "\r\nReply-To: " . str_replace(["\r", "\n"], '', $in('email'));
if (!@mail($to, $subject, implode("\n", $lines), $headers)) {
    out(500, ['error' => 'We couldn’t send that just now. Please call us instead.']);
}
out(200, ['ok' => true]);
