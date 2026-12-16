# Fichiers propres à la mise en production du site MSI (appelé par gen_msi.py en mode MSI_PROD=1).
# contact-config.php n'est JAMAIS généré ici : il est créé à la main sur l'hébergement
# à partir de contact-config.sample.php (il contient le mot de passe SMTP).
import os

CONTACT_PHP = r'''<?php
// Formulaire de devis MSI : validation, anti-spam, envoi par SMTP authentifié (ou mail() si SMTP non configuré).
declare(strict_types=1);
date_default_timezone_set('Europe/Paris');

$wantsJson = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
function finish(bool $ok, int $code, bool $json): void {
    if ($json) {
        http_response_code($code);
        header('Content-Type: application/json; charset=utf-8');
        header('X-Content-Type-Options: nosniff');
        echo json_encode(['ok' => $ok]);
    } else {
        header('Location: contact.html#' . ($ok ? 'devis' : 'coordonnees'), true, 303);
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') finish(false, 405, $wantsJson);
$cfgFile = __DIR__ . '/contact-config.php';
if (!is_file($cfgFile)) finish(false, 500, $wantsJson);
$cfg = require $cfgFile;

// Anti-spam : champ piège rempli ou envoi trop rapide => on fait semblant d'accepter.
if (trim((string)($_POST['site_web'] ?? '')) !== '') finish(true, 200, $wantsJson);
$ts = (int)($_POST['ts'] ?? 0);
if ($ts > 0 && (time() - $ts) < 3) finish(true, 200, $wantsJson);

// Limite : 1 envoi / 30 s et 10 / heure par adresse IP.
$rlDir = __DIR__ . '/.contact-rl';
if (!is_dir($rlDir)) @mkdir($rlDir, 0700);
$rlFile = $rlDir . '/' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . '|msi') . '.json';
$now = time();
$hits = is_file($rlFile) ? (json_decode((string)@file_get_contents($rlFile), true) ?: []) : [];
$hits = array_values(array_filter($hits, fn($t) => is_int($t) && $t > $now - 3600));
if (count($hits) >= 10 || ($hits && max($hits) > $now - 30)) finish(false, 429, $wantsJson);

function field(string $k, int $max, bool $multi = false): string {
    $v = (string)($_POST[$k] ?? '');
    $v = $multi ? preg_replace('/[^\P{C}\n\t]/u', '', str_replace("\r", '', $v)) : preg_replace('/\p{C}/u', ' ', $v);
    $v = trim((string)$v);
    return mb_substr($v, 0, $max);
}
$nom = field('nom', 100);
$soc = field('societe', 120);
$tel = field('tel', 30);
$mail = field('email', 160);
$besoin = field('besoin', 200);
$msg = field('message', 3000, true);

$telOk = $tel === '' || preg_match('/^(\+|00)?\d{8,15}$/', preg_replace('/[\s.\-()]/', '', $tel));
$mailOk = $mail === '' || filter_var($mail, FILTER_VALIDATE_EMAIL) !== false;
if ($nom === '' || $besoin === '' || ($tel === '' && $mail === '') || !$telOk || !$mailOk) finish(false, 422, $wantsJson);

$body = "Nouvelle demande de devis depuis le site MSI\n\n"
    . "Nom : $nom\nSociété : " . ($soc ?: '-') . "\nTéléphone : " . ($tel ?: '-') . "\nE-mail : " . ($mail ?: '-')
    . "\nTrajet / besoin : $besoin\n\nMessage :\n" . ($msg ?: '-') . "\n\n-- \nEnvoyé le " . date('d/m/Y H:i') . " depuis " . ($_SERVER['HTTP_HOST'] ?? '');
$subject = 'Demande de devis - ' . $nom;

function encHeader(string $s): string { return '=?UTF-8?B?' . base64_encode($s) . '?='; }
function buildMessage(array $cfg, string $subject, string $body, string $replyTo): string {
    $host = preg_replace('/[^a-z0-9.\-]/i', '', $_SERVER['HTTP_HOST'] ?? 'localhost');
    $h = [
        'Date: ' . date(DATE_RFC2822),
        'From: ' . encHeader($cfg['from_name'] ?? 'Site MSI') . ' <' . $cfg['from'] . '>',
        'To: <' . $cfg['to'] . '>',
        'Subject: ' . encHeader($subject),
        'Message-ID: <' . bin2hex(random_bytes(12)) . '@' . $host . '>',
        'MIME-Version: 1.0',
        'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: base64',
    ];
    if ($replyTo !== '') $h[] = 'Reply-To: <' . $replyTo . '>';
    return implode("\r\n", $h) . "\r\n\r\n" . rtrim(chunk_split(base64_encode($body), 76, "\r\n"));
}

function smtpSend(array $c, string $data): bool {
    $ctx = stream_context_create(['ssl' => ['verify_peer' => $c['smtp_verify'] ?? true, 'verify_peer_name' => $c['smtp_verify'] ?? true]]);
    $fp = @stream_socket_client('ssl://' . $c['smtp_host'] . ':' . (int)$c['smtp_port'], $en, $es, 15, STREAM_CLIENT_CONNECT, $ctx);
    if (!$fp) return false;
    stream_set_timeout($fp, 15);
    $read = function () use ($fp): int {
        $code = 0;
        while (($l = fgets($fp, 1024)) !== false) { $code = (int)substr($l, 0, 3); if (!isset($l[3]) || $l[3] !== '-') break; }
        return $code;
    };
    $cmd = function (string $line, array $ok) use ($fp, $read): bool { fwrite($fp, $line . "\r\n"); return in_array($read(), $ok, true); };
    $ok = $read() === 220
        && $cmd('EHLO ' . (preg_replace('/[^a-z0-9.\-]/i', '', $_SERVER['HTTP_HOST'] ?? '') ?: 'localhost'), [250])
        && $cmd('AUTH LOGIN', [334])
        && $cmd(base64_encode($c['smtp_user']), [334])
        && $cmd(base64_encode($c['smtp_pass']), [235])
        && $cmd('MAIL FROM:<' . $c['from'] . '>', [250])
        && $cmd('RCPT TO:<' . $c['to'] . '>', [250, 251])
        && $cmd('DATA', [354])
        && $cmd($data . "\r\n.", [250]);
    @fwrite($fp, "QUIT\r\n");
    fclose($fp);
    return $ok;
}

$data = buildMessage($cfg, $subject, $body, $mailOk ? $mail : '');
if (!empty($cfg['smtp_host']) && !empty($cfg['smtp_pass'])) {
    $sent = smtpSend($cfg, $data);
} else {
    [$headers, $raw] = explode("\r\n\r\n", $data, 2);
    $headers = preg_replace('/^(To|Subject): .*\r\n/m', '', $headers);
    $sent = mail($cfg['to'], encHeader($subject), $raw, $headers, '-f' . $cfg['from']);
}
if ($sent) { $hits[] = $now; @file_put_contents($rlFile, json_encode($hits), LOCK_EX); }
finish($sent, $sent ? 200 : 502, $wantsJson);
'''

