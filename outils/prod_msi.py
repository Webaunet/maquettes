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

// Limites : 1 envoi / 30 s et 10 / heure par adresse IP ; 30 / heure et 100 / jour au total.
// Un seul journal, sans adresse IP en clair, purgé des entrées de plus de 24 h à chaque envoi.
$rlDir = __DIR__ . '/.contact-rl';
if (!is_dir($rlDir)) @mkdir($rlDir, 0700);
$rlFile = $rlDir . '/envois.json';
foreach (glob($rlDir . '/*.json') ?: [] as $old) if ($old !== $rlFile) @unlink($old);
function rlUpdate(string $file, callable $fn): bool {
    $fp = @fopen($file, 'c+');
    if (!$fp) return true;
    flock($fp, LOCK_EX);
    $log = json_decode((string)stream_get_contents($fp), true);
    $log = array_values(array_filter(is_array($log) ? $log : [], fn($r) => is_array($r) && count($r) === 3 && is_int($r[0]) && $r[0] > time() - 86400));
    [$log, $ok] = $fn($log);
    ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode(array_values($log))); fflush($fp);
    flock($fp, LOCK_UN); fclose($fp);
    return $ok;
}
$ip = (string)($_SERVER['REMOTE_ADDR'] ?? '');
$bin = @inet_pton($ip);
if ($bin !== false && strlen($bin) === 16) $ip = bin2hex(substr($bin, 0, 8)); // IPv6 : un même réseau (/64) compte pour un
$ipKey = hash('sha256', $ip . '|msi');
$now = time();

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
// Caractères courants seulement : refuse « ? », « & », « = », guillemets (ajout de destinataire caché dans un lien mailto).
$mailOk = $mail === '' || (filter_var($mail, FILTER_VALIDATE_EMAIL) !== false && preg_match('/^[A-Za-z0-9._%+\'\-]+@[A-Za-z0-9.\-]+$/D', $mail) === 1);
if ($nom === '' || $besoin === '' || ($tel === '' && $mail === '') || !$telOk || !$mailOk) finish(false, 422, $wantsJson);

$body = "Nouvelle demande de devis depuis le site MSI\n\n"
    . "Nom : $nom\nSociété : " . ($soc ?: '-') . "\nTéléphone : " . ($tel ?: '-') . "\nE-mail : " . ($mail ?: '-')
    . "\nTrajet / besoin : $besoin\n\nMessage :\n" . ($msg ?: '-') . "\n\n-- \nEnvoyé le " . date('d/m/Y H:i') . " depuis " . ($_SERVER['HTTP_HOST'] ?? '');
$subject = 'Demande de devis - ' . $nom;

$e = fn(string $s): string => htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
$mailHref = $e(str_replace('%40', '@', rawurlencode($mail)));
$telHref = preg_replace('/[^\d+]/', '', $tel);
$site = preg_replace('/[^a-z0-9.\-]/i', '', $_SERVER['HTTP_HOST'] ?? '');
$when = date('d/m/Y') . ' à ' . date('H:i');
$cell = 'padding:9px 0;border-bottom:1px solid #D5E0EF';
$link = 'color:#1A56C7;text-decoration:none';
$row = fn(string $k, string $v): string => '<tr><td style="' . $cell . ';color:#4A5B73;width:120px">' . $k . '</td><td style="' . $cell . '">' . $v . '</td></tr>';
$rows = $row('Nom', '<strong>' . $e($nom) . '</strong>')
    . ($soc !== '' ? $row('Société', $e($soc)) : '')
    . ($tel !== '' ? $row('Téléphone', '<a href="tel:' . $e($telHref) . '" style="' . $link . '">' . $e($tel) . '</a>') : '')
    . ($mail !== '' ? $row('E-mail', '<a href="mailto:' . $mailHref . '" style="' . $link . '">' . $e($mail) . '</a>') : '');
