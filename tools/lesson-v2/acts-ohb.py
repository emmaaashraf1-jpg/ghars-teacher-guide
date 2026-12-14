"""صورة نشاط «أحبّك ربّي» ٢: نشاطه «مشاهدة مقاطع الرحمة»، وصورته كانت مكرّرة من بطاقات اللقاء الأول.
الخلفيّة المولَّدة المعتمدة (شاشة وسمّاعة وحامل بطاقة) + طائر وعشّه داخل الشاشة؛ واسم الله نصّ فوق البطاقة في build.py."""
from PIL import Image, ImageOps, ImageDraw
im=Image.open('assets/lesson-v2/act/base/screen.webp').convert('RGB')
p=ImageOps.fit(Image.open('assets/cards/mk-nest.jpg').convert('RGB'),(588,394),Image.LANCZOS,centering=(.5,.4))
m=Image.new('L',(588*4,394*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,588*4-1,394*4-1),24,fill=255)
im.paste(p,(385,364),m.resize((588,394),Image.LANCZOS))
im.resize((1200,900),Image.LANCZOS).save('assets/lesson-v2/act/amn-ohb-lesson2.webp','WEBP',quality=88,method=6)