CONFIG_SAMPLE = r'''<?php
// Copier ce fichier en « contact-config.php » SUR L'HÉBERGEMENT et le compléter.
// Ne jamais l'envoyer par e-mail ni le publier (il contient un mot de passe).
return [
    'to'          => 'webaunet@gmail.com',   // PHASE DE TEST. À la mise en ligne : 'info@msi-prs.fr'
    'from'        => 'contact@webaunet.com', // adresse e-mail OVH qui envoie (doit être la même que smtp_user)
    'from_name'   => 'Site MSI',
    'smtp_host'   => 'ssl0.ovh.net',         // serveur d'envoi OVH (SSL)
    'smtp_port'   => 465,
    'smtp_user'   => 'contact@webaunet.com',
    'smtp_pass'   => '',                      // mot de passe de cette boîte e-mail
];
'''

HTACCESS = r'''# Site MSI - OVH
Options -Indexes
DirectoryIndex index.html
AddDefaultCharset UTF-8

RewriteEngine On
# Adresse unique https://www.msi-prs.fr (ne s'applique pas à l'adresse de test)
RewriteCond %{HTTP_HOST} ^msi-prs\.fr$ [NC]
RewriteRule ^ https://www.msi-prs.fr%{REQUEST_URI} [L,R=301]
RewriteCond %{HTTP_HOST} ^www\.msi-prs\.fr$ [NC]
RewriteCond %{SERVER_PORT} ^80$
RewriteRule ^ https://www.msi-prs.fr%{REQUEST_URI} [L,R=301]

# Fichiers privés
<Files "contact-config.php">
    Require all denied
</Files>
<Files "contact-config.sample.php">
    Require all denied
</Files>
RedirectMatch 404 /\.(?!well-known)

<IfModule mod_headers.c>
    Header always set X-Content-Type-Options "nosniff"
    Header always set X-Frame-Options "SAMEORIGIN"
    Header always set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>

<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType image/jpeg "access plus 1 month"
    ExpiresByType image/png "access plus 1 month"
    ExpiresByType text/css "access plus 1 week"
    ExpiresByType application/javascript "access plus 1 week"
</IfModule>
'''


def write(out, base, index, pages):
    open(os.path.join(out, 'contact.php'), 'w', encoding='utf-8').write(CONTACT_PHP)
    open(os.path.join(out, 'contact-config.sample.php'), 'w', encoding='utf-8').write(CONFIG_SAMPLE)
    open(os.path.join(out, '.htaccess'), 'w', encoding='utf-8').write(HTACCESS)
    if index:
        robots = 'User-agent: *\nAllow: /\n\nSitemap: ' + base + 'sitemap.xml\n'
    else:
        robots = 'User-agent: *\nDisallow: /\n'
    open(os.path.join(out, 'robots.txt'), 'w', encoding='utf-8').write(robots)
    urls = ''.join('  <url><loc>' + base + ('' if p == 'index.html' else p) + '</loc></url>\n' for p in pages)
    open(os.path.join(out, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
