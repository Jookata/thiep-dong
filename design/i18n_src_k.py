# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 11 "phongbi" (phong bì sinh nhật: mở nắp, thiệp trượt lên, hoa nở). hb lấy lại từ mẫu Sinh nhật.
from i18n_src_f import BDAY,BK
from i18n_src_a import LANGS
_P={
'vi':('Một phong bì sinh nhật','{to} có một phong bì sinh nhật'),'en':('A birthday envelope','{to}, you have a birthday envelope'),
'fr':('Une enveloppe d’anniversaire','{to}, vous avez une enveloppe d’anniversaire'),'de':('Ein Geburtstagsbrief','{to}, du hast einen Geburtstagsbrief'),
'it':('Una busta di compleanno','{to}, hai una busta di compleanno'),'pl':('Urodzinowa koperta','{to}, masz urodzinową kopertę'),
'fi':('Syntymäpäiväkirje','{to}, sinulle on syntymäpäiväkirje'),'es':('Un sobre de cumpleaños','{to}, tienes un sobre de cumpleaños'),
'pt':('Um envelope de aniversário','{to}, você tem um envelope de aniversário'),'sk':('Narodeninová obálka','{to}, máš narodeninovú obálku'),
'ko':('생일 편지 봉투','{to}님, 생일 편지가 도착했어요'),'ja':('バースデーレター','{to}さん、バースデーレターが届いています'),
'zh':('生日信封','{to}，你收到一封生日信'),'zh-TW':('生日信封','{to}，你收到一封生日信'),
'th':('ซองจดหมายวันเกิด','{to} คุณมีซองจดหมายวันเกิด'),'ms':('Sampul hari lahir','{to}, anda ada sampul hari lahir')}
_H1={'vi':'Chạm vào phong bì để mở ra nhé!','en':'Tap the envelope to open it!','fr':'Touche l’enveloppe pour l’ouvrir !','de':'Tippe auf den Umschlag, um ihn zu öffnen!',
'it':'Tocca la busta per aprirla!','pl':'Dotknij koperty, aby ją otworzyć!','fi':'Kosketa kirjekuorta avataksesi sen!','es':'¡Toca el sobre para abrirlo!',
'pt':'Toque no envelope para abri-lo!','sk':'Dotkni sa obálky a otvor ju!','ko':'봉투를 눌러 열어 보세요!','ja':'封筒をタッチして開けてね！',
'zh':'点一点信封，把它打开吧！','zh-TW':'點一點信封，把它打開吧！','th':'แตะที่ซองจดหมายเพื่อเปิดดูเลย!','ms':'Ketik sampul itu untuk membukanya!'}
_H2={'vi':'Chạm tiếp vào phong bì để xem điều bất ngờ nhé!','en':'Tap the envelope again to see the surprise!','fr':'Touche encore l’enveloppe pour découvrir la surprise !',
'de':'Tippe noch einmal auf den Umschlag, um die Überraschung zu sehen!','it':'Tocca ancora la busta per scoprire la sorpresa!','pl':'Dotknij koperty jeszcze raz, aby zobaczyć niespodziankę!',
'fi':'Kosketa kirjekuorta uudelleen nähdäksesi yllätyksen!','es':'¡Toca el sobre otra vez para ver la sorpresa!','pt':'Toque no envelope de novo para ver a surpresa!',
'sk':'Dotkni sa obálky ešte raz a uvidíš prekvapenie!','ko':'봉투를 한 번 더 눌러 깜짝 선물을 확인해 보세요!','ja':'もう一度封筒をタッチして、サプライズを見てね！',
'zh':'再点一点信封，看看惊喜吧！','zh-TW':'再點一點信封，看看驚喜吧！','th':'แตะที่ซองจดหมายอีกครั้งเพื่อดูเซอร์ไพรส์เลย!','ms':'Ketik sampul itu sekali lagi untuk melihat kejutan!'}
PK=['title','titleTo','hb','hint1','hint2']
PHONGBI={L:[_P[L][0],_P[L][1],BDAY[L][BK.index('hb')],_H1[L],_H2[L]] for L in LANGS}
TPL_PHONGBI={
'vi':('Phong bì hoa nở','Mở phong bì, tấm thiệp trượt lên và những bông hoa nở rộ cùng lời chúc sinh nhật.'),
'en':('Blooming Envelope','Open the envelope: the card slides up and flowers bloom with your birthday wishes.'),
'fr':('Enveloppe en fleurs','Ouvrez l’enveloppe : la carte s’élève et les fleurs s’épanouissent avec vos vœux.'),
'de':('Blühender Umschlag','Öffne den Umschlag: die Karte gleitet hoch und Blumen erblühen mit deinen Wünschen.'),
'it':('Busta in fiore','Apri la busta: il biglietto sale e i fiori sbocciano con gli auguri.'),
'pl':('Koperta pełna kwiatów','Otwórz kopertę: kartka wysuwa się, a kwiaty rozkwitają razem z życzeniami.'),
'fi':('Kukkiva kirjekuori','Avaa kirjekuori: kortti nousee ja kukat puhkeavat kukkaan toivotusten kanssa.'),
'es':('Sobre en flor','Abre el sobre: la tarjeta sube y las flores se abren con tus deseos.'),
'pt':('Envelope em flor','Abra o envelope: o cartão sobe e as flores desabrocham com os votos.'),
'sk':('Obálka plná kvetov','Otvor obálku: pohľadnica sa vysunie a kvety rozkvitnú spolu s prianiami.'),
'ko':('꽃피는 편지 봉투','봉투를 열면 카드가 올라오고 꽃이 활짝 피며 생일 축하 메시지가 나타나요.'),
'ja':('花咲く封筒','封筒を開けるとカードが上がり、花が咲いてお祝いのメッセージが現れます。'),
'zh':('花开信封','打开信封，贺卡升起，鲜花绽放，生日祝福随之出现。'),
'zh-TW':('花開信封','打開信封，賀卡升起，鮮花綻放，生日祝福隨之出現。'),
'th':('ซองจดหมายดอกไม้บาน','เปิดซองจดหมาย การ์ดจะค่อย ๆ ยกขึ้นและดอกไม้บานพร้อมคำอวยพรวันเกิด'),
'ms':('Sampul Bunga Mekar','Buka sampul: kad naik perlahan dan bunga mekar bersama ucapan hari lahir.')}
