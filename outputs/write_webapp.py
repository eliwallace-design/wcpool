html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>2026 World Cup Pool</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Arial,sans-serif;background:#f0fdf4;color:#1a1a1a;min-height:100vh}
#setup-overlay{position:fixed;inset:0;background:rgba(0,0,0,.7);z-index:9999;display:flex;align-items:center;justify-content:center}
#setup-box{background:#fff;border-radius:12px;padding:32px;max-width:560px;width:90%;box-shadow:0 8px 32px rgba(0,0,0,.3)}
#setup-box h2{color:#1B6B2F;font-size:1.4rem;margin-bottom:12px}
#setup-box p{color:#444;font-size:.9rem;line-height:1.6;margin-bottom:10px}
#setup-box pre{background:#f3f4f6;border-radius:6px;padding:12px;font-size:.78rem;overflow-x:auto;margin:10px 0;border-left:3px solid #1B6B2F}
#setup-box input{width:100%;padding:8px 10px;border:1px solid #ccc;border-radius:6px;font-size:.9rem;margin:4px 0 8px}
#setup-box button{background:#1B6B2F;color:#fff;border:none;padding:10px 24px;border-radius:6px;cursor:pointer;font-size:1rem;width:100%;margin-top:6px}
#setup-box button:hover{background:#2E7D32}
.app{display:flex;min-height:100vh}
.sidebar{width:200px;background:#1B6B2F;color:#fff;flex-shrink:0;display:flex;flex-direction:column}
.sidebar-title{padding:18px 16px;font-size:1rem;font-weight:700;border-bottom:1px solid rgba(255,255,255,.2);line-height:1.3}
.sidebar-title span{font-size:.75rem;font-weight:400;opacity:.8;display:block}
.sidebar-section{padding:8px 0;border-bottom:1px solid rgba(255,255,255,.15)}
.sidebar-label{padding:6px 16px;font-size:.7rem;text-transform:uppercase;letter-spacing:.8px;opacity:.6}
.nav-btn{width:100%;text-align:left;padding:9px 16px;background:none;border:none;color:#fff;cursor:pointer;font-size:.88rem;font-family:Arial,sans-serif;transition:background .15s}
.nav-btn:hover{background:rgba(255,255,255,.12)}
.nav-btn.active{background:rgba(255,255,255,.22);font-weight:700}
.main{flex:1;padding:24px;overflow-x:auto}
.page-title{font-size:1.5rem;font-weight:700;color:#1B6B2F;margin-bottom:20px;display:flex;align-items:center;gap:8px}
.card{background:#fff;border-radius:10px;box-shadow:0 1px 6px rgba(0,0,0,.08);overflow:hidden;margin-bottom:20px}
.card-header{background:#1B6B2F;color:#fff;padding:12px 18px;font-weight:700;font-size:.95rem}
table{width:100%;border-collapse:collapse;font-size:.88rem}
thead th{background:#1B6B2F;color:#fff;padding:9px 12px;text-align:left;font-size:.82rem;white-space:nowrap}
tbody tr:nth-child(even){background:#f0fdf4}
tbody tr:hover{background:#dcfce7}
td{padding:8px 12px;border-bottom:1px solid #e5e7eb;vertical-align:middle}
input[type=number],input[type=text]{padding:5px 8px;border:1px solid #ccc;border-radius:5px;font-size:.85rem;width:100%;background:#dbeafe}
input[type=number]:focus,input[type=text]:focus{outline:none;border-color:#1B6B2F;box-shadow:0 0 0 2px rgba(27,107,47,.15)}
select{padding:5px 8px;border:1px solid #ccc;border-radius:5px;font-size:.85rem;background:#dbeafe;cursor:pointer;width:100%}
select:focus{outline:none;border-color:#1B6B2F}
.badge{display:inline-block;padding:2px 8px;border-radius:12px;font-size:.75rem;font-weight:700}
.badge-green{background:#dcfce7;color:#166534}
.badge-gold{background:#fef3c7;color:#92400e}
.badge-gray{background:#f3f4f6;color:#6b7280}
.score-box{display:flex;align-items:center;gap:6px}
.score-input{width:52px!important;text-align:center}
.score-sep{font-weight:700;color:#666;font-size:1rem}
.pts-cell{font-weight:700;color:#1B6B2F;text-align:center}
.summary-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:20px}
.summary-card{background:#fff;border-radius:10px;box-shadow:0 1px 6px rgba(0,0,0,.08);padding:16px;text-align:center}
.summary-card .val{font-size:2rem;font-weight:700;color:#1B6B2F}
.summary-card .lbl{font-size:.8rem;color:#666;margin-top:4px}
.leaderboard-rank{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:1rem;margin:0 auto}
.rank-1{background:#F9A825;color:#fff}
.rank-2{background:#9ca3af;color:#fff}
.rank-3{background:#cd7c3f;color:#fff}
.rank-other{background:#e5e7eb;color:#374151}
.lb-row-1{background:#fffbeb!important}
.lb-row-2{background:#f9fafb!important}
.lb-row-3{background:#fff5f0!important}
.tab-pills{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:20px}
.tab-pill{padding:6px 14px;border-radius:20px;border:1px solid #ccc;background:#fff;cursor:pointer;font-size:.82rem;transition:all .15s}
.tab-pill.active{background:#1B6B2F;color:#fff;border-color:#1B6B2F}
.save-btn{background:#1B6B2F;color:#fff;border:none;padding:6px 16px;border-radius:6px;cursor:pointer;font-size:.82rem;white-space:nowrap}
.save-btn:hover{background:#2E7D32}
.info-bar{background:#e0f2fe;border:1px solid #bae6fd;border-radius:8px;padding:10px 14px;font-size:.84rem;color:#0369a1;margin-bottom:16px}
.correct{background:#dcfce7!important}
.incorrect{background:#fee2e2!important}
.pred-note{font-size:.75rem;color:#666;margin-bottom:8px}
@media(max-width:700px){.app{flex-direction:column}.sidebar{width:100%;flex-direction:row;flex-wrap:wrap;padding:8px}.sidebar-title{display:none}.nav-btn{padding:6px 10px;font-size:.78rem}.main{padding:12px}.summary-grid{grid-template-columns:repeat(2,1fr)}}
</style>
</head>
<body>
<div id="setup-overlay" style="display:none">
  <div id="setup-box">
    <h2>⚙️ Firebase Setup Required</h2>
    <p>This app uses Firebase to sync data across all devices in real time. Setup takes ~5 minutes and is completely free.</p>
    <p><strong>Steps:</strong></p>
    <pre>1. Go to https://console.firebase.google.com
2. Click "Add project" → name it (e.g. worldcuppool)
3. Disable Google Analytics → Create project
4. Click "Realtime Database" → Create database
5. Choose "Start in test mode" → Enable
6. Click ⚙️ Project Settings → scroll to "Your apps"
7. Click &lt;/&gt; (Web) → Register → copy the config</pre>
    <p>Paste your Firebase config values below:</p>
    <input id="cfg-api" placeholder="apiKey" />
    <input id="cfg-db" placeholder="databaseURL  (ends in .firebaseio.com)" />
    <input id="cfg-proj" placeholder="projectId" />
    <input id="cfg-app" placeholder="appId" />
    <button onclick="saveFirebaseConfig()">Save & Connect</button>
  </div>
</div>
<div id="root"></div>
<script src="https://www.gstatic.com/firebasejs/9.22.2/firebase-app-compat.js"></script>
<script src="https://www.gstatic.com/firebasejs/9.22.2/firebase-database-compat.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react/18.2.0/umd/react.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.2.0/umd/react-dom.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/babel-standalone/7.23.2/babel.min.js"></script>
<script>
// ── Firebase config management ──────────────────────────────────────────────
let db = null;
function loadConfig(){
  const s = localStorage.getItem('fbConfig');
  return s ? JSON.parse(s) : null;
}
function saveFirebaseConfig(){
  const cfg = {
    apiKey: document.getElementById('cfg-api').value.trim(),
    databaseURL: document.getElementById('cfg-db').value.trim(),
    projectId: document.getElementById('cfg-proj').value.trim(),
    appId: document.getElementById('cfg-app').value.trim(),
    authDomain: document.getElementById('cfg-proj').value.trim()+'.firebaseapp.com',
    storageBucket: document.getElementById('cfg-proj').value.trim()+'.appspot.com',
    messagingSenderId: '000000000000'
  };
  if(!cfg.apiKey||!cfg.databaseURL||!cfg.projectId||!cfg.appId){
    alert('Please fill in all fields.'); return;
  }
  localStorage.setItem('fbConfig', JSON.stringify(cfg));
  location.reload();
}
function initFirebase(){
  const cfg = loadConfig();
  if(!cfg){ document.getElementById('setup-overlay').style.display='flex'; return false; }
  try{
    firebase.initializeApp(cfg);
    db = firebase.database();
    return true;
  }catch(e){ document.getElementById('setup-overlay').style.display='flex'; return false; }
}
initFirebase();
</script>
<script type="text/babel">
const {useState,useEffect,useCallback,useMemo} = React;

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

// ── Firebase helpers ─────────────────────────────────────────────────────────
function fbSet(path, val){ if(db) db.ref(path).set(val); }
function useFbVal(path, def){
  const [val, setVal] = useState(def);
  useEffect(()=>{
    if(!db) return;
    const ref = db.ref(path);
    ref.on('value', snap => setVal(snap.val() ?? def));
    return ()=>ref.off();
  },[path]);
  return val;
}

// ── Auction Tab ──────────────────────────────────────────────────────────────
function AuctionTab(){
  const auction = useFbVal('auction', {});
  const setOwner = (team,v) => fbSet(`auction/${team.replace(/[.#$/\[\]]/g,'_')}/owner`, v||null);
  const setPrice = (team,v) => fbSet(`auction/${team.replace(/[.#$/\[\]]/g,'_')}/price`, v===''?null:Number(v));
  const setExtraGames = (p,v) => fbSet(`extraGames/${p}`, v===''?0:Number(v));
  const extraGames = useFbVal('extraGames', {});

  const spent = useMemo(()=>{
    const s = {};
    PARTICIPANTS.forEach(p=>s[p]=0);
    TEAMS.forEach(([t])=>{
      const k=t.replace(/[.#$/\[\]]/g,'_');
      if(auction[k]?.owner && auction[k]?.price) s[auction[k].owner]=(s[auction[k].owner]||0)+Number(auction[k].price);
    });
    return s;
  },[auction]);

  return (
    <div>
      <div className="page-title">🔨 Auction Tracker</div>
      <div className="info-bar">Blue cells are editable. Teams are listed alphabetically. Bid in $5 increments.</div>
      <div className="card">
        <div className="card-header">Team Assignments</div>
        <table>
          <thead><tr><th>#</th><th>Team</th><th>Group</th><th>Owner</th><th>Price Paid</th></tr></thead>
          <tbody>
            {TEAMS.map(([team,grp],i)=>{
              const k=team.replace(/[.#$/\[\]]/g,'_');
              const d=auction[k]||{};
              return (
                <tr key={team}>
                  <td style={{color:'#999',width:36}}>{i+1}</td>
                  <td style={{fontWeight:600}}>{team}</td>
                  <td><span className="badge badge-green">{grp}</span></td>
                  <td style={{minWidth:140}}>
                    <select value={d.owner||''} onChange={e=>setOwner(team,e.target.value)}>
                      <option value="">— unassigned —</option>
                      {PARTICIPANTS.map(p=><option key={p} value={p}>{p}</option>)}
                    </select>
                  </td>
                  <td style={{width:130}}>
                    <div style={{display:'flex',alignItems:'center',gap:4}}>
                      <span style={{color:'#888'}}>$</span>
                      <input type="number" min="0" step="5" value={d.price??''} onChange={e=>setPrice(team,e.target.value)} style={{width:80}} placeholder="0"/>
                    </div>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
      <div className="card">
        <div className="card-header">Budget Tracker</div>
        <table>
          <thead><tr><th>Participant</th><th>Budget</th><th>Spent</th><th>Remaining</th><th>Extra Games</th><th>Game Cost</th><th>Final Budget</th><th>Teams Owned</th></tr></thead>
          <tbody>
            {PARTICIPANTS.map(p=>{
              const s=spent[p]||0; const eg=extraGames[p]||0;
              const rem=200-s; const egCost=eg*5; const final=rem-egCost;
              const owned=TEAMS.filter(([t])=>auction[t.replace(/[.#$/\[\]]/g,'_')]?.owner===p).length;
              return (
                <tr key={p}>
                  <td style={{fontWeight:700}}>{p}</td>
                  <td>$200</td>
                  <td style={{color:'#dc2626'}}>${s}</td>
                  <td style={{color: rem<0?'#dc2626':'#166534',fontWeight:600}}>${rem}</td>
                  <td style={{width:100}}>
                    <input type="number" min="0" value={eg} onChange={e=>setExtraGames(p,e.target.value)} style={{width:70}}/>
                  </td>
                  <td style={{color:'#dc2626'}}>-${egCost}</td>
                  <td style={{fontWeight:700,color:final<0?'#dc2626':'#166534'}}>${final}</td>
                  <td style={{textAlign:'center'}}>{owned}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ── Match Results Tab ────────────────────────────────────────────────────────
function MatchResultsTab(){
  const results = useFbVal('matchResults', {});
  const setScore = (id,side,v) => fbSet(`matchResults/${id}/${side}`, v===''?null:Number(v));
  const [grpFilter, setGrpFilter] = useState('All');
  const groups = ['All','A','B','C','D','E','F','G','H','I','J','K','L'];
  const filtered = grpFilter==='All' ? MATCHES : MATCHES.filter(m=>m[1]===grpFilter);
  return (
    <div>
      <div className="page-title">⚽ Match Results</div>
      <div className="info-bar">Enter actual scores as games are played. All participant tabs update automatically.</div>
      <div className="tab-pills">
        {groups.map(g=><button key={g} className={`tab-pill${grpFilter===g?' active':''}`} onClick={()=>setGrpFilter(g)}>Group {g}</button>)}
      </div>
      <div className="card">
        <table>
          <thead><tr><th>#</th><th>Grp</th><th>Date</th><th>Home Team</th><th style={{textAlign:'center'}}>Score</th><th>Away Team</th><th>Result</th></tr></thead>
          <tbody>
            {filtered.map(([id,grp,date,home,away])=>{
              const d=results[id]||{};
              const h=d.home??''; const a=d.away??'';
              const played=h!==''&&h!==null&&a!==''&&a!==null;
              const res=played?(Number(h)>Number(a)?home+' Win':Number(a)>Number(h)?away+' Win':'Draw'):'';
              return (
                <tr key={id}>
                  <td style={{color:'#999',width:36}}>{id}</td>
                  <td><span className="badge badge-green">{grp}</span></td>
                  <td style={{whiteSpace:'nowrap',fontSize:'.8rem'}}>{date}</td>
                  <td style={{fontWeight:600,minWidth:140}}>{home}</td>
                  <td style={{minWidth:160}}>
                    <div className="score-box" style={{justifyContent:'center'}}>
                      <input className="score-input" type="number" min="0" max="20" value={h} onChange={e=>setScore(id,'home',e.target.value)} placeholder="–"/>
                      <span className="score-sep">–</span>
                      <input className="score-input" type="number" min="0" max="20" value={a} onChange={e=>setScore(id,'away',e.target.value)} placeholder="–"/>
                    </div>
                  </td>
                  <td style={{fontWeight:600,minWidth:140}}>{away}</td>
                  <td>{played && <span className="badge badge-gray">{res}</span>}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ── Tournament Results Tab ───────────────────────────────────────────────────
function TournamentResultsTab(){
  const tResults = useFbVal('tournamentResults', {});
  const auction = useFbVal('auction', {});
  const setRound = (team,v) => fbSet(`tournamentResults/${team.replace(/[.#$/\[\]]/g,'_')}`, v||null);
  const [grpFilter, setGrpFilter] = useState('All');
  const groups = ['All','A','B','C','D','E','F','G','H','I','J','K','L'];
  const filtered = grpFilter==='All' ? TEAMS : TEAMS.filter(([,g])=>g===grpFilter);
  return (
    <div>
      <div className="page-title">🏆 Tournament Results</div>
      <div className="info-bar">Set each team's elimination round. Points auto-calculate on the Leaderboard and participant pages.</div>
      <div className="tab-pills">
        {groups.map(g=><button key={g} className={`tab-pill${grpFilter===g?' active':''}`} onClick={()=>setGrpFilter(g)}>Group {g}</button>)}
      </div>
      <div className="card">
        <table>
          <thead><tr><th>Team</th><th>Group</th><th>Owner</th><th>Elimination Round</th><th>Points</th></tr></thead>
          <tbody>
            {filtered.map(([team,grp])=>{
              const k=team.replace(/[.#$/\[\]]/g,'_');
              const rnd=tResults[k]||'';
              const owner=auction[k]?.owner||'—';
              const pts=ROUND_PTS[rnd]??'';
              return (
                <tr key={team}>
                  <td style={{fontWeight:600}}>{team}</td>
                  <td><span className="badge badge-green">{grp}</span></td>
                  <td>{owner}</td>
                  <td style={{minWidth:200}}>
                    <select value={rnd} onChange={e=>setRound(team,e.target.value)}>
                      <option value="">— not set —</option>
                      {ROUNDS.map(r=><option key={r} value={r}>{r}</option>)}
                    </select>
                  </td>
                  <td className="pts-cell">{rnd&&<span className="badge badge-gold">{pts} pts</span>}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ── Leaderboard Tab ──────────────────────────────────────────────────────────
function LeaderboardTab(){
  const auction = useFbVal('auction', {});
  const tResults = useFbVal('tournamentResults', {});
  const predictions = useFbVal('predictions', {});
  const matchResults = useFbVal('matchResults', {});

  const scores = useMemo(()=>{
    return PARTICIPANTS.map(p=>{
      // team pts
      const teamPts = TEAMS.reduce((acc,[team])=>{
        const k=team.replace(/[.#$/\[\]]/g,'_');
        if(auction[k]?.owner===p && tResults[k]) return acc+(ROUND_PTS[tResults[k]]||0);
        return acc;
      },0);
      // prediction pts
      const preds = predictions[p]||{};
      const predPts = MATCHES.reduce((acc,[id,,,,])=>{
        const pr=preds[id]||{}; const mr=matchResults[id]||{};
        if(pr.h===undefined||pr.h===null||pr.h===''||pr.a===undefined||pr.a===null||pr.a==='') return acc;
        if(mr.home===undefined||mr.home===null||mr.away===undefined||mr.away===null) return acc;
        if(Number(mr.home)===0&&Number(mr.away)===0) return acc;
        if(Number(mr.home)===1&&Number(mr.away)===1) return acc;
        if(Number(pr.h)===Number(mr.home)&&Number(pr.a)===Number(mr.away)) return acc+5;
        return acc;
      },0);
      const teamsOwned = TEAMS.filter(([t])=>auction[t.replace(/[.#$/\[\]]/g,'_')]?.owner===p).length;
      return {p, teamPts, predPts, total:teamPts+predPts, teamsOwned};
    }).sort((a,b)=>b.total-a.total);
  },[auction,tResults,predictions,matchResults]);

  return (
    <div>
      <div className="page-title">🏆 Leaderboard</div>
      <div className="summary-grid">
        <div className="summary-card">
          <div className="val">{scores[0]?.total||0}</div>
          <div className="lbl">🥇 Leading Score</div>
        </div>
        <div className="summary-card">
          <div className="val">{scores[0]?.p||'—'}</div>
          <div className="lbl">Current Leader</div>
        </div>
        <div className="summary-card">
          <div className="val">{MATCHES.filter(([id])=>matchResults?.[id]?.home!=null).length||0}</div>
          <div className="lbl">Matches Played</div>
        </div>
      </div>
      <div className="card">
        <table>
          <thead>
            <tr>
              <th style={{textAlign:'center'}}>Rank</th>
              <th>Participant</th>
              <th style={{textAlign:'center'}}>Team Pts</th>
              <th style={{textAlign:'center'}}>Prediction Pts</th>
              <th style={{textAlign:'center'}}>Total Pts</th>
              <th style={{textAlign:'center'}}>Teams</th>
            </tr>
          </thead>
          <tbody>
            {scores.map(({p,teamPts,predPts,total,teamsOwned},i)=>{
              const rank=i+1;
              const rowClass=rank===1?'lb-row-1':rank===2?'lb-row-2':rank===3?'lb-row-3':'';
              return (
                <tr key={p} className={rowClass}>
                  <td>
                    <div className={`leaderboard-rank rank-${rank>3?'other':rank}`}>{rank}</div>
                  </td>
                  <td style={{fontWeight:700,fontSize:'1rem'}}>{p}</td>
                  <td style={{textAlign:'center'}}>{teamPts}</td>
                  <td style={{textAlign:'center'}}>{predPts}</td>
                  <td style={{textAlign:'center',fontWeight:700,fontSize:'1.1rem',color:'#1B6B2F'}}>{total}</td>
                  <td style={{textAlign:'center'}}>{teamsOwned}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ── Participant Tab ──────────────────────────────────────────────────────────
function ParticipantTab({name}){
  const auction = useFbVal('auction',{});
  const tResults = useFbVal('tournamentResults',{});
  const matchResults = useFbVal('matchResults',{});
  const allPreds = useFbVal('predictions',{});
  const preds = allPreds[name]||{};
  const extraGames = useFbVal('extraGames',{});

  const myTeams = useMemo(()=>TEAMS.filter(([t])=>auction[t.replace(/[.#$/\[\]]/g,'_')]?.owner===name),[auction,name]);

  const setPred = useCallback((id,side,v)=>{
    fbSet(`predictions/${name}/${id}/${side}`, v===''?null:Number(v));
  },[name]);

  const teamPts = myTeams.reduce((acc,[t])=>{
    const k=t.replace(/[.#$/\[\]]/g,'_');
    return acc+(ROUND_PTS[tResults[k]]||0);
  },0);

  const predCount = MATCHES.filter(([id])=>preds[id]?.h!=null&&preds[id]?.a!=null).length;

  const bonusPts = MATCHES.reduce((acc,[id])=>{
    const pr=preds[id]||{}; const mr=matchResults[id]||{};
    if(pr.h==null||pr.h===''||pr.a==null||pr.a==='') return acc;
    if(mr.home==null||mr.away==null) return acc;
    if(Number(mr.home)===0&&Number(mr.away)===0) return acc;
    if(Number(mr.home)===1&&Number(mr.away)===1) return acc;
    if(Number(pr.h)===Number(mr.home)&&Number(pr.a)===Number(mr.away)) return acc+5;
    return acc;
  },0);

  const spent = TEAMS.reduce((acc,[t])=>{
    const k=t.replace(/[.#$/\[\]]/g,'_');
    if(auction[k]?.owner===name) return acc+(auction[k]?.price||0);
    return acc;
  },0);
  const eg=extraGames[name]||0;
  const budgetLeft=200-spent-eg*5;

  return (
    <div>
      <div className="page-title">⚽ {name}</div>
      <div className="summary-grid">
        <div className="summary-card"><div className="val" style={{color:'#1B6B2F'}}>{teamPts}</div><div className="lbl">Team Points</div></div>
        <div className="summary-card"><div className="val" style={{color:'#F9A825'}}>{bonusPts}</div><div className="lbl">Bonus Points</div></div>
        <div className="summary-card"><div className="val">{teamPts+bonusPts}</div><div className="lbl">Total Points</div></div>
      </div>

      <div className="card">
        <div className="card-header">My Teams ({myTeams.length})</div>
        {myTeams.length===0 ? (
          <div style={{padding:'16px',color:'#666',fontSize:'.88rem'}}>No teams assigned yet — check back after the auction.</div>
        ) : (
          <table>
            <thead><tr><th>Team</th><th>Group</th><th>Elimination Round</th><th>Points</th></tr></thead>
            <tbody>
              {myTeams.map(([t,g])=>{
                const k=t.replace(/[.#$/\[\]]/g,'_');
                const rnd=tResults[k]||'—';
                const pts=ROUND_PTS[rnd]??'';
                return (
                  <tr key={t}>
                    <td style={{fontWeight:600}}>{t}</td>
                    <td><span className="badge badge-green">{g}</span></td>
                    <td>{rnd!=='—'?<span className="badge badge-gray">{rnd}</span>:<span style={{color:'#999'}}>TBD</span>}</td>
                    <td className="pts-cell">{pts!==''&&<span className="badge badge-gold">{pts} pts</span>}</td>
                  </tr>
                );
              })}
              <tr style={{background:'#f0fdf4'}}>
                <td colSpan="3" style={{fontWeight:700,textAlign:'right'}}>Total Team Points:</td>
                <td className="pts-cell"><strong>{teamPts}</strong></td>
              </tr>
            </tbody>
          </table>
        )}
      </div>

      <div className="card">
        <div className="card-header">Score Predictions</div>
        <div style={{padding:'12px 16px 0'}}>
          <p className="pred-note">Enter predicted scores for up to 20 games. Exact scores earn 5 pts (0-0 and 1-1 results excluded). Budget remaining: <strong style={{color:budgetLeft<0?'#dc2626':'#166534'}}>${budgetLeft}</strong> | Predictions entered: <strong>{predCount}/20</strong></p>
        </div>
        <table>
          <thead>
            <tr>
              <th>#</th><th>Grp</th><th>Date</th><th>Home</th><th style={{textAlign:'center'}}>Your Pick</th><th>Away</th><th style={{textAlign:'center'}}>Actual</th><th>Bonus</th>
            </tr>
          </thead>
          <tbody>
            {MATCHES.map(([id,grp,date,home,away])=>{
              const pr=preds[id]||{}; const mr=matchResults[id]||{};
              const hasPred=pr.h!=null&&pr.h!==''&&pr.a!=null&&pr.a!=='';
              const hasActual=mr.home!=null&&mr.away!=null;
              let bonus=''; let rowClass='';
              if(hasPred&&hasActual){
                const excluded=(Number(mr.home)===0&&Number(mr.away)===0)||(Number(mr.home)===1&&Number(mr.away)===1);
                if(excluded){ bonus='—'; }
                else if(Number(pr.h)===Number(mr.home)&&Number(pr.a)===Number(mr.away)){ bonus='+5'; rowClass='correct'; }
                else{ bonus='0'; rowClass=hasPred?'incorrect':''; }
              }
              return (
                <tr key={id} className={rowClass}>
                  <td style={{color:'#999',width:30}}>{id}</td>
                  <td><span className="badge badge-green">{grp}</span></td>
                  <td style={{fontSize:'.78rem',whiteSpace:'nowrap'}}>{date}</td>
                  <td style={{minWidth:130,fontWeight:600,fontSize:'.85rem'}}>{home}</td>
                  <td style={{minWidth:160}}>
                    <div className="score-box" style={{justifyContent:'center'}}>
                      <input className="score-input" type="number" min="0" max="20" value={pr.h??''} onChange={e=>setPred(id,'h',e.target.value)} placeholder="–"/>
                      <span className="score-sep">–</span>
                      <input className="score-input" type="number" min="0" max="20" value={pr.a??''} onChange={e=>setPred(id,'a',e.target.value)} placeholder="–"/>
                    </div>
                  </td>
                  <td style={{minWidth:130,fontWeight:600,fontSize:'.85rem'}}>{away}</td>
                  <td style={{textAlign:'center',fontSize:'.88rem',color:'#555'}}>
                    {hasActual?`${mr.home} – ${mr.away}`:'—'}
                  </td>
                  <td style={{textAlign:'center',fontWeight:700,color:bonus==='+5'?'#166534':'#dc2626'}}>{bonus}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ── App Shell ─────────────────────────────────────────────────────────────────
function App(){
  const [tab, setTab] = useState('leaderboard');
  const tabs = [
    {id:'leaderboard',label:'🏆 Leaderboard'},
    {id:'auction',label:'🔨 Auction'},
    {id:'matchresults',label:'⚽ Match Results'},
    {id:'tournament',label:'📋 Tournament Results'},
  ];
  return (
    <div className="app">
      <div className="sidebar">
        <div className="sidebar-title">
          ⚽ World Cup Pool
          <span>2026 Canada·Mexico·USA</span>
        </div>
        <div className="sidebar-section">
          {tabs.map(t=>(
            <button key={t.id} className={`nav-btn${tab===t.id?' active':''}`} onClick={()=>setTab(t.id)}>{t.label}</button>
          ))}
        </div>
        <div className="sidebar-section">
          <div className="sidebar-label">Participants</div>
          {PARTICIPANTS.map(p=>(
            <button key={p} className={`nav-btn${tab===p?' active':''}`} onClick={()=>setTab(p)}>{p}</button>
          ))}
        </div>
        <div style={{marginTop:'auto',padding:'12px 16px',fontSize:'.72rem',opacity:.5}}>
          <button onClick={()=>{localStorage.removeItem('fbConfig');location.reload()}} style={{background:'none',border:'none',color:'#fff',cursor:'pointer',fontSize:'.72rem',opacity:.6}}>⚙ Change DB Config</button>
        </div>
      </div>
      <div className="main">
        {tab==='leaderboard' && <LeaderboardTab/>}
        {tab==='auction' && <AuctionTab/>}
        {tab==='matchresults' && <MatchResultsTab/>}
        {tab==='tournament' && <TournamentResultsTab/>}
        {PARTICIPANTS.includes(tab) && <ParticipantTab name={tab}/>}
      </div>
    </div>
  );
}

ReactDOM.createRoot(document.getElementById('root')).render(<App/>);
</script>
</body>
</html>"""

with open('/sessions/blissful-upbeat-maxwell/mnt/outputs/worldcuppool/index.html','w') as f:
    f.write(html)
print(f"Written: {len(html)} chars")
