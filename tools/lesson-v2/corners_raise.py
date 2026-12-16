# -*- coding: utf-8 -*-
"""تعظيم النصّ الشرعيّ في صور الأركان: البطاقات على حامل لا مفرودة على المفرش. python -X utf8 tools/lesson-v2/corners_raise.py
الأصل من نسخة ما قبل التعديل (B0)، فتكرار التشغيل لا يراكم شيئًا."""
from acts_raise import *
B0 = '83e3f59b'; ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); C = 'assets/arkan-img/'
src = lambda p: np.array(Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'{B0}:{p}'], cwd=ROOT))).convert('RGB'))
jpg = lambda im, p: Image.fromarray(im).save(os.path.join(ROOT, p), quality=90)
def main():
    # المسكن، اليوم الخامس، فنوني: «بسم الله» وأختاها قائمة في حامل
    jpg(rail(src(C + 'mk-d5-fann-v2.jpg'), 58, 632, 942, 680, 14), C + 'mk-d5-fann-v2.jpg')
    # المسكن: بِزل الأسماء الثلاثة، كلّ اسم على رفّ
    im = src(C + 'mk-bizl-asma.jpg')
    for q in ((176, 258, 826, 292, 0), (170, 444, 836, 480, 0), (152, 646, 850, 688, 14)): im = rail(im, *q)
    jpg(im, C + 'mk-bizl-asma.jpg')
    # الليل والنهار: بطاقتا المقطعين ٤ و٥ في مكانيهما على الحامل بدل المفرش
    o = src(C + 'ln-tartib-maqati.jpg'); im = o.copy(); Q = {458: [(907, 529), (1083, 529), (1103, 714), (915, 714)], 296: [(695, 529), (870, 529), (880, 714), (690, 714)]}
    # المسح: لون المفرش من حول البطاقتين، ونسيجه من رقعة نظيفة أسفلهما
    M = np.zeros((900, 1200), np.uint8); [cv2.fillPoly(M, [np.int32(q)], 255) for q in Q.values()]; M = cv2.dilate(M, np.ones((33, 33), np.uint8))
    lo = cv2.inpaint(cv2.resize(cv2.GaussianBlur(o, (0, 0), 3), (300, 225), interpolation=cv2.INTER_AREA), np.uint8(cv2.resize(M, (300, 225)) > 0) * 255, 5, cv2.INPAINT_TELEA); lo = cv2.GaussianBlur(cv2.resize(lo, (1200, 900), interpolation=cv2.INTER_CUBIC).astype(np.float32), (0, 0), 14)
    t = o[745:885, 300:900].astype(np.float32); t -= cv2.GaussianBlur(t, (0, 0), 12); t = np.concatenate([t, t[::-1]], 0); t = np.tile(np.concatenate([t, t[:, ::-1]], 1), (4, 1, 1))[:900, :1200]
    k = cv2.GaussianBlur(M.astype(np.float32) / 255, (0, 0), 6)[..., None]; im = np.uint8(np.clip(o * (1 - k) + (lo + t) * k, 0, 255))
    for x, q in Q.items():
        t = cv2.warpPerspective(o, cv2.getPerspectiveTransform(np.float32(q), np.float32([(0, 0), (155, 0), (155, 189), (0, 189)])), (155, 189), flags=cv2.INTER_AREA); im = card(im, x, 236, x + 155, 425, t, 12)
    jpg(im, C + 'ln-tartib-maqati.jpg')
    # العائلة، قال رسولي ٢: عناوين خصال الحديث قائمة في حامل فوق الصواني
    put(rail(get('qal-rasuli-lesson2', B0), 252, 222, 1142, 258, 0), 'qal-rasuli-lesson2')
    # مصغّرة «أدب واقتداء ٣» من صورة النشاط الحاليّة
    Image.open(f'{A}am-adab-lesson3.webp').convert('RGB').resize((400, 300), Image.LANCZOS).save(os.path.join(ROOT, 'assets/lesson-v2/unit/am/adab-lesson3.webp'), quality=86, method=6)
if __name__ == '__main__': main()
