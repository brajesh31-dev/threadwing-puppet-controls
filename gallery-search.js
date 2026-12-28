// No network or persistence: the gallery filter changes only local presentation.
const root=document.querySelector('.gallery-tools');
const input=root.querySelector('#gallery-search');
const clear=root.querySelector('#gallery-clear');
const count=root.querySelector('#gallery-count');
const empty=root.querySelector('#gallery-empty');
const entries=[...document.querySelectorAll('.collection .entry')];
function filter(){
  const terms=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  let visible=0;
  for(const entry of entries){
    const text=entry.dataset.name.toLowerCase();
    entry.hidden=!terms.every(term=>text.includes(term));
    if(!entry.hidden)visible++;
  }
  count.textContent=visible+' of '+entries.length+' controls';
  empty.hidden=visible!==0;
}
input.addEventListener('input',filter);
clear.addEventListener('click',()=>{input.value='';filter();input.focus()});
filter();
