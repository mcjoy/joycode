const form = document.getElementById('city-form');
const input = document.getElementById('city-input');
const result = document.getElementById('result');
const cityName = document.getElementById('city-name');
const temp = document.getElementById('temp');
const desc = document.getElementById('desc');
const icon = document.getElementById('icon');
const errorBox = document.getElementById('error');
const raw = document.getElementById('raw');

function showError(msg){
  errorBox.textContent = msg; errorBox.classList.remove('hidden');
}

function clearError(){ errorBox.classList.add('hidden'); errorBox.textContent=''; }

form.addEventListener('submit', async (e)=>{
  e.preventDefault();
  clearError();
  const city = input.value.trim();
  if(!city){ showError('Please enter a city'); return; }
  try{
    const res = await fetch('/api/weather',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({city})});
    const j = await res.json();
    if(!res.ok){ showError(j.error || j.detail || 'Failed'); return; }
    cityName.textContent = j.city || city;
    temp.textContent = j.temp !== undefined ? Math.round(j.temp) + '°C' : '';
    desc.textContent = j.desc || '';
    if(j.icon_url){ icon.src = j.icon_url; icon.alt = j.desc || '' }
    result.classList.remove('hidden');
    raw.textContent = JSON.stringify(j.raw, null, 2);
    raw.classList.remove('hidden');
  }catch(err){ showError(String(err)); }
});
