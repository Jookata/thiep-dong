# -*- coding: utf-8 -*-
# Nguồn bản dịch: mẫu 15 "voithai" (Voi Thái kéo thiệp, mở thiệp, pháo hoa trên sông). title/titleTo/hb lấy từ mẫu newyear, cov lấy từ mẫu bocausn.
from i18n_src_a import LANGS
from i18n_src_i import NEWYEAR,YK2
from i18n_src_l import _COV
_ELE={'vi':'Chạm vào chú voi nhé!','en':'Tap the elephant!','fr':'Touche l’éléphant !','de':'Tippe auf den Elefanten!','it':'Tocca l’elefante!','pl':'Dotknij słonia!',
'fi':'Kosketa norsua!','es':'¡Toca el elefante!','pt':'Toque no elefante!','sk':'Dotkni sa slona!','ko':'코끼리를 눌러 보세요!','ja':'ゾウさんをタッチしてね！',
'zh':'点一点大象吧！','zh-TW':'點一點大象吧！','th':'แตะที่ช้างเลย!','ms':'Ketik gajah itu!'}
VK=['title','titleTo','hb','ele','cov']
VOITHAI={L:[NEWYEAR[L][0],NEWYEAR[L][1],NEWYEAR[L][YK2.index('hb')],_ELE[L],_COV[L]] for L in LANGS}
TPL_VOITHAI={
'vi':('Voi Thái chúc năm mới','Chú voi Thái kéo tấm thiệp chạy qua lại, chạm để mở thiệp, rồi pháo hoa nở trên sông cùng lời chúc năm mới.'),
'en':('Thai Elephant New Year','A Thai elephant runs with your card: open it and fireworks bloom over the river with your New Year wishes.'),
'fr':('Éléphant thaï du Nouvel An','Un éléphant thaï court avec votre carte : ouvrez-la et des feux d’artifice éclatent sur la rivière avec vos vœux.'),
'de':('Thai-Elefant zum Neujahr','Ein thailändischer Elefant läuft mit deiner Karte: öffne sie und Feuerwerk erblüht über dem Fluss mit deinen Wünschen.'),
'it':('Elefante thailandese di Capodanno','Un elefante thailandese corre con il biglietto: aprilo e i fuochi d’artificio sbocciano sul fiume con gli auguri.'),
'pl':('Tajski słoń noworoczny','Tajski słoń biega z kartką: otwórz ją, a nad rzeką rozbłysną fajerwerki z noworocznymi życzeniami.'),
'fi':('Thaimaalainen uudenvuoden norsu','Thaimaalainen norsu juoksee korttisi kanssa: avaa se ja ilotulitus puhkeaa joen ylle toivotusten kera.'),
'es':('Elefante tailandés de Año Nuevo','Un elefante tailandés corre con tu tarjeta: ábrela y los fuegos artificiales florecen sobre el río con tus deseos.'),
'pt':('Elefante tailandês de Ano Novo','Um elefante tailandês corre com seu cartão: abra-o e os fogos de artifício florescem sobre o rio com seus votos.'),
'sk':('Thajský slon na Nový rok','Thajský slon beží s pohľadnicou: otvor ju a nad riekou rozkvitne ohňostroj s novoročnými prianiami.'),
'ko':('태국 코끼리 새해 인사','태국 코끼리가 카드를 끌고 달려요. 카드를 열면 강 위에 불꽃놀이가 피어나며 새해 인사를 전해요.'),
'ja':('タイのゾウの新年カード','タイのゾウがカードを運んで走ります。開くと川の上に花火が咲き、新年のメッセージが届きます。'),
'zh':('泰国大象新年贺卡','泰国大象拉着贺卡奔跑，打开贺卡，河面上烟花绽放，送上新年祝福。'),
'zh-TW':('泰國大象新年賀卡','泰國大象拉著賀卡奔跑，打開賀卡，河面上煙火綻放，送上新年祝福。'),
'th':('ช้างไทยอวยพรปีใหม่','ช้างไทยวิ่งพาการ์ดมา เปิดการ์ดแล้วดอกไม้ไฟจะบานเหนือแม่น้ำพร้อมคำอวยพรปีใหม่'),
'ms':('Gajah Thai Tahun Baru','Gajah Thai berlari membawa kad anda: buka kad dan bunga api mekar di atas sungai bersama ucapan Tahun Baru.')}
