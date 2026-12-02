/* Secblox Autopilot home-page animation: sample run, illustrative data. */
(function () {
  var root = document.querySelector('.sbx-ap');
  if (!root) return;
  var $ = function (s) { return root.querySelector(s); };
  var IDS = ['IAM-01','IAM-02','IAM-03','LOG-01','LOG-02','CRY-01','CRY-02','BCP-02','INC-06','INC-07','VEN-01','OPS-04','OPS-05','CHG-01','HR-02','POL-01','NET-01','MON-03'];
  var PRE = {'IAM-02':1,'HR-02':1,'NET-01':1,'MON-03':1,'OPS-04':1,'CHG-01':1};
  var EV = [
    ['Evidence','Pulled 2-step enrolment report from Google Workspace',['IAM-01']],
    ['Rules','IAM-01 closed: tests, evidence and policy in place',['IAM-01'],1],
    ['Re-test','Fix ticket done. Re-ran CloudTrail test on 16 AWS accounts',['LOG-01']],
    ['Rules','LOG-01 closed and the ticket closed with the result',['LOG-01'],1],
    ['Evidence','Fetched key rotation and default encryption settings',['CRY-01']],
    ['Rules','CRY-01 and CRY-02 closed',['CRY-01','CRY-02'],1],
    ['Check','Accepted DR test report: date, scope and signer match',['BCP-02']],
    ['Rules','BCP-02 closed',['BCP-02'],1],
    ['Evidence','Pulled on-call roster and last incident review',['INC-06']],
    ['Rules','INC-06 and INC-07 closed',['INC-06','INC-07'],1],
    ['Tasks','14 staff accepted policies. Tasks closed',['POL-01']],
    ['Rules','POL-01, IAM-03 and LOG-02 closed',['POL-01','IAM-03','LOG-02'],1],
    ['Evidence','Gathered vendor list and 9 vendor SOC 2 reports',['VEN-01']],
    ['Rules','VEN-01 and OPS-05 closed',['VEN-01','OPS-05'],1],
    ['Needs you','Access control policy v4 drafted for your approver',[]],
    ['Needs you','2 leavers still have admin access. A reviewer decides',[]]
  ];
  var tilesEl = $('[data-ap-tiles]'), feed = $('[data-ap-feed]'), timer = null, step = -1, started = false;
  function render(pop) {
    var closed = {}, work = {};
    EV.forEach(function (e, i) { if (i > step) return; e[2].forEach(function (x) { if (e[3]) closed[x] = 1; else work[x] = 1; }); });
    var n = Object.keys(closed).length, pct = step < 0 ? 57 : Math.round(57 + 14 * n / 12);
    tilesEl.innerHTML = '';
    IDS.forEach(function (id) {
      var c = closed[id] || PRE[id], w = work[id] && !closed[id];
      var t = document.createElement('div');
      t.className = 'tile' + (c ? ' ok' : w ? ' work' : '') + (pop && pop.indexOf(id) > -1 ? ' pop' : '');
      var b = document.createElement('b'); b.textContent = id;
      var s = document.createElement('span');
      s.textContent = closed[id] ? 'Closed by agent' : PRE[id] ? 'Compliant' : w ? 'Agent working' : 'Non-compliant';
      t.appendChild(b); t.appendChild(s); tilesEl.appendChild(t);
    });
    $('[data-ap-pct]').textContent = pct + '%';
    $('[data-ap-ring]').style.background = 'conic-gradient(#22c55e ' + (pct * 3.6) + 'deg,#1f2a44 0)';
    $('[data-ap-closed]').textContent = n;
    $('[data-ap-ev]').textContent = Math.min(41, Math.max(0, (step + 1) * 3));
    $('[data-ap-hrs]').textContent = '~' + Math.round(n * 1.2);
    $('[data-ap-sign]').textContent = step >= EV.length - 1 ? 2 : step >= EV.length - 2 ? 1 : 0;
    $('[data-ap-done]').classList.toggle('show', step >= EV.length - 1);
  }
  function addRow(e) {
    var r = document.createElement('div'); r.className = 'row';
    var t = document.createElement('span'); t.textContent = e[1];
    var g = document.createElement('span'); g.className = 'tag' + (e[0] === 'Rules' ? ' r' : e[0] === 'Needs you' ? ' y' : ''); g.textContent = e[0];
    r.appendChild(t); r.appendChild(g); feed.insertBefore(r, feed.firstChild);
    while (feed.children.length > 6) feed.removeChild(feed.lastChild);
  }
  function setLive(on, text) { $('[data-ap-dot]').classList.toggle('on', on); $('[data-ap-status]').textContent = text; }
  function run() {
    clearInterval(timer); step = -1; feed.innerHTML = ''; render(); setLive(true, 'Agent running');
    timer = setInterval(function () {
      step++;
      if (step >= EV.length) {
        clearInterval(timer); step = EV.length - 1; setLive(false, 'Run complete');
        setTimeout(function () { if (!document.hidden) run(); }, 6000);
        return;
      }
      var e = EV[step]; addRow(e); render(e[3] ? e[2] : null);
    }, 900);
  }
  render();
  var replay = $('[data-ap-replay]');
  if (replay) replay.addEventListener('click', run);
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    step = EV.length - 1; EV.slice(-6).forEach(addRow); render(); setLive(false, 'Sample run'); return;
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting && !started) { started = true; run(); io.disconnect(); } });
    }, { threshold: 0.35 });
    io.observe($('.stage'));
  } else { run(); }
})();
