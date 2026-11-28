# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 16 "tetviet" (thiệp Tết Việt Nam: bìa đỏ viền vàng, lật trang, pháo hoa dưới chữ). hint/hb lấy từ mẫu newyear.
from i18n_src_a import LANGS
from i18n_src_i import NEWYEAR,YK2
_T={'vi':('Thiệp Tết Việt Nam','{to} có một thiệp chúc Tết'),'en':('Vietnamese Tet Card','{to}, you have a Tet greeting card'),
'fr':('Carte du Têt vietnamien','{to}, vous avez une carte du Têt'),'de':('Vietnamesische Tết-Karte','{to}, du hast eine Tết-Karte'),
'it':('Biglietto del Tết vietnamita','{to}, hai un biglietto del Tết'),'pl':('Wietnamska kartka Tết','{to}, masz kartkę Tết'),
'fi':('Vietnamilainen Tết-kortti','{to}, sinulle on Tết-kortti'),'es':('Tarjeta del Tết vietnamita','{to}, tienes una tarjeta del Tết'),
'pt':('Cartão do Tết vietnamita','{to}, você tem um cartão do Tết'),'sk':('Vietnamská pohľadnica Tết','{to}, máš pohľadnicu Tết'),
'ko':('베트남 설날 카드','{to}님, 설날 카드가 도착했어요'),'ja':('ベトナムのテト・カード','{to}さん、テトのカードが届いています'),
'zh':('越南春节贺卡','{to}，你收到一张春节贺卡'),'zh-TW':('越南春節賀卡','{to}，你收到一張春節賀卡'),
'th':('การ์ดเทศกาลเต๊ตเวียดนาม','{to} คุณมีการ์ดอวยพรเทศกาลเต๊ต'),'ms':('Kad Tết Vietnam','{to}, anda ada kad ucapan Tết')}
TV=['title','titleTo','hint','hb']
TETVIET={L:[_T[L][0],_T[L][1],NEWYEAR[L][YK2.index('hint')],NEWYEAR[L][YK2.index('hb')]] for L in LANGS}
TPL_TETVIET={
'vi':('Thiệp Tết Việt Nam','Bìa đỏ viền vàng gửi đến tên người nhận, lật sang trang trong, rồi pháo hoa nở dưới lời chúc Tết.'),
'en':('Vietnamese Tet Card','A red and gold cover addressed to the recipient, a page turn, then fireworks bloom beneath the Tet wishes.'),
'fr':('Carte du Têt vietnamien','Une couverture rouge et or au nom du destinataire, une page qui se tourne, puis des feux d’artifice sous les vœux.'),
'de':('Vietnamesische Tết-Karte','Rot-goldener Umschlag mit dem Namen des Empfängers, Seite umblättern, dann Feuerwerk unter den Tết-Wünschen.'),
'it':('Biglietto del Tết vietnamita','Copertina rosso e oro con il nome del destinatario, si gira pagina e i fuochi d’artificio sbocciano sotto gli auguri.'),
'pl':('Wietnamska kartka Tết','Czerwono-złota okładka z imieniem adresata, przewrócenie strony, a potem fajerwerki pod życzeniami.'),
'fi':('Vietnamilainen Tết-kortti','Punakultainen kansi vastaanottajan nimellä, sivu käännetään ja ilotulitus syttyy toivotusten alla.'),
'es':('Tarjeta del Tết vietnamita','Portada roja y dorada con el nombre del destinatario, se pasa la página y los fuegos artificiales estallan bajo los deseos.'),
'pt':('Cartão do Tết vietnamita','Capa vermelha e dourada com o nome do destinatário, a página vira e os fogos de artifício explodem sob os votos.'),
'sk':('Vietnamská pohľadnica Tết','Červeno-zlatá obálka s menom adresáta, otočenie strany a potom ohňostroj pod prianiami.'),
'ko':('베트남 설날 카드','받는 분 이름이 적힌 붉은 표지가 열리고, 새해 인사 아래로 불꽃놀이가 펼쳐져요.'),
'ja':('ベトナムのテト・カード','宛名入りの赤と金の表紙をめくると、新年の言葉の下で花火が咲きます。'),
'zh':('越南春节贺卡','写着收件人姓名的红金封面翻开后，春节祝福下方烟花绽放。'),
'zh-TW':('越南春節賀卡','寫著收件人姓名的紅金封面翻開後，春節祝福下方煙火綻放。'),
'th':('การ์ดเทศกาลเต๊ตเวียดนาม','ปกสีแดงทองมีชื่อผู้รับ พลิกไปหน้าในแล้วพลุจะบานใต้คำอวยพร'),
'ms':('Kad Tết Vietnam','Muka depan merah emas dengan nama penerima, selselak halaman, kemudian bunga api mekar di bawah ucapan Tết.')}
