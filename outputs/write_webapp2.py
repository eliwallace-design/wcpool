html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>2026 World Cup Pool</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Arial,sans-serif;background:#f0fdf4;color:#1a1a1a;min-height:100vh}
.app{display:flex;min-height:100vh}
.sidebar{width:196px;background:#1B6B2F;color:#fff;flex-shrink:0;display:flex;flex-direction:column}
.sidebar-title{padding:16px;font-size:.95rem;font-weight:700;border-bottom:1px solid rgba(255,255,255,.2);line-height:1.3}
.sidebar-title span{font-size:.72rem;font-weight:400;opacity:.75;display:block;margin-top:2px}
.sidebar-section{padding:6px 0;border-bottom:1px solid rgba(255,255,255,.15)}
.sidebar-label{padding:5px 14px;font-size:.68rem;text-transform:uppercase;letter-spacing:.8px;opacity:.55}
.nav-btn{width:100%;text-align:left;padding:8px 14px;background:none;border:none;color:#fff;cursor:pointer;font-size:.85rem;font-family:Arial,sans-serif;transition:background .12s}
.nav-btn:hover{background:rgba(255,255,255,.12)}
.nav-btn.active{background:rgba(255,255,255,.22);font-weight:700}
.sidebar-footer{margin-top:auto;padding:10px 14px}
.sidebar-footer button{background:none;border:1px solid rgba(255,255,255,.3);color:rgba(255,255,255,.6);cursor:pointer;font-size:.7rem;padding:4px 8px;border-radius:4px;width:100%}
.main{flex:1;padding:22px;overflow-x:auto;min-width:0}
.page-title{font-size:1.4rem;font-weight:700;color:#1B6B2F;margin-bottom:18px}
.info-bar{background:#e0f2fe;border:1px solid #bae6fd;border-radius:7px;padding:9px 13px;font-size:.83rem;color:#0369a1;margin-bottom:14px}
.warn-bar{background:#fef3c7;border:1px solid #fde68a;border-radius:7px;padding:9px 13px;font-size:.83rem;color:#92400e;margin-bottom:14px}
.card{background:#fff;border-radius:9px;box-shadow:0 1px 5px rgba(0,0,0,.08);overflow:hidden;margin-bottom:18px}
.card-header{background:#1B6B2F;color:#fff;padding:11px 16px;font-weight:700;font-size:.92rem}
table{width:100%;border-collapse:collapse;font-size:.86rem}
thead th{background:#1B6B2F;color:#fff;padding:8px 11px;text-align:left;font-size:.8rem;white-space:nowrap}
tbody tr:nth-child(even){background:#f0fdf4}
tbody tr:hover{background:#dcfce7}
td{padding:7px 11px;border-bottom:1px solid #e5e7eb;vertical-align:middle}
input[type=number],input[type=text]{padding:5px 7px;border:1px solid #93c5fd;border-radius:5px;font-size:.84rem;background:#eff6ff;width:100%}
input[type=number]:focus,input[type=text]:focus{outline:none;border-color:#1B6B2F;box-shadow:0 0 0 2px rgba(27,107,47,.15);background:#fff}
select{padding:5px 7px;border:1px solid #93c5fd;border-radius:5px;font-size:.84rem;background:#eff6ff;cursor:pointer;width:100%}
select:focus{outline:none;border-color:#1B6B2F;background:#fff}
.badge{display:inline-block;padding:2px 7px;border-radius:10px;font-size:.73rem;font-weight:700}
.bg{background:#dcfce7;color:#166534}
.bb{background:#fef3c7;color:#92400e}
.bc{background:#f3f4f6;color:#6b7280}
.score-box{display:flex;align-items:center;gap:5px;justify-content:center}
.score-input{width:50px!important;text-align:center}
.score-sep{font-weight:700;color:#666}
.summary-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:18px}
.sum-card{background:#fff;border-radius:9px;box-shadow:0 1px 5px rgba(0,0,0,.08);padding:14px;text-align:center}
.sum-card .val{font-size:1.9rem;font-weight:700;color:#1B6B2F}
.sum-card .lbl{font-size:.78rem;color:#666;margin-top:3px}
.rank-circle{width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:.95rem;margin:0 auto}
.r1{background:#F9A825;color:#fff}.r2{background:#9ca3af;color:#fff}.r3{background:#cd7c3f;color:#fff}.ro{background:#e5e7eb;color:#374151}
.row1{background:#fffbeb!important}.row2{background:#f9fafb!important}.row3{background:#fff5f0!important}
.tab-pills{display:flex;flex-wrap:wrap;gap:5px;margin-bottom:14px}
.tab-pill{padding:5px 12px;border-radius:18px;border:1px solid #ccc;background:#fff;cursor:pointer;font-size:.8rem;transition:all .12s}
.tab-pill.active{background:#1B6B2F;color:#fff;border-color:#1B6B2F}
.correct{background:#dcfce7!important}
.incorrect{background:#fee2e2!important}
.fb-banner{background:#1B6B2F;color:#fff;padding:8px 16px;font-size:.8rem;display:flex;align-items:center;justify-content:space-between;gap:8px}
.fb-banner button{background:rgba(255,255,255,.2);border:1px solid rgba(255,255,255,.4);color:#fff;padding:4px 10px;border-radius:4px;cursor:pointer;font-size:.78rem}
.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.55);z-index:999;display:flex;align-items:center;justify-content:center}
.modal{background:#fff;border-radius:11px;padding:28px;max-width:500px;width:92%;box-shadow:0 8px 30px rgba(0,0,0,.25)}
.modal h3{color:#1B6B2F;margin-bottom:10px;font-size:1.1rem}
.modal p,.modal li{font-size:.84rem;color:#444;line-height:1.6;margin-bottom:6px}
.modal pre{background:#f3f4f6;border-radius:5px;padding:10px;font-size:.75rem;overflow-x:auto;margin:8px 0;border-left:3px solid #1B6B2F}
.modal input{width:100%;padding:7px 9px;border:1px solid #ccc;border-radius:5px;font-size:.85rem;margin:3px 0 9px;display:block}
.modal .btn-primary{background:#1B6B2F;color:#fff;border:none;padding:9px 20px;border-radius:6px;cursor:pointer;font-size:.9rem;width:100%;margin-top:4px}
.modal .btn-secondary{background:#fff;color:#666;border:1px solid #ccc;padding:7px 20px;border-radius:6px;cursor:pointer;font-size:.85rem;width:100%;margin-top:6px}
@media(max-width:680px){.app{flex-direction:column}.sidebar{width:100%;flex-direction:row;flex-wrap:wrap;padding:6px 4px}.sidebar-title{display:none}.sidebar-label{display:none}.sidebar-footer{display:none}.nav-btn{padding:5px 8px;font-size:.75rem}.main{padding:10px}.summary-grid{grid-template-columns:repeat(2,1fr)}}
</style>
</head>
<body>
<div id="root"></div>
<script src="https://www.gstatic.com/firebasejs/9.22.2/firebase-app-compat.js"></script>
<script src="https://www.gstatic.com/firebasejs/9.22.2/firebase-database-compat.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react/18.2.0/umd/react.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.2.0/umd/react-dom.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/babel-standalone/7.23.2/babel.min.js"></script>
<script>
// ── Storage layer: localStorage primary, Firebase optional sync ──────────────
let firebaseDB = null;
let firebaseListeners = {};

function lsGet(key){ try{ return JSON.parse(localStorage.getItem('wcp_'+key)||'null'); }catch(e){return null;} }
function lsSet(key, val){ localStorage.setItem('wcp_'+key, JSON.stringify(val)); }

function tryInitFirebase(cfg){
  if(!cfg || !cfg.databaseURL || !cfg.apiKey) return false;
  try{
    if(!firebase.apps.length) firebase.initializeApp(cfg);
    firebaseDB = firebase.database();
    return true;
  }catch(e){ console.warn('Firebase init failed',e); return false; }
}

// Load saved config
const savedCfg = lsGet('fbConfig');
if(savedCfg) tryInitFirebase(savedCfg);

function saveAndConnectFirebase(cfg){
  lsSet('fbConfig', cfg);
  const ok = tryInitFirebase(cfg);
  return ok;
}

function clearFirebaseConfig(){ lsSet('fbConfig', null); firebaseDB = null; location.reload(); }

// Push a value update — writes to localStorage immediately, syncs to Firebase if connected
function dataSet(path, val){
  // path like 'auction/Mexico_/owner' → split and store
  const parts = path.split('/');
  const rootKey = parts[0];
  const current = lsGet(rootKey) || {};
  let target = current;
  for(let i=1;i<parts.length-1;i++){
    if(!target[parts[i]]) target[parts[i]]={};
    target = target[parts[i]];
  }
  const lastKey = parts[parts.length-1];
  if(val===null||val===undefined) delete target[lastKey];
  else target[lastKey] = val;
  lsSet(rootKey, current);
  // Notify local subscribers
  notifySubscribers(rootKey, current);
  // Sync to Firebase
  if(firebaseDB){ firebaseDB.ref(path).set(val).catch(e=>console.warn('FB write fail',e)); }
}

// Subscriber system for reactive local state
const subscribers = {};
function notifySubscribers(key, val){ (subscribers[key]||[]).forEach(fn=>fn(val)); }
function subscribe(key, fn){
  if(!subscribers[key]) subscribers[key]=[];
  subscribers[key].push(fn);
  // Also subscribe to Firebase if connected
  if(firebaseDB){
    const ref = firebaseDB.ref(key);
    ref.on('value', snap=>{
      const v = snap.val();
      if(v!==null){ lsSet(key,v); notifySubscribers(key,v); }
    });
    firebaseListeners[key] = ref;
  }
  return ()=>{
    subscribers[key] = (subscribers[key]||[]).filter(f=>f!==fn);
    if(firebaseListeners[key]) firebaseListeners[key].off();
  };
}
</script>
<script type="text/babel">
const {useState,useEffect,useCallback,useMemo,useRef} = React;

// ── Constants ────────────────────────────────────────────────────────────────
const PARTICIPANTS = ["Eli","Max","Lars","Sam","Luke","Liam","Andrew","Owen","Matt","Hunt","Eric","Brad"];
const ROUNDS = ["Eliminated (Groups)","Group Stage (R32)","Round of 16","Quarterfinals","Semifinals","Final (Runner-up)","Champion"];
const ROUND_PTS = {"Eliminated (Groups)":0,"Group Stage (R32)":5,"Round of 16":10,"Quarterfinals":15,"Semifinals":20,"Final (Runner-up)":25,"Champion":30};
const TEAMS = [
  ["Algeria","J"],["Argentina","J"],["Australia","D"],["Austria","J"],
  ["Belgium","G"],["Bosnia & Herzegovina","B"],["Brazil","C"],
  ["Canada","B"],["Cape Verde","H"],["Colombia","K"],
  ["Croatia","L"],["Curaçao","E"],["Czechia","A"],["DR Congo","K"],
  ["Ecuador","E"],["Egypt","G"],["England","L"],["France","I"],
  ["Germany","E"],["Ghana","L"],["Haiti","C"],["Iran","G"],
  ["Iraq","I"],["Ivory Coast","E"],["Japan","F"],["Jordan","J"],
  ["Mexico","A"],["Morocco","C"],["Netherlands","F"],["New Zealand","G"],
  ["Norway","I"],["Panama","L"],["Paraguay","D"],["Portugal","K"],
  ["Qatar","B"],["Saudi Arabia","H"],["Scotland","C"],["Senegal","I"],
  ["South Africa","A"],["South Korea","A"],["Spain","H"],["Sweden","F"],
  ["Switzerland","B"],["Tunisia","F"],["Türkiye","D"],["United States","D"],
  ["Uruguay","H"],["Uzbekistan","K"]
];
const MATCHES = [
  [1,"A","Jun 11","Mexico","South Africa"],[2,"A","Jun 11","South Korea","Czechia"],
  [3,"B","Jun 12","Canada","Bosnia & Herzegovina"],[4,"D","Jun 12","United States","Paraguay"],
  [5,"B","Jun 13","Qatar","Switzerland"],[6,"C","Jun 13","Brazil","Morocco"],
  [7,"C","Jun 13","Haiti","Scotland"],[8,"D","Jun 13","Australia","Türkiye"],
  [9,"E","Jun 14","Germany","Curaçao"],[10,"E","Jun 14","Ivory Coast","Ecuador"],
  [11,"F","Jun 14","Netherlands","Japan"],[12,"F","Jun 14","Sweden","Tunisia"],
  [13,"G","Jun 15","Belgium","Egypt"],[14,"G","Jun 15","Iran","New Zealand"],
  [15,"H","Jun 15","Spain","Cape Verde"],[16,"H","Jun 15","Saudi Arabia","Uruguay"],
  [17,"I","Jun 16","France","Senegal"],[18,"I","Jun 16","Iraq","Norway"],
  [19,"J","Jun 16","Argentina","Algeria"],[20,"J","Jun 16","Austria","Jordan"],
  [21,"K","Jun 17","Portugal","DR Congo"],[22,"K","Jun 17","Uzbekistan","Colombia"],
  [23,"L","Jun 17","England","Croatia"],[24,"L","Jun 17","Ghana","Panama"],
  [25,"A","Jun 18","Czechia","South Africa"],[26,"A","Jun 18","Mexico","South Korea"],
  [27,"B","Jun 18","Switzerland","Bosnia & Herzegovina"],[28,"B","Jun 18","Canada","Qatar"],
  [29,"C","Jun 19","Scotland","Morocco"],[30,"C","Jun 19","Brazil","Haiti"],
  [31,"D","Jun 19","United States","Australia"],[32,"D","Jun 19","Türkiye","Paraguay"],
  [33,"E","Jun 20","Germany","Ivory Coast"],[34,"E","Jun 20","Ecuador","Curaçao"],
  [35,"F","Jun 20","Netherlands","Sweden"],[36,"F","Jun 20","Tunisia","Japan"],
  [37,"G","Jun 21","Belgium","Iran"],[38,"G","Jun 21","New Zealand","Egypt"],
  [39,"H","Jun 21","Spain","Saudi Arabia"],[40,"H","Jun 21","Uruguay","Cape Verde"],
  [41,"I","Jun 22","France","Iraq"],[42,"I","Jun 22","Norway","Senegal"],
  [43,"J","Jun 22","Argentina","Austria"],[44,"J","Jun 22","Jordan","Algeria"],
  [45,"K","Jun 23","Portugal","Uzbekistan"],[46,"K","Jun 23","Colombia","DR Congo"],
  [47,"L","Jun 23","England","Ghana"],[48,"L","Jun 23","Panama","Croatia"],
  [49,"A","Jun 24","Czechia","Mexico"],[50,"A","Jun 24","South Africa","South Korea"],
  [51,"B","Jun 24","Switzerland","Canada"],[52,"B","Jun 24","Bosnia & Herzegovina","Qatar"],
  [53,"C","Jun 24","Scotland","Brazil"],[54,"C","Jun 24","Morocco","Haiti"],
  [55,"D","Jun 25","Türkiye","United States"],[56,"D","Jun 25","Paraguay","Australia"],
  [57,"E","Jun 25","Curaçao","Ivory Coast"],[58,"E","Jun 25","Ecuador","Germany"],
  [59,"F","Jun 25","Japan","Sweden"],[60,"F","Jun 25","Tunisia","Netherlands"],
  [61,"G","Jun 26","Egypt","Iran"],[62,"G","Jun 26","New Zealand","Belgium"],
  [63,"H","Jun 26","Cape Verde","Saudi Arabia"],[64,"H","Jun 26","Uruguay","Spain"],
  [65,"I","Jun 26","Norway","France"],[66,"I","Jun 26","Senegal","Iraq"],
  [67,"J","Jun 27","Jordan","Argentina"],[68,"J","Jun 27","Algeria","Austria"],
  [69,"K","Jun 27","Colombia","Portugal"],[70,"K","Jun 27","DR Congo","Uzbekistan"],
  [71,"L","Jun 27","Panama","England"],[72,"L","Jun 27","Croatia","Ghana"]
];
const tk = t => t.replace(/[.#$\[\]/]/g,'_');

// ── Reactive data hook ────────────────────────────────────────────────────────
function useData(key){
  const [val, setVal] = useState(()=> lsGet(key) || {});
  useEffect(()=>{
    // Refresh from localStorage on mount
    setVal(lsGet(key)||{});
    const unsub = subscribe(key, v => setVal({...v}));
    return unsub;
  },[key]);
  return val;
}

// ── Firebase Setup Modal ──────────────────────────────────────────────────────
function FirebaseModal({onClose}){
  const [apiKey,setApiKey] = useState('');
  const [dbUrl,setDbUrl] = useState('');
  const [projId,setProjId] = useState('');
  const [appId,setAppId] = useState('');
  const [err,setErr] = useState('');
  function connect(){
    if(!apiKey||!dbUrl||!projId||!appId){setErr('Fill in all four fields.'); return;}
    const cfg={apiKey,databaseURL:dbUrl,projectId:projId,appId,authDomain:projId+'.firebaseapp.com',storageBucket:projId+'.appspot.com',messagingSenderId:'000000'};
    const ok = saveAndConnectFirebase(cfg);
    if(ok){ onClose(true); }
    else { setErr('Could not connect — check your values and make sure Realtime Database is enabled in Firebase.'); }
  }
  return (
    <div className="modal-overlay">
      <div className="modal">
        <h3>🔗 Connect Firebase (optional)</h3>
        <p>Firebase lets everyone share the same live data. Without it the app saves locally in <em>this browser only</em>.</p>
        <p><strong>You need 4 values from Firebase console → Project Settings → Your apps → Web app config:</strong></p>
        <input placeholder="apiKey" value={apiKey} onChange={e=>setApiKey(e.target.value)}/>
        <input placeholder="databaseURL  (https://…-default-rtdb.firebaseio.com)" value={dbUrl} onChange={e=>setDbUrl(e.target.value)}/>
        <input placeholder="projectId" value={projId} onChange={e=>setProjId(e.target.value)}/>
        <input placeholder="appId" value={appId} onChange={e=>setAppId(e.target.value)}/>
        {err && <p style={{color:'#dc2626',fontSize:'.82rem'}}>{err}</p>}
        <button className="btn-primary" onClick={connect}>Connect & Sync</button>
        <button className="btn-secondary" onClick={()=>onClose(false)}>Skip — use local storage only</button>
      </div>
    </div>
  );
}

// ── Auction ───────────────────────────────────────────────────────────────────
function AuctionTab(){
  const auction = useData('auction');
  const extraGames = useData('extraGames');
  const setOwner=(team,v)=>dataSet(`auction/${tk(team)}/owner`,v||null);
  const setPrice=(team,v)=>dataSet(`auction/${tk(team)}/price`,v===''?null:Number(v));
  const setEG=(p,v)=>dataSet(`extraGames/${p}`,v===''?0:Number(v));

  const spent = useMemo(()=>{
    const s={}; PARTICIPANTS.forEach(p=>s[p]=0);
    TEAMS.forEach(([t])=>{ const d=auction[tk(t)]; if(d?.owner&&d?.price) s[d.owner]=(s[d.owner]||0)+Number(d.price); });
    return s;
  },[auction]);

  return (<div>
    <div className="page-title">🔨 Auction Tracker</div>
    <div className="info-bar">Teams are listed alphabetically. Assign an owner and enter the winning bid. $5 increments, $200 budget each.</div>
    <div className="card">
      <div className="card-header">Team Assignments</div>
      <table><thead><tr><th>#</th><th>Team</th><th>Grp</th><th>Owner</th><th>Price Paid</th></tr></thead>
      <tbody>{TEAMS.map(([t,g],i)=>{
        const d=auction[tk(t)]||{};
        return (<tr key={t}>
          <td style={{color:'#aaa',width:32}}>{i+1}</td>
          <td style={{fontWeight:600}}>{t}</td>
          <td><span className="badge bg">{g}</span></td>
          <td style={{minWidth:140}}><select value={d.owner||''} onChange={e=>setOwner(t,e.target.value)}>
            <option value="">— unassigned —</option>
            {PARTICIPANTS.map(p=><option key={p}>{p}</option>)}
          </select></td>
          <td style={{width:120}}><div style={{display:'flex',alignItems:'center',gap:4}}><span style={{color:'#888'}}>$</span>
            <input type="number" min="0" step="5" value={d.price??''} onChange={e=>setPrice(t,e.target.value)} style={{width:78}} placeholder="0"/>
          </div></td>
        </tr>);
      })}</tbody></table>
    </div>
    <div className="card">
      <div className="card-header">Budget Tracker</div>
      <table><thead><tr><th>Participant</th><th>Budget</th><th>Spent</th><th>Remaining</th><th>Extra Games</th><th>Game Cost</th><th>Final Budget</th><th>Teams</th></tr></thead>
      <tbody>{PARTICIPANTS.map(p=>{
        const s=spent[p]||0; const eg=extraGames[p]||0;
        const rem=200-s; const egc=eg*5; const fin=rem-egc;
        const owned=TEAMS.filter(([t])=>auction[tk(t)]?.owner===p).length;
        return (<tr key={p}>
          <td style={{fontWeight:700}}>{p}</td><td>$200</td>
          <td style={{color:'#dc2626'}}>${s}</td>
          <td style={{fontWeight:600,color:rem<0?'#dc2626':'#166534'}}>${rem}</td>
          <td><input type="number" min="0" value={eg} onChange={e=>setEG(p,e.target.value)} style={{width:65}}/></td>
          <td style={{color:'#dc2626'}}>-${egc}</td>
          <td style={{fontWeight:700,color:fin<0?'#dc2626':'#166534'}}>${fin}</td>
          <td style={{textAlign:'center'}}>{owned}</td>
        </tr>);
      })}</tbody></table>
    </div>
  </div>);
}

// ── Match Results ─────────────────────────────────────────────────────────────
function MatchResultsTab(){
  const results = useData('matchResults');
  const [grp,setGrp] = useState('All');
  const setScore=(id,side,v)=>dataSet(`matchResults/${id}/${side}`,v===''?null:Number(v));
  const groups=['All','A','B','C','D','E','F','G','H','I','J','K','L'];
  const filtered=grp==='All'?MATCHES:MATCHES.filter(m=>m[1]===grp);
  return (<div>
    <div className="page-title">⚽ Match Results</div>
    <div className="info-bar">Enter actual scores as games are played — all participant pages update automatically.</div>
    <div className="tab-pills">{groups.map(g=><button key={g} className={'tab-pill'+(grp===g?' active':'')} onClick={()=>setGrp(g)}>Group {g}</button>)}</div>
    <div className="card"><table>
      <thead><tr><th>#</th><th>Grp</th><th>Date</th><th>Home</th><th style={{textAlign:'center'}}>Score</th><th>Away</th><th>Result</th></tr></thead>
      <tbody>{filtered.map(([id,g,date,home,away])=>{
        const d=results[id]||{}; const h=d.home??''; const a=d.away??'';
        const played=h!==''&&h!==null&&a!==''&&a!==null;
        const res=played?(Number(h)>Number(a)?home+' Win':Number(a)>Number(h)?away+' Win':'Draw'):'';
        return (<tr key={id}>
          <td style={{color:'#aaa',width:32}}>{id}</td>
          <td><span className="badge bg">{g}</span></td>
          <td style={{fontSize:'.79rem',whiteSpace:'nowrap'}}>{date}</td>
          <td style={{fontWeight:600,minWidth:130}}>{home}</td>
          <td style={{minWidth:150}}><div className="score-box">
            <input className="score-input" type="number" min="0" max="20" value={h} onChange={e=>setScore(id,'home',e.target.value)} placeholder="–"/>
            <span className="score-sep">–</span>
            <input className="score-input" type="number" min="0" max="20" value={a} onChange={e=>setScore(id,'away',e.target.value)} placeholder="–"/>
          </div></td>
          <td style={{fontWeight:600,minWidth:130}}>{away}</td>
          <td>{played&&<span className="badge bc">{res}</span>}</td>
        </tr>);
      })}</tbody>
    </table></div>
  </div>);
}

// ── Tournament Results ────────────────────────────────────────────────────────
function TournamentResultsTab(){
  const tr = useData('tournamentResults');
  const auction = useData('auction');
  const [grp,setGrp] = useState('All');
  const setRound=(team,v)=>dataSet(`tournamentResults/${tk(team)}`,v||null);
  const groups=['All','A','B','C','D','E','F','G','H','I','J','K','L'];
  const filtered=grp==='All'?TEAMS:TEAMS.filter(([,g])=>g===grp);
  return (<div>
    <div className="page-title">📋 Tournament Results</div>
    <div className="info-bar">Set each team's elimination round as the tournament progresses. Points auto-update on the Leaderboard.</div>
    <div className="tab-pills">{groups.map(g=><button key={g} className={'tab-pill'+(grp===g?' active':'')} onClick={()=>setGrp(g)}>Group {g}</button>)}</div>
    <div className="card"><table>
      <thead><tr><th>Team</th><th>Grp</th><th>Owner</th><th>Elimination Round</th><th>Points</th></tr></thead>
      <tbody>{filtered.map(([t,g])=>{
        const rnd=tr[tk(t)]||''; const owner=auction[tk(t)]?.owner||'—'; const pts=ROUND_PTS[rnd];
        return (<tr key={t}>
          <td style={{fontWeight:600}}>{t}</td>
          <td><span className="badge bg">{g}</span></td>
          <td>{owner}</td>
          <td style={{minWidth:200}}><select value={rnd} onChange={e=>setRound(t,e.target.value)}>
            <option value="">— not set —</option>
            {ROUNDS.map(r=><option key={r}>{r}</option>)}
          </select></td>
          <td>{rnd&&<span className="badge bb">{pts} pts</span>}</td>
        </tr>);
      })}</tbody>
    </table></div>
  </div>);
}

// ── Leaderboard ───────────────────────────────────────────────────────────────
function LeaderboardTab(){
  const auction=useData('auction'); const tr=useData('tournamentResults');
  const preds=useData('predictions'); const mr=useData('matchResults');
  const scores=useMemo(()=>{
    return PARTICIPANTS.map(p=>{
      const teamPts=TEAMS.reduce((a,[t])=>{ const d=auction[tk(t)]; return d?.owner===p&&tr[tk(t)]?a+(ROUND_PTS[tr[tk(t)]]||0):a; },0);
      const pp=preds[p]||{};
      const predPts=MATCHES.reduce((a,[id])=>{
        const pr=pp[id]||{}; const m=mr[id]||{};
        if(pr.h==null||pr.h===''||pr.a==null||pr.a==='') return a;
        if(m.home==null||m.away==null) return a;
        if(Number(m.home)===0&&Number(m.away)===0) return a;
        if(Number(m.home)===1&&Number(m.away)===1) return a;
        return Number(pr.h)===Number(m.home)&&Number(pr.a)===Number(m.away)?a+5:a;
      },0);
      return {p,teamPts,predPts,total:teamPts+predPts,teams:TEAMS.filter(([t])=>auction[tk(t)]?.owner===p).length};
    }).sort((a,b)=>b.total-a.total);
  },[auction,tr,preds,mr]);
  const played=MATCHES.filter(([id])=>{const m=mr[id]; return m?.home!=null&&m?.away!=null;}).length;
  return (<div>
    <div className="page-title">🏆 Leaderboard</div>
    <div className="summary-grid">
      <div className="sum-card"><div className="val">{scores[0]?.total||0}</div><div className="lbl">🥇 Leading Score</div></div>
      <div className="sum-card"><div className="val" style={{fontSize:'1.3rem'}}>{scores[0]?.p||'—'}</div><div className="lbl">Current Leader</div></div>
      <div className="sum-card"><div className="val">{played}</div><div className="lbl">Matches Played</div></div>
    </div>
    <div className="card"><table>
      <thead><tr><th style={{textAlign:'center'}}>Rank</th><th>Participant</th><th style={{textAlign:'center'}}>Team Pts</th><th style={{textAlign:'center'}}>Bonus Pts</th><th style={{textAlign:'center'}}>Total</th><th style={{textAlign:'center'}}>Teams</th></tr></thead>
      <tbody>{scores.map(({p,teamPts,predPts,total,teams},i)=>{
        const r=i+1; const rc=r===1?'row1':r===2?'row2':r===3?'row3':'';
        return (<tr key={p} className={rc}>
          <td><div className={`rank-circle ${r<=3?'r'+r:'ro'}`}>{r}</div></td>
          <td style={{fontWeight:700,fontSize:'1rem'}}>{p}</td>
          <td style={{textAlign:'center'}}>{teamPts}</td>
          <td style={{textAlign:'center'}}>{predPts}</td>
          <td style={{textAlign:'center',fontWeight:700,fontSize:'1.1rem',color:'#1B6B2F'}}>{total}</td>
          <td style={{textAlign:'center'}}>{teams}</td>
        </tr>);
      })}</tbody>
    </table></div>
  </div>);
}

// ── Participant Tab ───────────────────────────────────────────────────────────
function ParticipantTab({name}){
  const auction=useData('auction'); const tr=useData('tournamentResults');
  const mr=useData('matchResults'); const allPreds=useData('predictions');
  const eg=useData('extraGames');
  const preds=allPreds[name]||{};
  const setPred=(id,side,v)=>dataSet(`predictions/${name}/${id}/${side}`,v===''?null:Number(v));
  const myTeams=useMemo(()=>TEAMS.filter(([t])=>auction[tk(t)]?.owner===name),[auction,name]);
  const teamPts=myTeams.reduce((a,[t])=>{const r=tr[tk(t)]; return a+(r?ROUND_PTS[r]||0:0);},0);
  const predCount=MATCHES.filter(([id])=>preds[id]?.h!=null&&preds[id]?.a!=null).length;
  const bonusPts=MATCHES.reduce((a,[id])=>{
    const pr=preds[id]||{}; const m=mr[id]||{};
    if(pr.h==null||pr.h===''||pr.a==null||pr.a==='') return a;
    if(m.home==null||m.away==null) return a;
    if(Number(m.home)===0&&Number(m.away)===0) return a;
    if(Number(m.home)===1&&Number(m.away)===1) return a;
    return Number(pr.h)===Number(m.home)&&Number(pr.a)===Number(m.away)?a+5:a;
  },0);
  const spent=myTeams.reduce((a,[t])=>a+(auction[tk(t)]?.price||0),0);
  const budLeft=200-spent-(eg[name]||0)*5;
  return (<div>
    <div className="page-title">⚽ {name}</div>
    <div className="summary-grid">
      <div className="sum-card"><div className="val">{teamPts}</div><div className="lbl">Team Points</div></div>
      <div className="sum-card"><div className="val" style={{color:'#F9A825'}}>{bonusPts}</div><div className="lbl">Bonus Points</div></div>
      <div className="sum-card"><div className="val">{teamPts+bonusPts}</div><div className="lbl">Total Points</div></div>
    </div>
    <div className="card">
      <div className="card-header">My Teams ({myTeams.length})</div>
      {myTeams.length===0
        ? <div style={{padding:'14px',color:'#666',fontSize:'.86rem'}}>No teams assigned yet — check back after the auction.</div>
        : <table><thead><tr><th>Team</th><th>Grp</th><th>Round</th><th>Points</th></tr></thead>
          <tbody>
            {myTeams.map(([t,g])=>{const r=tr[tk(t)]||''; return (<tr key={t}>
              <td style={{fontWeight:600}}>{t}</td><td><span className="badge bg">{g}</span></td>
              <td>{r?<span className="badge bc">{r}</span>:<span style={{color:'#aaa'}}>TBD</span>}</td>
              <td>{r!==''&&<span className="badge bb">{ROUND_PTS[r]} pts</span>}</td>
            </tr>);})}
            <tr style={{background:'#f0fdf4'}}><td colSpan="3" style={{fontWeight:700,textAlign:'right'}}>Total:</td><td><strong>{teamPts} pts</strong></td></tr>
          </tbody></table>}
    </div>
    <div className="card">
      <div className="card-header">Score Predictions</div>
      <div style={{padding:'10px 14px 0'}}>
        <p style={{fontSize:'.81rem',color:'#555',marginBottom:8}}>Enter predicted scores for up to 20 games. Correct exact scores = +5 pts (0-0 and 1-1 excluded). Budget remaining: <strong style={{color:budLeft<0?'#dc2626':'#166534'}}>${budLeft}</strong> &nbsp;|&nbsp; Predictions: <strong>{predCount}/20</strong></p>
      </div>
      <table><thead><tr><th>#</th><th>Grp</th><th>Date</th><th>Home</th><th style={{textAlign:'center'}}>Your Pick</th><th>Away</th><th style={{textAlign:'center'}}>Actual</th><th>Bonus</th></tr></thead>
      <tbody>{MATCHES.map(([id,g,date,home,away])=>{
        const pr=preds[id]||{}; const m=mr[id]||{};
        const hasPred=pr.h!=null&&pr.h!==''&&pr.a!=null&&pr.a!=='';
        const hasAct=m.home!=null&&m.away!=null;
        let bonus=''; let rowCls='';
        if(hasPred&&hasAct){
          const excl=(Number(m.home)===0&&Number(m.away)===0)||(Number(m.home)===1&&Number(m.away)===1);
          if(excl){bonus='—';}
          else if(Number(pr.h)===Number(m.home)&&Number(pr.a)===Number(m.away)){bonus='+5';rowCls='correct';}
          else{bonus='0';rowCls='incorrect';}
        }
        return (<tr key={id} className={rowCls}>
          <td style={{color:'#aaa',width:28}}>{id}</td>
          <td><span className="badge bg">{g}</span></td>
          <td style={{fontSize:'.76rem',whiteSpace:'nowrap'}}>{date}</td>
          <td style={{minWidth:120,fontWeight:600,fontSize:'.83rem'}}>{home}</td>
          <td style={{minWidth:150}}><div className="score-box">
            <input className="score-input" type="number" min="0" max="20" value={pr.h??''} onChange={e=>setPred(id,'h',e.target.value)} placeholder="–"/>
            <span className="score-sep">–</span>
            <input className="score-input" type="number" min="0" max="20" value={pr.a??''} onChange={e=>setPred(id,'a',e.target.value)} placeholder="–"/>
          </div></td>
          <td style={{minWidth:120,fontWeight:600,fontSize:'.83rem'}}>{away}</td>
          <td style={{textAlign:'center',fontSize:'.86rem',color:'#666'}}>{hasAct?`${m.home} – ${m.away}`:'—'}</td>
          <td style={{textAlign:'center',fontWeight:700,color:bonus==='+5'?'#166534':'#dc2626'}}>{bonus}</td>
        </tr>);
      })}</tbody></table>
    </div>
  </div>);
}

// ── App Shell ─────────────────────────────────────────────────────────────────
function App(){
  const [tab,setTab]=useState('leaderboard');
  const [showFBModal,setShowFBModal]=useState(false);
  const hasFB=!!lsGet('fbConfig');
  const tabs=[
    {id:'leaderboard',label:'🏆 Leaderboard'},
    {id:'auction',label:'🔨 Auction'},
    {id:'matchresults',label:'⚽ Match Results'},
    {id:'tournament',label:'📋 Tournament Results'},
  ];
  return (<>
    {showFBModal && <FirebaseModal onClose={ok=>{setShowFBModal(false); if(ok) location.reload();}}/>}
    <div style={{background:'#1B6B2F',color:'#fff',padding:'6px 16px',fontSize:'.78rem',display:'flex',alignItems:'center',justifyContent:'space-between'}}>
      <span>{hasFB ? '🔗 Firebase connected — data syncs across all devices' : '💾 Saving locally in this browser only'}</span>
      <button onClick={()=>setShowFBModal(true)} style={{background:'rgba(255,255,255,.2)',border:'1px solid rgba(255,255,255,.4)',color:'#fff',padding:'3px 10px',borderRadius:4,cursor:'pointer',fontSize:'.75rem'}}>{hasFB?'Change DB':'Connect Firebase →'}</button>
    </div>
    <div className="app">
      <div className="sidebar">
        <div className="sidebar-title">⚽ World Cup Pool<span>2026 Canada · Mexico · USA</span></div>
        <div className="sidebar-section">
          {tabs.map(t=><button key={t.id} className={'nav-btn'+(tab===t.id?' active':'')} onClick={()=>setTab(t.id)}>{t.label}</button>)}
        </div>
        <div className="sidebar-section">
          <div className="sidebar-label">Participants</div>
          {PARTICIPANTS.map(p=><button key={p} className={'nav-btn'+(tab===p?' active':'')} onClick={()=>setTab(p)}>{p}</button>)}
        </div>
        <div className="sidebar-footer">
          {hasFB&&<button onClick={clearFirebaseConfig}>Disconnect Firebase</button>}
        </div>
      </div>
      <div className="main">
        {tab==='leaderboard'&&<LeaderboardTab/>}
        {tab==='auction'&&<AuctionTab/>}
        {tab==='matchresults'&&<MatchResultsTab/>}
        {tab==='tournament'&&<TournamentResultsTab/>}
        {PARTICIPANTS.includes(tab)&&<ParticipantTab name={tab}/>}
      </div>
    </div>
  </>);
}
ReactDOM.createRoot(document.getElementById('root')).render(<App/>);
</script>
</body>
</html>"""

with open('/sessions/blissful-upbeat-maxwell/mnt/outputs/worldcuppool/index.html','w') as f:
    f.write(html)
print(f"Written: {len(html)} chars, lines: {html.count(chr(10))}")
