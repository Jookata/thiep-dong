# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 13 "tranhve" (Vẽ tranh chúc năm mới). title/titleTo/hb lấy lại từ mẫu newyear.
from i18n_src_a import LANGS
from i18n_src_i import NEWYEAR,YK2
_DRAW={'vi':'Dùng ngón tay vẽ lên bảng trắng nhé!','en':'Use your finger to paint on the blank canvas!','fr':'Peins avec ton doigt sur la toile blanche !',
'de':'Male mit dem Finger auf die weiße Leinwand!','it':'Dipingi con il dito sulla tela bianca!','pl':'Maluj palcem po białym płótnie!','fi':'Maalaa sormella tyhjälle kankaalle!',
'es':'¡Pinta con el dedo en el lienzo en blanco!','pt':'Pinte com o dedo na tela em branco!','sk':'Maľuj prstom na biele plátno!','ko':'손가락으로 하얀 캔버스에 그려 보세요!',
'ja':'指で白いキャンバスに絵を描いてね！','zh':'用手指在白色画布上画一画吧！','zh-TW':'用手指在白色畫布上畫一畫吧！','th':'ใช้นิ้วมือวาดลงบนผ้าใบสีขาวเลย!','ms':'Lukis dengan jari di atas kanvas putih!'}
_PRAISE={'vi':'Giống tranh của danh họa Van Gogh quá!','en':'It looks just like a painting by the great Van Gogh!','fr':'On dirait un tableau du grand Van Gogh !',
'de':'Das sieht aus wie ein Gemälde von Van Gogh!','it':'Sembra un dipinto del grande Van Gogh!','pl':'Wygląda jak obraz samego Van Gogha!','fi':'Aivan kuin Van Goghin maalaus!',
'es':'¡Parece un cuadro del gran Van Gogh!','pt':'Parece uma pintura do grande Van Gogh!','sk':'Vyzerá ako obraz samotného Van Gogha!','ko':'반 고흐의 그림 같아요!',
'ja':'ゴッホの絵みたい！','zh':'好像梵高的画作呀！','zh-TW':'好像梵谷的畫作呀！','th':'เหมือนภาพวาดของแวนโก๊ะเลย!','ms':'Seperti lukisan Van Gogh yang terkenal!'}
_TAP={'vi':'Chạm vào bức tranh để nhận lời chúc nhé!','en':'Tap the painting to get your wishes!','fr':'Touche le tableau pour découvrir tes vœux !',
'de':'Tippe auf das Bild, um deine Wünsche zu sehen!','it':'Tocca il dipinto per scoprire gli auguri!','pl':'Dotknij obrazu, aby zobaczyć życzenia!',
'fi':'Kosketa maalausta nähdäksesi toivotukset!','es':'¡Toca el cuadro para ver tus deseos!','pt':'Toque na pintura para ver os votos!','sk':'Dotkni sa obrazu a uvidíš priania!',
'ko':'그림을 눌러 새해 인사를 받아 보세요!','ja':'絵をタッチして、お祝いのメッセージを見てね！','zh':'点一点这幅画，收下祝福吧！','zh-TW':'點一點這幅畫，收下祝福吧！',
'th':'แตะที่ภาพวาดเพื่อรับคำอวยพรเลย!','ms':'Ketik lukisan itu untuk menerima ucapan!'}
TK=['title','titleTo','hb','draw','praise','tap']
TRANHVE={L:[NEWYEAR[L][0],NEWYEAR[L][1],NEWYEAR[L][YK2.index('hb')],_DRAW[L],_PRAISE[L],_TAP[L]] for L in LANGS}
TPL_TRANHVE={
'vi':('Vẽ tranh chúc Tết','Dùng ngón tay vẽ lên bảng trắng, bức tranh hiện ra rồi bay ra cùng pháo giấy và lời chúc năm mới.'),
'en':('Paint a New Year','Paint on the blank canvas with your finger: a painting appears, flies out with confetti and your New Year wishes.'),
'fr':('Tableau du Nouvel An','Peignez du doigt sur la toile blanche : un tableau apparaît, s’envole avec des confettis et vos vœux de bonne année.'),
'de':('Neujahrsgemälde','Male mit dem Finger auf die Leinwand: ein Gemälde erscheint, fliegt mit Konfetti heraus und bringt deine Neujahrswünsche.'),
'it':('Dipinto di Capodanno','Dipingi con il dito sulla tela bianca: appare un quadro che vola fuori con i coriandoli e gli auguri di buon anno.'),
'pl':('Obraz noworoczny','Maluj palcem po białym płótnie: pojawia się obraz, wylatuje z konfetti i noworocznymi życzeniami.'),
'fi':('Uudenvuoden maalaus','Maalaa sormella tyhjälle kankaalle: maalaus ilmestyy ja lentää esiin konfettien ja uudenvuoden toivotusten kanssa.'),
'es':('Cuadro de Año Nuevo','Pinta con el dedo en el lienzo en blanco: aparece un cuadro que sale volando con confeti y tus deseos de Año Nuevo.'),
'pt':('Quadro de Ano Novo','Pinte com o dedo na tela em branco: surge um quadro que voa com confete e seus votos de Ano Novo.'),
'sk':('Novoročný obraz','Maľuj prstom na biele plátno: objaví sa obraz, vyletí s konfetami a novoročnými prianiami.'),
'ko':('새해 그림 그리기','손가락으로 하얀 캔버스에 그리면 그림이 나타나 색종이와 함께 날아오르며 새해 인사를 전해요.'),
'ja':('新年のお絵かき','指で白いキャンバスに描くと絵が現れ、紙吹雪と新年のメッセージと一緒に飛び出します。'),
'zh':('新年画作','用手指在白色画布上涂一涂，画作浮现，伴着彩纸飞出，送上新年祝福。'),
'zh-TW':('新年畫作','用手指在白色畫布上塗一塗，畫作浮現，伴著彩紙飛出，送上新年祝福。'),
'th':('วาดภาพปีใหม่','ใช้นิ้ววาดบนผ้าใบสีขาว ภาพจะปรากฏและลอยออกมาพร้อมกระดาษสีและคำอวยพรปีใหม่'),
'ms':('Lukisan Tahun Baru','Lukis dengan jari di atas kanvas putih: lukisan muncul, terbang keluar bersama konfeti dan ucapan Tahun Baru.')}
