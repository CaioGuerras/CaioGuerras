#!/usr/bin/env python3
"""Gera os SVGs do perfil (assets/). Só biblioteca padrão: python3 fonte/gerar_svgs.py

Cores: tokens do Heisuca (Shikkoku, Hisui, Sumi, selo 朱) e, no cartão da AllDevs, as cores do site dela.
Movimento: só no banner, uma vez, e desligado com prefers-reduced-motion.
"""
from pathlib import Path

SAIDA = Path(__file__).resolve().parent.parent / "assets"
SERIF = "'Noto Serif JP','Hiragino Mincho ProN','Yu Mincho',Georgia,serif"
SANS = "'Inter','Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

TEMAS = {
    "dark": dict(fundo="#0F0D13", linha="#2A2733", nome="#EAE8EE", sub="#ABA7B2", acento="#B8ADDE", selo="#C84127"),
    "light": dict(fundo="#F8F6EF", linha="#E2DED2", nome="#1C1B19", sub="#5E5A50", acento="#276C4F", selo="#C3381C"),
}

MOVIMENTO = """
  .n{animation:sobe .9s cubic-bezier(.2,.7,.2,1) both}
  .t{animation:sobe .9s cubic-bezier(.2,.7,.2,1) .25s both}
  .b{transform-origin:50% 100%;animation:cresce .7s cubic-bezier(.2,.7,.2,1) .1s both}
  .s{transform-origin:1150px 150px;animation:carimbo .45s cubic-bezier(.3,1.4,.5,1) .9s both}
  @keyframes sobe{from{opacity:0;transform:translateY(14px)}}
  @keyframes cresce{from{transform:scaleY(0)}}
  @keyframes carimbo{from{opacity:0;transform:scale(1.35)}}
  @media (prefers-reduced-motion:reduce){.n,.t,.b,.s{animation:none}}
"""


def banner(tema):
    c = TEMAS[tema]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="300" viewBox="0 0 1280 300" role="img" aria-label="Caio Guerras, cofundador da AllDevs">
<style>{MOVIMENTO}</style>
  <rect x="0.5" y="0.5" width="1279" height="299" rx="18" fill="{c['fundo']}" stroke="{c['linha']}"/>
  <rect class="b" x="96" y="88" width="3" height="124" fill="{c['acento']}"/>
  <text class="n" x="128" y="158" font-family="{SERIF}" font-size="68" letter-spacing="1" fill="{c['nome']}">Caio Guerras</text>
  <text class="t" x="131" y="204" font-family="{SANS}" font-size="21" letter-spacing="4" fill="{c['sub']}">COFUNDADOR DA ALLDEVS · APPS · AUTOMAÇÃO COM IA</text>
  <g class="s">
    <rect x="1104" y="104" width="92" height="92" rx="10" fill="{c['selo']}"/>
    <text x="1150" y="164" text-anchor="middle" font-family="{SERIF}" font-size="38" font-weight="700" fill="#FFF8F0">CG</text>
  </g>
</svg>
"""


def alldevs():
    servicos = ["Sites", "Landing pages", "Apps", "Bots", "MVPs", "Automações"]
    x, chips = 72, []
    for s in servicos:
        w = 22 + len(s) * 11.5
        chips.append(f'<rect x="{x}" y="196" width="{w:.0f}" height="40" rx="20" fill="none" stroke="#3A3A55"/>'
                     f'<text x="{x + w / 2:.0f}" y="222" text-anchor="middle" font-family="{SANS}" font-size="18" fill="#C9C9DA">{s}</text>')
        x += w + 12
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="280" viewBox="0 0 1280 280" role="img" aria-label="AllDevs: estúdio de produto digital. Sites, landing pages, apps, bots, MVPs e automações. all.dev.br">
  <defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#9D6BF0"/><stop offset="1" stop-color="#FB923C"/></linearGradient>
  <radialGradient id="luz" cx="1" cy="0" r="1"><stop offset="0" stop-color="#7C3AED" stop-opacity=".28"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></radialGradient></defs>
  <rect x="0.5" y="0.5" width="1279" height="279" rx="18" fill="#0A0A0F" stroke="#26263A"/>
  <rect x="0.5" y="0.5" width="1279" height="279" rx="18" fill="url(#luz)"/>
  <text x="72" y="74" font-family="{SANS}" font-size="17" font-weight="600" letter-spacing="5" fill="#9D6BF0">COFUNDADOR</text>
  <text x="70" y="146" font-family="'Syne',{SANS}" font-size="72" font-weight="800" fill="url(#g)">AllDevs</text>
  <text x="402" y="144" font-family="{SANS}" font-size="26" fill="#EEEEF5">estúdio de produto digital</text>
  {''.join(chips)}
  <text x="1208" y="74" text-anchor="end" font-family="'JetBrains Mono',ui-monospace,monospace" font-size="20" fill="#FB923C">all.dev.br →</text>
</svg>
"""


