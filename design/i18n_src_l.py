# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 12 "bocausn" (Bồ câu ngậm phong bì, lật thiệp, chạm nến, pháo giấy, hoa viền). title/hb/env lấy lại từ mẫu phongbi.
from i18n_src_k import PHONGBI,PK,_H1
from i18n_src_a import LANGS
_BIRD={'vi':'Chạm vào tấm thiệp chú chim đang ngậm nhé!','en':'Tap the card the bird is holding!','fr':'Touche la carte que l’oiseau tient dans son bec !',
'de':'Tippe auf die Karte im Schnabel des Vogels!','it':'Tocca il biglietto che l’uccellino tiene nel becco!','pl':'Dotknij kartki, którą ptak trzyma w dziobie!',
'fi':'Kosketa korttia, jota lintu pitää nokassaan!','es':'¡Toca la tarjeta que lleva el pájaro en el pico!','pt':'Toque no cartão que o pássaro leva no bico!',
'sk':'Dotkni sa pohľadnice, ktorú vták drží v zobáku!','ko':'새가 물고 있는 카드를 눌러 보세요!','ja':'鳥がくわえているカードをタッチしてね！',
'zh':'点一点小鸟衔着的贺卡吧！','zh-TW':'點一點小鳥銜著的賀卡吧！','th':'แตะที่การ์ดที่นกคาบมาเลย!','ms':'Ketik kad yang dibawa burung itu!'}
_FLAME={'vi':'Chạm vào ngọn nến đang cháy nhé!','en':'Tap the burning candle!','fr':'Touche la bougie allumée !','de':'Tippe auf die brennende Kerze!',
'it':'Tocca la candelina accesa!','pl':'Dotknij płonącej świeczki!','fi':'Kosketa palavaa kynttilää!','es':'¡Toca la vela encendida!','pt':'Toque na vela acesa!',
'sk':'Dotkni sa horiacej sviečky!','ko':'타오르는 촛불을 눌러 보세요!','ja':'燃えるキャンドルをタッチしてね！','zh':'点一点燃烧的蜡烛吧！','zh-TW':'點一點燃燒的蠟燭吧！',
'th':'แตะที่เทียนที่กำลังลุกไหม้เลย!','ms':'Ketik lilin yang menyala itu!'}
_COV={'vi':'Chạm vào tấm thiệp để mở ra nhé!','en':'Tap the card to open it!','fr':'Touche la carte pour l’ouvrir !','de':'Tippe auf die Karte, um sie zu öffnen!',
'it':'Tocca il biglietto per aprirlo!','pl':'Dotknij kartki, aby ją otworzyć!','fi':'Kosketa korttia avataksesi sen!','es':'¡Toca la tarjeta para abrirla!',
'pt':'Toque no cartão para abri-lo!','sk':'Dotkni sa pohľadnice a otvor ju!','ko':'카드를 눌러 열어 보세요!','ja':'カードをタッチして開けてね！',
'zh':'点一点贺卡，把它打开吧！','zh-TW':'點一點賀卡，把它打開吧！','th':'แตะที่การ์ดเพื่อเปิดดูเลย!','ms':'Ketik kad itu untuk membukanya!'}
SK2=['title','titleTo','hb','bird','env','flame']
BOCAUSN={L:[PHONGBI[L][0],PHONGBI[L][1],PHONGBI[L][PK.index('hb')],_BIRD[L],_COV[L],_FLAME[L]] for L in LANGS}
TPL_BOCAUSN={
'vi':('Bồ câu mừng sinh nhật','Bồ câu ngậm phong bì bay đến, mở thiệp, chạm ngọn nến để pháo giấy nổ rồi hoa nở quanh lời chúc.'),
'en':('Birthday Dove','A dove brings an envelope: open the card, touch the candle for a confetti pop and flowers around your wishes.'),
'fr':('Colombe d’anniversaire','Une colombe apporte une enveloppe : ouvrez la carte, touchez la bougie, les confettis éclatent et des fleurs encadrent vos vœux.'),
'de':('Geburtstagstaube','Eine Taube bringt einen Umschlag: öffne die Karte, tippe auf die Kerze, Konfetti knallt und Blumen umrahmen deine Wünsche.'),
'it':('Colomba di compleanno','Una colomba porta una busta: apri il biglietto, tocca la candelina, scoppiano i coriandoli e i fiori incorniciano gli auguri.'),
'pl':('Urodzinowy gołąb','Gołąb przynosi kopertę: otwórz kartkę, dotknij świeczki, wybuchnie konfetti, a kwiaty ozdobią życzenia.'),
'fi':('Syntymäpäiväkyyhky','Kyyhky tuo kirjekuoren: avaa kortti, kosketa kynttilää, konfetti räjähtää ja kukat kehystävät toivotukset.'),
'es':('Paloma de cumpleaños','Una paloma trae un sobre: abre la tarjeta, toca la vela, estalla el confeti y las flores enmarcan tus deseos.'),
'pt':('Pomba de aniversário','Uma pomba traz um envelope: abra o cartão, toque na vela, o confete explode e flores emolduram os votos.'),
'sk':('Narodeninový holub','Holubica prinesie obálku: otvor pohľadnicu, dotkni sa sviečky, vybuchne konfety a kvety zarámujú priania.'),
'ko':('생일 비둘기','비둘기가 봉투를 물고 와요. 카드를 열고 촛불을 누르면 색종이가 터지고 꽃이 축하 메시지를 감싸요.'),
'ja':('バースデーのハト','ハトが封筒を運んできます。カードを開いてキャンドルをタッチすると紙吹雪が舞い、花がお祝いを囲みます。'),
'zh':('生日鸽子','小鸽子衔来信封，打开贺卡，点一点蜡烛，彩纸绽放，鲜花环绕祝福。'),
'zh-TW':('生日鴿子','小鴿子銜來信封，打開賀卡，點一點蠟燭，彩紙綻放，鮮花環繞祝福。'),
'th':('นกพิราบวันเกิด','นกพิราบคาบซองจดหมายมา เปิดการ์ด แตะเทียน กระดาษสีจะพุ่งออกมา แล้วดอกไม้ล้อมคำอวยพร'),
'ms':('Merpati Hari Lahir','Merpati membawa sampul: buka kad, ketik lilin, konfeti meletup dan bunga mengelilingi ucapan.')}
