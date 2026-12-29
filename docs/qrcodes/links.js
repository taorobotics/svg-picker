// Present the original images without rewriting their codes. Paths resolve next to this script.
(() => {
  const base = new URL('.', document.currentScript.src);
  // File, original width, left, top and side of the QR symbol (pixels).
  const groups = [
    [
      ['wechat-official.png', 548, 12, 24, 524],
      ['wechat.jpg', 999, 162, 357, 676],
      ['wechat-backup.jpg', 999, 162, 357, 676]
    ], [
      ['wechat-pay.png', 1397, 457, 507, 484],
      ['alipay.jpg', 1012, 288, 610, 438]
    ]
  ];
  const copy = {
    zh: [
      ['联系与关注', '公众号', '主微信', '备用微信'],
      ['打赏支持', '微信打赏', '支付宝打赏'],
      '点击二维码查看原图，手机可长按保存。'
    ],
    'zh-Hant': [
      ['聯絡與關注', '公眾號', '主微信', '備用微信'],
      ['打賞支持', '微信打賞', '支付寶打賞'],
      '點選 QR 碼查看原圖，手機可長按儲存。'
    ],
    en: [
      ['Connect on WeChat', 'Official account', 'Main WeChat', 'Backup WeChat'],
      ['Leave a tip', 'WeChat Pay', 'Alipay'],
      'Open a code for the full image. On mobile, press and hold to save.'
    ],
    ja: [
      ['WeChat でつながる', '公式アカウント', 'メイン', '予備'],
      ['開発を応援する', 'WeChat Pay', 'Alipay'],
      'QR コードを選ぶと原寸で開きます。スマートフォンでは長押しで保存できます。'
    ]
  };
  const icons = [
    'M21 11a9 8 0 0 1-12 7.55L3 21l1.65-5.4A9 8 0 1 1 21 11ZM8 11h.1m3.9 0h.1m3.9 0h.1',
    'M12 21 4 13C-2 6 6-1 12 6C18-1 26 6 20 13Z'
  ];
  const template = document.createElement('template');
  template.innerHTML = `
    <style>
      :host {display:block;margin:32px auto;color:var(--ink,#183149);font-size:15px;line-height:1.5}
      details {border-top:1px solid var(--qr-line,var(--line,#dbe5e7))}
      summary {display:flex;gap:12px;min-height:64px;align-items:center;list-style:none;cursor:pointer;font-weight:650}
      summary::-webkit-details-marker {display:none}
      svg {flex:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;color:var(--qr-accent)}
      summary span {font-size:13px;color:var(--qr-muted,var(--muted));font-weight:450;text-align:end;margin-inline-start:auto}
      summary::after {content:'';width:16px;height:16px;flex:none;margin-left:8px;
        background:linear-gradient(currentColor 0 0) center/14px 2px no-repeat,
                   linear-gradient(currentColor 0 0) center/2px 14px no-repeat}
      details[open] summary::after {background-size:14px 2px,0 0}
      summary:hover,details[open] summary,a:hover {color:var(--qr-accent)}
      summary:focus-visible,a:focus-visible {outline:2px solid currentColor;outline-offset:3px}
      .cards {display:flex;align-items:start;justify-content:center;gap:clamp(10px,3vw,36px);text-align:center}
      a {display:block;color:inherit;text-decoration:none;flex:0 1 202px;min-width:0;font-weight:600;font-size:14px}
      strong {display:flex;align-items:center;justify-content:center;font-weight:inherit;min-height:2.7em;line-height:1.3}
      .paper {display:block;position:relative;aspect-ratio:1;overflow:hidden;background:white;
        border-radius:12px;border:1px solid #213c5620;box-shadow:0 3px 10px #12273708}
      .symbol {position:absolute;inset:9%;overflow:hidden}
      img {display:block;position:absolute;height:auto;max-width:none}
      a:hover .paper {border-color:var(--qr-accent)}
      p {color:var(--qr-muted,var(--muted));font-size:13px;text-align:center;margin:16px 0 24px}
      @media(max-width:650px) {
        summary {min-height:56px;gap:9px}
        summary span {font-size:12px}
        a,p {font-size:12px}
      }
      @media(max-width:540px) {summary span {display:none} summary::after {margin-left:auto}}
      @media(prefers-reduced-motion:no-preference) {
        .paper {transition:border-color .18s}
        details[open] .cards {animation:reveal .2s ease-out}
        @keyframes reveal {from {opacity:0;transform:translateY(-4px)}}
      }
    </style>`;
  class AuthorCodes extends HTMLElement {
    static get observedAttributes() { return ['lang']; }
    constructor() {
      super();
      this.attachShadow({mode:'open'}).append(template.content.cloneNode(true));
    }
    connectedCallback() { this.render(); }
    attributeChangedCallback() { if (this.isConnected) this.render(); }
    render() {
      const lang = this.lang || document.documentElement.lang;
      const words = copy[lang === 'zh-TW' ? 'zh-Hant' : lang] || copy.zh;
      const root = this.shadowRoot;
      groups.forEach((items, index) => {
        const [title, ...labels] = words[index];
        let row = root.querySelectorAll('details')[index];
        if (!row) {
          row = document.createElement('details');
          root.append(row);
        }
        row.innerHTML = `<summary><svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="${icons[index]}"/></svg>
          ${title}<span aria-hidden="true">${labels.join(' · ')}</span></summary>`;
        // No image requests until the visitor opens this particular row.
        row.ontoggle = () => {
          if (!row.open || row.querySelector('.cards')) return;
          const cards = document.createElement('div');
          cards.className = 'cards';
          items.forEach(([file, width, x, y, size], i) => {
            const side = size + 6;
            const link = document.createElement('a');
            link.href = new URL(file, base).href;
            link.target = '_blank';
            link.rel = 'noopener noreferrer';
            link.innerHTML = `<strong>${labels[i]}</strong><span class="paper"><span class="symbol"><img alt=""></span></span>`;
            const img = link.querySelector('img');
            img.style.width = width / side * 100 + '%';
            img.style.left = (3 - x) / side * 100 + '%';
            img.style.top = (3 - y) / side * 100 + '%';
            img.src = link.href;
            cards.append(link);
          });
          const note = document.createElement('p');
          note.textContent = words[2];
          row.append(cards, note);
        };
        if (row.open) row.ontoggle();
      });
    }
  }
  customElements.define('author-codes', AuthorCodes);
})();
