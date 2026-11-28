# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 9 "korea" (Giáng sinh Hàn Quốc: bìa, lật trang, chạm lần lượt bé trai, bé gái, chú chó, tuyết rơi + lời chúc).
# title/titleTo/fin/hint lấy lại từ mẫu yuki.
import i18n_src_g as G
from i18n_src_a import LANGS
_TAP={'vi':'Chạm vào chỗ đang sáng để gọi các bạn nhỏ ra sân tuyết nhé!','en':'Tap the glowing spot to call the little friends into the snow!',
'fr':'Touche l’endroit qui brille pour appeler les petits amis dans la neige !','de':'Tippe auf die leuchtende Stelle, um die kleinen Freunde in den Schnee zu rufen!',
'it':'Tocca il punto luminoso per chiamare i piccoli amici sulla neve!','pl':'Dotknij świecącego miejsca, aby zawołać małych przyjaciół na śnieg!',
'fi':'Kosketa hohtavaa kohtaa kutsuaksesi pienet ystävät lumelle!','es':'¡Toca el punto brillante para llamar a los pequeños amigos a la nieve!',
'pt':'Toque no ponto brilhante para chamar os amiguinhos para a neve!','sk':'Dotkni sa svietiaceho miesta a zavolaj malých kamarátov na sneh!',
'ko':'반짝이는 곳을 눌러 눈 쌓인 마당으로 친구들을 불러 보세요!','ja':'光っているところをタッチして、雪の庭に小さな友だちを呼んでね！',
'zh':'点一点发光的地方，把小伙伴们叫到雪地里来吧！','zh-TW':'點一點發光的地方，把小夥伴們叫到雪地裡來吧！',
'th':'แตะตรงจุดที่เรืองแสงเพื่อเรียกเพื่อนตัวน้อยออกมาที่ลานหิมะ!','ms':'Ketik tempat yang bercahaya untuk memanggil kawan-kawan kecil ke salji!'}
KK=['title','titleTo','fin','hint','tap']
KOREA={L:G.YUKI[L]+[_TAP[L]] for L in LANGS}
TPL_KOREA={
'vi':('Giáng sinh Hàn Quốc','Gọi bé trai, bé gái và chú cún ra sân tuyết Hàn Quốc, tuyết rơi cùng lời chúc.'),
'en':('Korean Snow Christmas','Call the boy, the girl and the puppy into a snowy Korean courtyard to unlock your wishes.'),
'fr':('Noël neigeux en Corée','Appelez le garçon, la fille et le chiot dans une cour coréenne sous la neige.'),
'de':('Weihnachten in Korea','Rufe Junge, Mädchen und Welpen in einen verschneiten koreanischen Hof.'),
'it':('Natale nevoso in Corea','Chiama il bambino, la bambina e il cagnolino in un cortile coreano innevato.'),
'pl':('Śnieżne święta w Korei','Zawołaj chłopca, dziewczynkę i szczeniaka na zaśnieżone koreańskie podwórko.'),
'fi':('Korealainen lumijoulu','Kutsu poika, tyttö ja pentu lumiselle korealaiselle pihalle.'),
'es':('Navidad nevada en Corea','Llama al niño, a la niña y al cachorro a un patio coreano bajo la nieve.'),
'pt':('Natal nevado na Coreia','Chame o menino, a menina e o cachorrinho para um pátio coreano coberto de neve.'),
'sk':('Snežné Vianoce v Kórei','Zavolaj chlapca, dievčatko a šteniatko na zasnežený kórejský dvor.'),
'ko':('한국 눈 내리는 크리스마스','소년, 소녀, 강아지를 눈 덮인 한옥 마당으로 불러 보세요.'),
'ja':('韓国の雪のクリスマス','男の子、女の子、子犬を雪の韓国の庭に呼んでみましょう。'),
'zh':('韩国雪夜圣诞','把男孩、女孩和小狗叫到韩国的雪地庭院里，迎来祝福。'),
'zh-TW':('韓國雪夜聖誕','把男孩、女孩和小狗叫到韓國的雪地庭院裡，迎來祝福。'),
'th':('คริสต์มาสหิมะเกาหลี','เรียกเด็กชาย เด็กหญิง และลูกสุนัขมาที่ลานหิมะแบบเกาหลี'),
'ms':('Krismas Salji Korea','Panggil budak lelaki, budak perempuan dan anak anjing ke halaman Korea yang bersalji.')}