$btn = 'display:inline-block;text-decoration:none;font-weight:bold;font-size:15px;border-radius:999px;margin:0 8px 8px 0;';
$btns = ($mail !== '' ? '<a href="mailto:' . $mailHref . '?subject=' . rawurlencode('Votre demande de devis MSI') . '" style="' . $btn . 'background:#1A56C7;color:#ffffff;padding:12px 22px">Répondre par e-mail</a>' : '')
    . ($tel !== '' ? '<a href="tel:' . $e($telHref) . '" style="' . $btn . 'background:#ffffff;color:#1A56C7;border:1px solid #1A56C7;padding:11px 21px">Appeler</a>' : '');
$lbl = 'font-size:12px;text-transform:uppercase;letter-spacing:1px;color:#4A5B73;font-weight:bold';
$html = '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Demande de devis</title></head>'
    . '<body style="margin:0;padding:0;background:#EEF4FC;font-family:Arial,Helvetica,sans-serif;color:#14233B">'
    . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#EEF4FC;padding:24px 12px"><tr><td align="center">'
    . '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#ffffff;border-radius:14px;overflow:hidden;border:1px solid #D5E0EF">'
    . '<tr><td style="background:#0B2A55;padding:22px 28px"><div style="font-size:13px;letter-spacing:1.5px;text-transform:uppercase;color:#8DB8FF;font-weight:bold">Site MSI · <a href="https://www.msi-prs.fr" style="color:#8DB8FF;text-decoration:none">msi-prs.fr</a></div>'
    . '<div style="font-size:22px;color:#ffffff;font-weight:bold;margin-top:6px">Nouvelle demande de devis</div></td></tr>'
    . '<tr><td style="height:4px;background:#1A56C7;line-height:4px;font-size:0">&nbsp;</td></tr>'
    . '<tr><td style="padding:24px 28px 8px"><div style="' . $lbl . '">Trajet ou besoin</div><div style="font-size:19px;font-weight:bold;color:#0B2A55;margin-top:6px">' . $e($besoin) . '</div></td></tr>'
    . '<tr><td style="padding:12px 28px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:15px">' . $rows . '</table></td></tr>'
    . ($msg !== '' ? '<tr><td style="padding:12px 28px 4px"><div style="' . $lbl . '">Message</div><div style="margin-top:8px;background:#EEF4FC;border-left:4px solid #1A56C7;border-radius:8px;padding:14px 16px;font-size:15px;line-height:1.5">' . nl2br($e($msg)) . '</div></td></tr>' : '')
    . ($btns !== '' ? '<tr><td style="padding:22px 28px 26px">' . $btns . '</td></tr>' : '')
    . '<tr><td style="background:#F6F9FD;border-top:1px solid #D5E0EF;padding:14px 28px;font-size:12px;color:#4A5B73">Reçu le ' . $when . ' via le formulaire de ' . $e($site) . '. '
    . ($mail !== '' ? 'Vous pouvez répondre directement à ce mail : la réponse ira au client.' : 'Le client n\'a pas laissé d\'e-mail : rappelez-le au numéro indiqué.')
    . '</td></tr></table></td></tr></table></body></html>';

