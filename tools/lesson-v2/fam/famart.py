# -*- coding: utf-8 -*-
"""صور كلمات «نعمة العائلة» ورسومها، يشترك فيها markaz_cards.py وlesson_cards.py."""
from markazkit import *
# ───── رسوم كلماتٍ لا صورة لها عندنا
DRAW = {
 'وَتَد': '<path d="M40 14H60L57 74 50 94 43 74Z" fill="#B98247"/><path d="M50 14H60L57 74 50 94Z" fill="#9C6A36"/><rect x="35" y="8" width="30" height="9" rx="3" fill="#8A5A2B"/><path d="M41 30H59M41.500 36H58.500" stroke="#EADBC0" stroke-width="3"/><path d="M58 33Q76 26 96 8" stroke="#CBB68F" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M4 78Q28 70 50 76T96 76V92Q50 100 4 92Z" fill="#A9C27B"/>',
 'مَوْز': '<path d="M52 12C46 40 32 58 10 68c-3 2-2 6 2 7 32 6 58-18 52-60Z" fill="#F2C53D"/><path d="M56 12C58 44 48 66 28 80c-3 3 0 7 4 6C64 80 80 50 68 13Z" fill="#F7D65A"/><path d="M62 12C72 44 70 68 56 86c-2 4 2 7 6 4C88 72 92 40 72 11Z" fill="#EDB92E"/><path d="M50 5H70L74 16Q62 20 50 15Z" fill="#7A5A2B"/>',
 'دَلْو': '<path d="M18 34C18 0 82 0 82 34" fill="none" stroke="#7C8A94" stroke-width="4"/><path d="M14 34H86L76 88Q50 97 24 88Z" fill="#4F9BB5"/><path d="M60 34H86L76 88Q68 91 60 92Z" fill="#3E839B"/><ellipse cx="50" cy="34" rx="36" ry="8" fill="#2F6A7E"/><ellipse cx="50" cy="36" rx="31" ry="5" fill="#BFE3EE"/>',
 'شَمْعَة': '<path d="M50 6C62 20 62 34 50 36 38 34 38 20 50 6Z" fill="#F39A2D"/><path d="M50 17C56 25 56 32 50 33 44 32 44 25 50 17Z" fill="#FBE08A"/><path d="M50 33V44" stroke="#4A3A2C" stroke-width="2.4"/><rect x="38" y="42" width="24" height="42" rx="3" fill="#FFF6E2" stroke="#E4D3B2"/><path d="M38 50Q42 58 45 48T52 52 62 47V44Q50 38 38 44Z" fill="#F4E4C1"/><path d="M22 82H78L70 93H30Z" fill="#B98247"/>',
 'حَدِيث': '<path d="M16 10H76a6 6 0 0 1 6 6V90H22a8 8 0 0 1-8-8V12Z" fill="#2E6B57"/><path d="M22 78H82V90H22a6 6 0 0 1 0-12Z" fill="#F6EFDD"/><path d="M24 82H82M24 86H82" stroke="#D8CBAA" stroke-width="1"/><rect x="24" y="18" width="50" height="52" rx="3" fill="none" stroke="#D9B35A" stroke-width="2"/><text x="49" y="50" font-size="17" text-anchor="middle" fill="#F3DFA9" style="font-family:Amiri,serif;font-weight:700">الحديث</text>'}
IMG = {'ثَوْب': 'thawb', 'وَرَقَة': 'waraqa', 'وَرْدَة': 'zahra', 'شَمْس': 'shams', 'شَجَرَة': 'shajara'}
leaf2 = f'<span class="tw">' + f'<img src="{W}waraqa.jpg" alt="">'*2 + '</span>'
im = lambda w: leaf2 if w == 'مِثْل' else svg(DRAW[w], '', w) if w in DRAW else f'<img src="{W}{IMG[w]}.jpg" alt="{w}">'
pw_ = lambda w, h=None: im(w) + f'<h2>{h or w}</h2>'
