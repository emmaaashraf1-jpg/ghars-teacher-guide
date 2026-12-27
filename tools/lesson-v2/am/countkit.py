# -*- coding: utf-8 -*-
"""مشتركٌ بين لقاءات «العدد كذا»: بطاقات العدّ ولوح «عشرة ووحدات»."""
from markazkit import *
from cardkit import CO
ball = lambda P_, k: f'<article><svg class="bl14" viewBox="0 0 180 120" role="img" aria-label="{num(len(P_))}">' + ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{k}"/>' for x, y in P_) + '</svg></article>'
gr = lambda *R_: [(180/2 + 28*(i - (n-1)/2), 60 + 28*(j - (len(R_)-1)/2)) for j, n in enumerate(R_) for i in range(n)]
def tenand(k, w):   # عشر خاناتٍ في إطار، وk خاناتٍ منفصلة، ومكان بطاقة العدد
    x0 = 105 - 36*k/2 + 1
    return page(''.join(f'<rect x="{20+34*(i%5)}" y="{48+34*(i//5)}" width="34" height="34" fill="#fff" stroke="{CO[0]}" stroke-width="1"/>' for i in range(10)) + ''.join(f'<rect x="{x0+36*i:g}" y="140" width="34" height="34" rx="3" fill="#fff" stroke="#2E6E8C" stroke-width="1" stroke-dasharray="3 2"/>' for i in range(k)) +
        f'<text class="tl" x="105" y="38" text-anchor="middle" font-size="11">عشرة</text><text class="tl" x="105" y="190" text-anchor="middle" font-size="11">{w}</text><rect x="62" y="206" width="86" height="66" rx="4" fill="none" stroke="#8C8279" stroke-width=".8" stroke-dasharray="4 3"/>')
