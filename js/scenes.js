/* Halden — art-directed warm "film still" scenes drawn in SVG.
   Usage: <div data-scene="desk" data-tone="1"></div> → fills with a cover-cropped scene. */
{
let uid = 0;
const tones = [
  ['#f3d5a4', '#7a5232', '#140c06'], ['#d9c3a0', '#5c4a36', '#100c08'],
  ['#e8c9a0', '#6b4a30', '#170f09'], ['#cdb894', '#4c4033', '#110e0a'], ['#f0c891', '#8a5a32', '#1a0f07']
];
const S = {
  window: (g, t) => `<defs><linearGradient id="${g}a" x1="0" x2="1"><stop offset="0" stop-color="${t[2]}"/><stop offset=".6" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[2]}"/></linearGradient><linearGradient id="${g}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4de"/><stop offset="1" stop-color="${t[0]}"/></linearGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><rect x="170" y="20" width="200" height="220" fill="url(#${g}b)"/>
    <g fill="#fff6e6"><rect x="160" y="10" width="50" height="240" opacity=".45"/><rect x="230" y="10" width="60" height="240" opacity=".35"/><rect x="310" y="10" width="70" height="240" opacity=".45"/></g>
    <rect y="240" width="400" height="60" fill="${t[2]}"/><path d="M90 300 C92 240 110 210 140 205 C170 210 186 240 188 300Z" fill="#0b0705"/><circle cx="139" cy="180" r="24" fill="#0b0705"/>`,
  desk: (g, t) => `<defs><radialGradient id="${g}a" cx="65%" cy="20%" r="85%"><stop offset="0" stop-color="${t[0]}"/><stop offset=".45" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[2]}"/></radialGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><path d="M0 170 L400 150 L400 300 L0 300Z" fill="${t[2]}" opacity=".55"/>
    <rect x="90" y="180" width="130" height="90" fill="#efe4d0" transform="rotate(-8 155 225)"/><rect x="150" y="175" width="120" height="85" fill="#f7efe0" transform="rotate(6 210 217)"/>
    <g stroke="#9a8a74" stroke-width="2" opacity=".6" transform="rotate(6 210 217)"><path d="M165 195h80M165 207h70M165 219h85M165 231h50"/></g>
    <rect x="280" y="200" width="70" height="6" rx="3" fill="#111" transform="rotate(-20 315 203)"/><ellipse cx="70" cy="220" rx="26" ry="10" fill="#1a110a"/><rect x="48" y="190" width="44" height="30" rx="4" fill="#2a1a10"/>`,
  pot: (g, t) => `<defs><radialGradient id="${g}a" cx="30%" cy="25%" r="85%"><stop offset="0" stop-color="${t[0]}"/><stop offset=".45" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[2]}"/></radialGradient><linearGradient id="${g}b" x1="0" x2="1"><stop offset="0" stop-color="#5a3420"/><stop offset=".55" stop-color="#b9774a"/><stop offset="1" stop-color="#3c2214"/></linearGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><ellipse cx="210" cy="250" rx="140" ry="30" fill="#1a120c"/><ellipse cx="210" cy="243" rx="125" ry="22" fill="#4a3a2c"/>
    <path d="M160 245 C152 205 168 175 184 160 C192 152 190 140 188 130 L232 130 C230 140 228 152 236 160 C252 175 268 205 260 245Z" fill="url(#${g}b)"/><ellipse cx="210" cy="130" rx="22" ry="5" fill="#2a170c"/>`,
  hands: (g, t) => `<defs><radialGradient id="${g}a" cx="60%" cy="25%" r="80%"><stop offset="0" stop-color="${t[0]}"/><stop offset=".4" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[2]}"/></radialGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><path d="M0 180 L400 165 L400 300 L0 300Z" fill="#3a2414"/>
    <rect x="80" y="170" width="190" height="24" rx="3" fill="#c99a68" transform="rotate(-4 175 182)"/>
    <path d="M220 140 C245 125 280 130 295 150 L315 175 C320 188 305 196 292 190 L255 175 C232 168 214 155 220 140Z" fill="#0d0805"/><path d="M100 155 C122 142 152 148 164 166 L180 188 C184 198 172 204 162 198 L128 184 C108 178 94 168 100 155Z" fill="#0d0805"/>`,
  portrait: (g, t) => `<defs><radialGradient id="${g}a" cx="72%" cy="20%" r="95%"><stop offset="0" stop-color="${t[0]}"/><stop offset=".45" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[2]}"/></radialGradient><linearGradient id="${g}b" x1="0" x2="1"><stop offset="0" stop-color="#1a110a"/><stop offset=".85" stop-color="#2a1c12"/><stop offset="1" stop-color="${t[0]}"/></linearGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><circle cx="320" cy="60" r="30" fill="#fff1d6" opacity=".35"/><path d="M110 300 C118 240 150 214 200 208 C250 214 282 240 290 300Z" fill="url(#${g}b)"/><ellipse cx="200" cy="150" rx="42" ry="52" fill="url(#${g}b)"/>`,
  face: (g, t) => `<rect width="400" height="300" fill="${t[1]}"/><path d="M110 300 C120 230 160 210 200 206 C240 210 280 230 290 300Z" fill="${t[2]}"/><ellipse cx="200" cy="140" rx="56" ry="66" fill="${t[0]}" opacity=".85"/><path d="M140 120 C150 60 250 60 260 120 C240 95 160 95 140 120Z" fill="${t[2]}"/>`,
  landscape: (g, t) => `<defs><linearGradient id="${g}a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1d16"/><stop offset=".55" stop-color="${t[0]}"/><stop offset="1" stop-color="${t[1]}"/></linearGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><circle cx="270" cy="160" r="26" fill="#fff0cf" opacity=".85"/>
    <path d="M0 200 Q80 150 170 190 T400 175 L400 300 L0 300Z" fill="${t[1]}" opacity=".9"/><path d="M0 235 Q120 190 230 230 T400 220 L400 300 L0 300Z" fill="${t[2]}" opacity=".9"/><path d="M0 270 Q150 240 400 265 L400 300 L0 300Z" fill="#0a0604"/>`,
  table: (g, t) => `<defs><radialGradient id="${g}a" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="${t[0]}"/><stop offset=".5" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[2]}"/></radialGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><ellipse cx="200" cy="200" rx="170" ry="55" fill="#2a180c"/><ellipse cx="200" cy="194" rx="160" ry="48" fill="#6e4a2c"/>
    <g fill="#0d0805"><circle cx="70" cy="130" r="20"/><path d="M38 200 C40 160 55 150 70 150 C85 150 100 160 102 200Z"/><circle cx="330" cy="130" r="20"/><path d="M298 200 C300 160 315 150 330 150 C345 150 360 160 362 200Z"/><circle cx="200" cy="105" r="18"/><path d="M172 160 C174 128 186 122 200 122 C214 122 226 128 228 160Z"/></g>
    <g fill="#efe4d0"><ellipse cx="140" cy="195" rx="12" ry="5"/><ellipse cx="255" cy="190" rx="12" ry="5"/><rect x="175" y="182" width="50" height="30" transform="rotate(-6 200 197)"/></g>`,
  city: (g, t) => `<defs><linearGradient id="${g}a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1714"/><stop offset=".7" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[0]}"/></linearGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/>
    <g fill="#0c0a08">${[[20, 140], [60, 90], [100, 160], [140, 60], [190, 120], [230, 80], [280, 150], [320, 100], [360, 130]].map(([x, h]) => `<rect x="${x}" y="${300 - h - 40}" width="36" height="${h + 40}"/>`).join('')}</g>
    <g fill="#f5d39a">${Array.from({ length: 40 }, (_, k) => `<rect x="${(k * 37) % 380 + 26}" y="${190 + (k * 53) % 90}" width="3" height="4" opacity="${.4 + (k % 3) * .2}"/>`).join('')}</g>`,
  sea: (g, t) => `<defs><linearGradient id="${g}a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a20"/><stop offset=".5" stop-color="${t[0]}"/><stop offset=".5" stop-color="${t[1]}"/><stop offset="1" stop-color="${t[2]}"/></linearGradient></defs>
    <rect width="400" height="300" fill="url(#${g}a)"/><circle cx="200" cy="140" r="22" fill="#fff3d6" opacity=".9"/><g fill="#fff3d6" opacity=".5">${Array.from({ length: 8 }, (_, k) => `<rect x="${190 - k * 3}" y="${158 + k * 14}" width="${20 + k * 6}" height="2"/>`).join('')}</g>
    <path d="M90 175 L130 175 L124 184 L96 184Z M110 150 L110 175 L128 172Z" fill="#0b0705"/>`,
  library: (g, t) => `<rect width="400" height="300" fill="${t[2]}"/>${[40, 120, 200].map(y => `<rect x="0" y="${y + 66}" width="400" height="8" fill="${t[1]}"/>` + Array.from({ length: 22 }, (_, k) => { const w = 10 + (k * 7) % 9; return `<rect x="${k * 18 + 4}" y="${y + 66 - (46 + (k * 13) % 20)}" width="${w}" height="${46 + (k * 13) % 20}" fill="${['#6b4a30', '#4c4033', '#8a6a4a', '#3a2a1e', '#a07850'][k % 5]}"/>`; }).join('')).join('')}<rect width="400" height="300" fill="${t[0]}" opacity=".12"/>`,
};
window.paintScenes = (root = document) => root.querySelectorAll('[data-scene]:not([data-painted])').forEach(el => {
  const k = el.dataset.scene, t = tones[(+el.dataset.tone || 0) % tones.length], g = 'sc' + (uid++);
  if (!S[k]) return;
  el.dataset.painted = 1;
  el.insertAdjacentHTML('afterbegin', `<svg class="scene" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${S[k](g, t)}<rect width="400" height="300" fill="url(#vig)"/></svg>`);
});
paintScenes();
}
