"use strict";
const box=document.querySelector(".explorer");
const opts=[...box.querySelectorAll("button")];
function show(){
  const face=box.querySelector('[data-face][aria-pressed="true"]').dataset.face;
  const count=Number(box.querySelector('[data-l][aria-pressed="true"]').dataset.l);
  const row=document.querySelector('[data-model="'+face+count+'"]');
  const n=Number(row.cells[2].textContent);
  const odd=n%2===1;
  const stack=document.getElementById("stack");
  stack.replaceChildren();
  let layer=0;
  for(let i=0;i<count;i++){
    const gd=(i%2===0)===(face==="Gd");
    const plane=document.createElement("div");
    if(gd){
      plane.className="magnetic";
      plane.innerHTML="GdO <span"+(layer%2?' class="flip"':'')+"><b>→</b><b>←</b></span>";
      layer++;
    }else plane.textContent="AlO₂";
    stack.append(plane);
  }
  const result=document.getElementById("prediction");
  result.innerHTML='<div class="kicker">'+n+' Gd planes · '+(odd?'Odd':'Even')+'</div><h3>'+
    (odd?'Splitting allowed':'Spin degenerate')+'</h3><p>'+
    (odd?'Reflection through the middle GdO plane preserves spin labels. The surface contrasts add.':'Inversion exchanges opposite spins. Combined inversion and time reversal (PT) protect spin degeneracy.')+
    '</p><strong>'+row.cells[4].textContent+' meV</strong><small>Relaxed S₈'+(odd?' at q₀':' · numerical residual')+'</small>';
}
for(const btn of opts) btn.addEventListener("click",()=>{
  for(const b of btn.parentElement.querySelectorAll("button")) b.setAttribute("aria-pressed",String(b===btn));
  show();
});
show();
box.hidden=false;