# ===== mẫu 10 "bocau" (Chim bồ câu ngậm thiệp năm mới): title/titleTo/hb lấy lại từ mẫu newyear =====
from i18n_src_i import NEWYEAR,YK2
_BIRD={'vi':'Chạm vào chú chim bồ câu nhé!','en':'Tap the dove!','fr':'Touche la colombe !','de':'Tippe auf die Taube!','it':'Tocca la colomba!','pl':'Dotknij gołąbka!',
'fi':'Kosketa kyyhkystä!','es':'¡Toca la paloma!','pt':'Toque na pomba!','sk':'Dotkni sa holubice!','ko':'비둘기를 눌러 보세요!','ja':'ハトをタッチしてね！',
'zh':'点一点小鸽子吧！','zh-TW':'點一點小鴿子吧！','th':'แตะที่นกพิราบเลย!','ms':'Ketik burung merpati itu!'}
_BOX={'vi':'Hãy chạm vào hộp quà, {to} ơi','en':'Please touch the gift box, {to}','fr':'Touche le cadeau, {to}','de':'Tippe auf das Geschenk, {to}','it':'Tocca il regalo, {to}','pl':'Dotknij prezentu, {to}',
'fi':'Kosketa lahjaa, {to}','es':'Toca el regalo, {to}','pt':'Toque no presente, {to}','sk':'Dotkni sa darčeka, {to}','ko':'{to}님, 선물 상자를 눌러 보세요','ja':'{to}さん、プレゼントの箱をタッチしてね',
'zh':'{to}，点一点礼物盒吧','zh-TW':'{to}，點一點禮物盒吧','th':'{to} แตะที่กล่องของขวัญเลย','ms':'{to}, ketik kotak hadiah itu'}
_TAP2={'vi':'Chạm vào tấm thiệp để nghe lời chúc nhé!','en':'Touch the card to hear your wishes!','fr':'Touche la carte pour entendre tes vœux !','de':'Tippe auf die Karte, um deine Wünsche zu hören!',
'it':'Tocca il biglietto per ascoltare gli auguri!','pl':'Dotknij kartki, aby usłyszeć życzenia!','fi':'Kosketa korttia kuullaksesi toivotukset!','es':'¡Toca la tarjeta para escuchar tus deseos!',
'pt':'Toque no cartão para ouvir os votos!','sk':'Dotkni sa pohľadnice a vypočuj si priania!','ko':'카드를 눌러 새해 인사를 들어 보세요!','ja':'カードをタッチして、お祝いの言葉を聞いてね！',
'zh':'点一点贺卡，听听祝福吧！','zh-TW':'點一點賀卡，聽聽祝福吧！','th':'แตะที่การ์ดเพื่อฟังคำอวยพร!','ms':'Ketik kad untuk mendengar ucapan anda!'}
BK2=['title','titleTo','hb','bird','box','tap2']
BOCAU={L:[NEWYEAR[L][0],NEWYEAR[L][1],NEWYEAR[L][YK2.index('hb')],_BIRD[L],_BOX[L],_TAP2[L]] for L in LANGS}
TPL_BOCAU={
'vi':('Bồ câu đưa thư','Chú chim bồ câu ngậm thiệp bay đến, thả thiệp xuống, mở hộp quà để nghe lời chúc năm mới.'),
'en':('Dove Messenger','A dove flies in with your card: open the gift box to hear your New Year wishes.'),
'fr':('La colombe messagère','Une colombe apporte votre carte : ouvrez le cadeau pour entendre vos vœux de nouvel an.'),
'de':('Taubenpost','Eine Taube bringt deine Karte: öffne das Geschenk und höre die Neujahrswünsche.'),
'it':('La colomba messaggera','Una colomba porta il biglietto: apri il regalo e ascolta gli auguri di buon anno.'),
'pl':('Gołąb z listem','Gołąb przynosi kartkę: otwórz prezent i posłuchaj życzeń noworocznych.'),
'fi':('Kyyhkyspostia','Kyyhky tuo korttisi: avaa lahja ja kuule uudenvuoden toivotukset.'),
'es':('Paloma mensajera','Una paloma trae tu tarjeta: abre el regalo y escucha tus deseos de Año Nuevo.'),
'pt':('Pomba mensageira','Uma pomba traz seu cartão: abra o presente e ouça os votos de Ano Novo.'),
'sk':('Poštový holub','Holubica prinesie pohľadnicu: otvor darček a vypočuj si novoročné priania.'),
'ko':('비둘기 편지','비둘기가 카드를 물고 날아와요. 선물 상자를 열어 새해 인사를 들어 보세요.'),
'ja':('ハトの手紙','カードをくわえたハトが飛んできます。プレゼントを開けて新年のお祝いを聞こう。'),
'zh':('鸽子送信','小鸽子衔着贺卡飞来，打开礼物盒，聆听新年祝福。'),
'zh-TW':('鴿子送信','小鴿子銜著賀卡飛來，打開禮物盒，聆聽新年祝福。'),
'th':('นกพิราบส่งการ์ด','นกพิราบคาบการ์ดบินมา เปิดกล่องของขวัญเพื่อฟังคำอวยพรปีใหม่'),
'ms':('Merpati Pembawa Kad','Seekor merpati membawa kad anda: buka kotak hadiah untuk mendengar ucapan Tahun Baru.')}
# nút "ra menu chọn thiệp" trên màn nhập tên (Android)
import i18n_src_c as _C
_MENU={'vi':'Chọn mẫu thiệp khác','en':'Choose another card','fr':'Choisir une autre carte','de':'Andere Karte wählen','it':'Scegli un altro biglietto','pl':'Wybierz inną kartkę',
'fi':'Valitse toinen kortti','es':'Elegir otra tarjeta','pt':'Escolher outro cartão','sk':'Vybrať inú pohľadnicu','ko':'다른 카드 고르기','ja':'ほかのカードを選ぶ',
'zh':'选择其他贺卡','zh-TW':'選擇其他賀卡','th':'เลือกการ์ดอื่น','ms':'Pilih kad lain'}
_C.AK.append('btn_menu')
for _L in LANGS: _C.APP[_L].append(_MENU[_L])
