# Collects v2ray configs from public Telegram channels and writes sub.txt (base64)
import re, html, base64, urllib.request
CH = [l.strip() for l in open('channels.txt') if l.strip() and not l.startswith('#')]
PAT = re.compile(r'(?:vmess|vless|trojan|ss|hysteria2|hy2|tuic)://[^\s<>"\']+')
seen, out = set(), []
for ch in CH:
    try:
        req = urllib.request.Request(f'https://t.me/s/{ch}', headers={'User-Agent': 'Mozilla/5.0'})
        page = urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'ignore')
    except Exception as e:
        print(ch, 'error', e); continue
    found = [html.unescape(x).rstrip('.,)') for x in PAT.findall(page)]
    found.reverse()  # newest first
    n = 0
    for c in found:
        if c not in seen:
            seen.add(c); out.append(c); n += 1
    print(ch, n)
out = out[:400]
open('sub.txt', 'w').write(base64.b64encode('\n'.join(out).encode()).decode())
open('plain.txt', 'w').write('\n'.join(out))
print('total', len(out))
