const display = document.getElementById('display');
let current = '';

function updateDisplay(txt){
  display.textContent = txt || '0';
}

async function evaluate(expr){
  try{
    const res = await fetch('/api/evaluate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({expr})});
    const j = await res.json();
    if(res.ok) return j.result;
    throw new Error(j.error||'Invalid');
  }catch(e){
    return String(e.message);
  }
}

document.querySelector('.buttons').addEventListener('click', async (e)=>{
  const t = e.target;
  if(!t) return;
  const val = t.getAttribute('data-value');
  const action = t.getAttribute('data-action');
  if(action==='clear'){
    current=''; updateDisplay('0'); return;
  }
  if(action==='posneg'){
    if(current) current = (parseFloat(current)*-1).toString(); updateDisplay(current); return;
  }
  if(action==='percent'){
    if(current) current = (parseFloat(current)/100).toString(); updateDisplay(current); return;
  }
  if(val){
    if(val==='0' && current==='0') return;
    if(val==='.' && current.includes('.')) return;
    // append value
    current += val;
    updateDisplay(current);
    return;
  }
  if(t.id==='equals' || val=='='){
    if(!current) return;
    const result = await evaluate(current);
    current = String(result);
    updateDisplay(current);
  }
});

// keyboard support
window.addEventListener('keydown', async (e)=>{
  if((/^[0-9\+\-\*\/\.%\(\)]$/).test(e.key) || e.key==='.'){
    current += e.key; updateDisplay(current);
    return;
  }
  if(e.key==='Enter' || e.key==='='){
    const result = await evaluate(current);
    current = String(result); updateDisplay(current);
    return;
  }
  if(e.key==='Backspace'){
    current = current.slice(0,-1); updateDisplay(current);
    return;
  }
  if(e.key.toLowerCase()==='c'){
    current=''; updateDisplay('0'); return;
  }
});