def icone(nome, desenho, rotulo):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" role="img" aria-label="{rotulo}">
  <rect x="1" y="1" width="126" height="126" rx="30" fill="#0F0D13" stroke="#2A2733" stroke-width="2"/>
{desenho}
</svg>
"""


LILAS, OURO, SELO = "#B8ADDE", "#DCB875", "#C84127"
ICONES = {
    "heisuca": ("Heisuca: player",
                f'  <path d="M50 38 L92 64 L50 90 Z" fill="{LILAS}" stroke="{LILAS}" stroke-width="8" stroke-linejoin="round"/>\n'
                f'  <rect x="90" y="88" width="14" height="14" rx="3" fill="{SELO}"/>'),
    "cgflix": ("CGFLIX: servidor de mídia",
               "\n".join(f'  <rect x="34" y="{y}" width="60" height="18" rx="5" fill="none" stroke="{LILAS}" stroke-width="4"/>'
                         f'<circle cx="46" cy="{y + 9}" r="3" fill="{LILAS}"/>' for y in (34, 55, 76))),
    "sistemas": ("Sistemas para empresas",
                 f'  <rect x="38" y="32" width="52" height="66" rx="8" fill="none" stroke="{OURO}" stroke-width="4"/>\n'
                 f'  <rect x="52" y="26" width="24" height="12" rx="4" fill="#0F0D13" stroke="{OURO}" stroke-width="4"/>\n'
                 f'  <path d="M50 66 l9 9 l18 -20" fill="none" stroke="{OURO}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'),
    "ia": ("Automação com IA",
           f'  <path d="M64 36 L38 84 L90 84 Z" fill="none" stroke="#4A4458" stroke-width="3"/>\n'
           f'  <circle cx="38" cy="84" r="10" fill="{LILAS}"/><circle cx="90" cy="84" r="10" fill="{LILAS}"/>\n'
           f'  <circle cx="64" cy="36" r="11" fill="{SELO}"/>'),
}


def paleta():
    cores = [("漆黒", "Shikkoku", "#0F0D13", "#B8ADDE", "#EAE8EE"),
             ("翡翠", "Hisui", "#F8F6EF", "#276C4F", "#1C1B19"),
             ("墨", "Sumi", "#000000", "#DCB875", "#EAE8EE")]
    blocos = []
    for i, (kanji, nome, fundo, acento, texto) in enumerate(cores):
        x = 24 + i * 336
        blocos.append(f'<rect x="{x}" y="24" width="320" height="152" rx="14" fill="{fundo}" stroke="#2A2733"/>'
                      f'<rect x="{x + 28}" y="52" width="40" height="6" rx="3" fill="{acento}"/>'
                      f'<text x="{x + 28}" y="118" font-family="{SERIF}" font-size="40" fill="{texto}">{kanji}</text>'
                      f'<text x="{x + 28}" y="152" font-family="{SANS}" font-size="17" letter-spacing="3" fill="{texto}" opacity=".75">{nome.upper()}</text>'
                      f'<text x="{x + 292}" y="152" text-anchor="end" font-family="ui-monospace,monospace" font-size="15" fill="{acento}">{acento}</text>')
    blocos.append(f'<rect x="1032" y="24" width="224" height="152" rx="14" fill="#0F0D13" stroke="#2A2733"/>'
                  f'<rect x="1112" y="50" width="64" height="64" rx="8" fill="{SELO}"/>'
                  f'<text x="1144" y="96" text-anchor="middle" font-family="{SERIF}" font-size="36" font-weight="700" fill="#FFF8F0">朱</text>'
                  f'<text x="1144" y="152" text-anchor="middle" font-family="{SANS}" font-size="17" letter-spacing="3" fill="#ABA7B2">SELO</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="200" viewBox="0 0 1280 200" role="img" aria-label="Paleta do Heisuca: Shikkoku, Hisui e Sumi, com o selo 朱">
  {''.join(blocos)}
</svg>
"""


def main():
    SAIDA.mkdir(exist_ok=True)
    arquivos = {f"banner-{t}.svg": banner(t) for t in TEMAS}
    arquivos["alldevs.svg"] = alldevs()
    arquivos["paleta.svg"] = paleta()
    for nome, (rotulo, desenho) in ICONES.items():
        arquivos[f"icone-{nome}.svg"] = icone(nome, desenho, rotulo)
    for nome, conteudo in arquivos.items():
        (SAIDA / nome).write_text(conteudo, encoding="utf-8")
        print(nome)


if __name__ == "__main__":
    main()
