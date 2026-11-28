# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 17 "bongbay" (thiệp sinh nhật bóng bay: bìa hoa ly, mở ra bầu trời, pháo giấy, bóng bay bay lên, hoa nở góc). hint từ newyear, hb từ birthday.
from i18n_src_a import LANGS
from i18n_src_i import NEWYEAR,YK2
from i18n_src_f import BDAY,BK
_T={'vi':('Thiệp sinh nhật bóng bay','{to} có một thiệp sinh nhật bóng bay'),'en':('Birthday Balloons Card','{to}, you have a birthday balloons card'),
'fr':('Carte d’anniversaire aux ballons','{to}, vous avez une carte d’anniversaire aux ballons'),'de':('Geburtstagskarte mit Luftballons','{to}, du hast eine Geburtstagskarte mit Luftballons'),
'it':('Biglietto di compleanno coi palloncini','{to}, hai un biglietto di compleanno coi palloncini'),'pl':('Urodzinowa kartka z balonami','{to}, masz urodzinową kartkę z balonami'),
'fi':('Syntymäpäiväkortti ilmapalloilla','{to}, sinulle on syntymäpäiväkortti ilmapalloilla'),'es':('Tarjeta de cumpleaños con globos','{to}, tienes una tarjeta de cumpleaños con globos'),
'pt':('Cartão de aniversário com balões','{to}, você tem um cartão de aniversário com balões'),'sk':('Narodeninová pohľadnica s balónmi','{to}, máš narodeninovú pohľadnicu s balónmi'),
'ko':('풍선 생일 카드','{to}님, 풍선 생일 카드가 도착했어요'),'ja':('バルーンのバースデーカード','{to}さん、バルーンのバースデーカードが届いています'),
'zh':('气球生日贺卡','{to}，你收到一张气球生日贺卡'),'zh-TW':('氣球生日賀卡','{to}，你收到一張氣球生日賀卡'),
'th':('การ์ดวันเกิดลูกโป่ง','{to} คุณมีการ์ดวันเกิดลูกโป่ง'),'ms':('Kad hari lahir belon','{to}, anda ada kad hari lahir belon')}
BV=['title','titleTo','hint','hb']
BONGBAY={L:[_T[L][0],_T[L][1],NEWYEAR[L][YK2.index('hint')],BDAY[L][BK.index('hb')]] for L in LANGS}
TPL_BONGBAY={
'vi':('Bóng bay sinh nhật','Mở thiệp trên nền hoa ly, pháo giấy nổ, bóng bay nhiều màu bay lên cùng hoa nở và lời chúc sinh nhật.'),
'en':('Birthday Balloons','Open the card: confetti bursts, colorful balloons float up and flowers bloom with your birthday wishes.'),
'fr':('Ballons d’anniversaire','Ouvrez la carte : confettis, ballons colorés qui s’envolent et fleurs qui s’épanouissent avec vos vœux.'),
'de':('Geburtstagsballons','Öffne die Karte: Konfetti, bunte Luftballons steigen auf und Blumen erblühen mit deinen Wünschen.'),
'it':('Palloncini di compleanno','Apri il biglietto: coriandoli, palloncini colorati che salgono e fiori che sbocciano con gli auguri.'),
'pl':('Urodzinowe balony','Otwórz kartkę: konfetti, kolorowe balony unoszą się, a kwiaty rozkwitają razem z życzeniami.'),
'fi':('Syntymäpäiväilmapallot','Avaa kortti: konfetti, värikkäät ilmapallot nousevat ja kukat puhkeavat kukkaan toivotusten kanssa.'),
'es':('Globos de cumpleaños','Abre la tarjeta: confeti, globos de colores que suben y flores que se abren con tus deseos.'),
'pt':('Balões de aniversário','Abra o cartão: confete, balões coloridos que sobem e flores que desabrocham com os votos.'),
'sk':('Narodeninové balóny','Otvor pohľadnicu: konfety, farebné balóny stúpajú a kvety rozkvitnú spolu s prianiami.'),
'ko':('생일 풍선','카드를 열면 색종이가 터지고 알록달록 풍선이 떠오르며 꽃이 피어나요.'),
'ja':('バースデーバルーン','カードを開くと紙吹雪が舞い、カラフルな風船が昇り、花が咲いてお祝いのメッセージが現れます。'),
'zh':('生日气球','打开贺卡，彩纸飞扬，彩色气球升起，鲜花绽放，送上生日祝福。'),
'zh-TW':('生日氣球','打開賀卡，彩紙飛揚，彩色氣球升起，鮮花綻放，送上生日祝福。'),
'th':('ลูกโป่งวันเกิด','เปิดการ์ด กระดาษสีระเบิด ลูกโป่งหลากสีลอยขึ้นและดอกไม้บานพร้อมคำอวยพรวันเกิด'),
'ms':('Belon Hari Lahir','Buka kad: confetti meletup, belon berwarna-warni terapung naik dan bunga mekar dengan ucapan hari lahir.')}
