# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 14 "tranhnoel" (Vẽ tranh chúc Giáng sinh). title/titleTo lấy từ mẫu korea, hb = phần trước {to} của câu chúc Giáng sinh; draw/praise/tap lấy từ mẫu tranhve.
from i18n_src_a import LANGS
from i18n_src_j import KOREA
from i18n_src_m import TRANHVE,TK
TK2=['title','titleTo','hb','draw','praise','tap']
TRANHNOEL={L:[KOREA[L][0],KOREA[L][1],KOREA[L][2].split('{to}')[0].strip(),TRANHVE[L][TK.index('draw')],TRANHVE[L][TK.index('praise')],TRANHVE[L][TK.index('tap')]] for L in LANGS}
TPL_TRANHNOEL={
'vi':('Vẽ tranh chúc Giáng sinh','Dùng ngón tay vẽ lên bảng trắng, bức tranh Noel hiện ra rồi bay ra cùng pháo giấy và lời chúc Giáng sinh.'),
'en':('Paint a Christmas','Paint on the blank canvas with your finger: a Christmas painting appears, flies out with confetti and your Christmas wishes.'),
'fr':('Tableau de Noël','Peignez du doigt sur la toile blanche : un tableau de Noël apparaît, s’envole avec des confettis et vos vœux de Noël.'),
'de':('Weihnachtsgemälde','Male mit dem Finger auf die Leinwand: ein Weihnachtsbild erscheint, fliegt mit Konfetti heraus und bringt deine Weihnachtswünsche.'),
'it':('Dipinto di Natale','Dipingi con il dito sulla tela bianca: appare un quadro natalizio che vola fuori con i coriandoli e gli auguri di Natale.'),
'pl':('Obraz świąteczny','Maluj palcem po białym płótnie: pojawia się świąteczny obraz, wylatuje z konfetti i życzeniami bożonarodzeniowymi.'),
'fi':('Joulumaalaus','Maalaa sormella tyhjälle kankaalle: jouluinen maalaus ilmestyy ja lentää esiin konfettien ja joulutoivotusten kanssa.'),
'es':('Cuadro de Navidad','Pinta con el dedo en el lienzo en blanco: aparece un cuadro navideño que sale volando con confeti y tus deseos de Navidad.'),
'pt':('Quadro de Natal','Pinte com o dedo na tela em branco: surge um quadro natalino que voa com confete e seus votos de Natal.'),
'sk':('Vianočný obraz','Maľuj prstom na biele plátno: objaví sa vianočný obraz, vyletí s konfetami a vianočnými prianiami.'),
'ko':('크리스마스 그림 그리기','손가락으로 하얀 캔버스에 그리면 크리스마스 그림이 나타나 색종이와 함께 날아오르며 인사를 전해요.'),
'ja':('クリスマスのお絵かき','指で白いキャンバスに描くとクリスマスの絵が現れ、紙吹雪とメッセージと一緒に飛び出します。'),
'zh':('圣诞画作','用手指在白色画布上涂一涂，圣诞画作浮现，伴着彩纸飞出，送上圣诞祝福。'),
'zh-TW':('聖誕畫作','用手指在白色畫布上塗一塗，聖誕畫作浮現，伴著彩紙飛出，送上聖誕祝福。'),
'th':('วาดภาพคริสต์มาส','ใช้นิ้ววาดบนผ้าใบสีขาว ภาพคริสต์มาสจะปรากฏและลอยออกมาพร้อมกระดาษสีและคำอวยพร'),
'ms':('Lukisan Krismas','Lukis dengan jari di atas kanvas putih: lukisan Krismas muncul, terbang keluar bersama konfeti dan ucapan Krismas.')}
