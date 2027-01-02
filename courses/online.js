// (c) 2026 Li Xianyi & SAY Foundation. All rights reserved. Online pages only.
// Visit counter of the SAY Foundation: counts page visits, no names, no cookies, shows nothing on the page. Off while SAY_COUNT is empty.
(function(){var SAY_COUNT='';
if(!SAY_COUNT||navigator.webdriver)return;
new Image().src='https://'+SAY_COUNT+'.goatcounter.com/count?p='+encodeURIComponent(location.pathname)+'&t='+encodeURIComponent(document.title)+'&rnd='+Math.random().toString(36).slice(2);
})();