function encHeader(string $s): string { return '=?UTF-8?B?' . base64_encode($s) . '?='; }
function buildMessage(array $cfg, string $subject, string $body, string $html, string $replyTo): string {
    $host = preg_replace('/[^a-z0-9.\-]/i', '', $_SERVER['HTTP_HOST'] ?? 'localhost');
    $h = [
        'Date: ' . date(DATE_RFC2822),
        'From: ' . encHeader($cfg['from_name'] ?? 'Site MSI') . ' <' . $cfg['from'] . '>',
        'To: <' . $cfg['to'] . '>',
        'Subject: ' . encHeader($subject),
        'Message-ID: <' . bin2hex(random_bytes(12)) . '@' . $host . '>',
        'MIME-Version: 1.0',
    ];
    $b = 'msi-' . bin2hex(random_bytes(12));
    $h[] = 'Content-Type: multipart/alternative; boundary="' . $b . '"';
    if ($replyTo !== '') $h[] = 'Reply-To: <' . $replyTo . '>';
    $part = fn(string $type, string $s): string => '--' . $b . "\r\nContent-Type: " . $type . "; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . rtrim(chunk_split(base64_encode($s), 76, "\r\n")) . "\r\n";
    return implode("\r\n", $h) . "\r\n\r\n" . $part('text/plain', $body) . $part('text/html', $html) . '--' . $b . '--';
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

function sendOne(array $c, string $subject, string $body, string $html, string $replyTo): bool {
    $data = buildMessage($c, $subject, $body, $html, $replyTo);
    if (!empty($c['smtp_host']) && !empty($c['smtp_pass'])) return smtpSend($c, $data);
    [$headers, $raw] = explode("\r\n\r\n", $data, 2);
    $headers = preg_replace('/^(To|Subject): .*\r\n/m', '', $headers);
    return mail($c['to'], encHeader($subject), $raw, $headers, '-f' . $c['from']);
}
$id = bin2hex(random_bytes(6));
$allowed = rlUpdate($rlFile, function (array $log) use ($now, $ipKey, $id): array {
    $hour = array_filter($log, fn($r) => $r[0] > $now - 3600);
    $mine = array_filter($hour, fn($r) => $r[1] === $ipKey);
    $last = $mine ? max(array_column($mine, 0)) : 0;
    if (count($log) >= 100 || count($hour) >= 30 || count($mine) >= 10 || $last > $now - 30) return [$log, false];
    $log[] = [$now, $ipKey, $id];
    return [$log, true];
});
if (!$allowed) finish(false, 429, $wantsJson);

// Envoi principal, puis copie séparée (si 'copie' est renseignée) : l'échec de la copie ne bloque pas.
$sent = sendOne($cfg, $subject, $body, $html, $mailOk ? $mail : '');
$copie = trim((string)($cfg['copie'] ?? ''));
if ($sent && $copie !== '' && filter_var($copie, FILTER_VALIDATE_EMAIL) && strcasecmp($copie, $cfg['to']) !== 0) {
    $c2 = $cfg; $c2['to'] = $copie;
    @sendOne($c2, $subject, $body, $html, $mailOk ? $mail : '');
}
if (!$sent) rlUpdate($rlFile, fn(array $log): array => [array_filter($log, fn($r) => $r[2] !== $id), true]);
finish($sent, $sent ? 200 : 502, $wantsJson);
'''

CONFIG_SAMPLE = r'''<?php
// Copier ce fichier en « contact-config.php » SUR L'HÉBERGEMENT et le compléter.
// Ne jamais l'envoyer par e-mail ni le publier (il contient un mot de passe).
return [
    'to'          => 'info@msi-prs.fr',      // destinataire principal (MSI)
    'copie'       => 'webaunet@gmail.com',   // copie séparée pour Web au Net ('' pour la supprimer)
    'from'       => 'contact@webaunet.com', // adresse e-mail OVH qui envoie (doit être la même que smtp_user)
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
# Adresse unique https://www.msi-prs.fr (y compris depuis l'ancienne adresse de test)
RewriteCond %{REQUEST_URI} !^/\.well-known/
RewriteCond %{HTTP_HOST} ^(msi-prs\.fr|msi\.webaunet\.com)$ [NC]
RewriteRule ^ https://www.msi-prs.fr%{REQUEST_URI} [L,R=301]
RewriteCond %{REQUEST_URI} !^/\.well-known/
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
    Header always set Strict-Transport-Security "max-age=31536000"
    Header always set Permissions-Policy "camera=(), microphone=(), geolocation=(), payment=()"
    Header always set Content-Security-Policy "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; form-action 'self'; frame-ancestors 'self'; base-uri 'self'; object-src 'none'"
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
