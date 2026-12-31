(() => {
 'use strict';
 const by=id=>document.getElementById('gx-'+id);
 const button=(label,fn)=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.onclick=fn;return b};
 const sample=(name,mark,count)=>({name,mark,count});
 const tabs=['Auction House','Shops','Sell','My Shop','Sales & Purchases','Deliveries','Kits'];
 let slots,selected,drag,credit,listings,history,parcels,claimed,active;
 let lastTradeTap=null;
 const label=i=>i<9?'Hotbar '+(i+1):'Storage '+(i-8);
 const itemName=s=>s.name+' × '+s.count;
 const message=t=>by('msg').textContent=t;
 function reset(){
  lastTradeTap=null;
  slots=Array(36).fill(null);
  slots[0]=sample('Sapphire','◆',6);slots[2]=sample('Bread','🥖',12);slots[5]=sample('Compass','🧭',1);
  slots[9]=sample('Timber','🌲',32);slots[11]=sample('Honey','🍯',4);slots[16]=sample('Apple','🍎',8);
  slots[22]=sample('Carrot','🥕',16);slots[25]=sample('Fishing rod','🎣',1);
  listings=[{stack:sample('Amethyst','🔮',3),price:65},{stack:sample('Honey','🍯',8),price:40}];
  active=tabs[0];history=[];parcels=[];selected=drag=null;claimed=false;credit=250;
  render();message('Practice trades use sample credits only.')
 }
 function drawPack(){
  by('bar').replaceChildren();by('pack').replaceChildren();
  by('count').textContent=slots.filter(Boolean).length+' / 36 occupied';
  slots.forEach((s,i)=>{
   const b=button('',()=>pick(i));b.dataset.index=i;
   b.title=label(i)+' · '+(s?itemName(s):'Empty');b.setAttribute('aria-label',b.title);
   b.setAttribute('aria-pressed',String(i===selected));
   if(s){
    b.className='gx-filled';
    const icon=document.createElement('i');icon.textContent=s.mark;b.append(icon);
    const count=document.createElement('span');count.textContent=s.count;b.append(count);
    let suppress=false;
    b.onclick=e=>{if(!suppress||!e.detail)pick(i)};
    b.onpointerdown=e=>{
     if(e.button!==0||!e.isPrimary)return;
     suppress=false;drag={x:e.clientX,y:e.clientY,id:e.pointerId,from:i};b.setPointerCapture(e.pointerId)
    };
    const target=e=>document.elementFromPoint(e.clientX,e.clientY)?.closest('.gx-slots button');
    b.onpointermove=e=>{
     if(!drag||drag.id!==e.pointerId||drag.from!==i)return;
     if(!suppress&&Math.hypot(e.clientX-drag.x,e.clientY-drag.y)<6)return;
     suppress=true;drag.over?.classList.remove('gx-target');drag.over=target(e);drag.over?.classList.add('gx-target')
    };
    b.onpointerup=e=>{
     if(!drag||drag.id!==e.pointerId)return;
     const to=target(e);drag.over?.classList.remove('gx-target');drag=null;
     if(suppress&&to){selected=i;pick(Number(to.dataset.index))}
    };
    b.onpointercancel=b.onlostpointercapture=()=>{if(drag?.from===i){drag.over?.classList.remove('gx-target');drag=null}}
   }
   by(i<9?'bar':'pack').append(b)
  })
 }
 function pick(i){
  if(selected===null){
   if(!slots[i])return;
   selected=i;by('help').textContent=itemName(slots[i])+' selected. Choose a destination or press Escape.'
  }else{
   const from=selected;selected=null;
   [slots[i],slots[from]]=[slots[from],slots[i]];
   by('help').textContent=i===from?'Selection cancelled.':itemName(slots[i])+' moved to '+label(i)+'.';
  }
  drawPack();if(active==='Sell')market();by(i<9?'bar':'pack').querySelector('[data-index="'+i+'"]').focus({preventScroll:true})
 }
 document.addEventListener('keydown',e=>{if(e.key==='Escape'){drag?.over?.classList.remove('gx-target');drag=null;if(selected!==null)pick(selected)}});
 // Preserve the focused category across feed updates.
 const categories=tabs.map(t=>{
  const b=button(t,()=>{lastTradeTap=null;active=t;message('');market()});
  by('tabs').append(b);
  return b
 });
 // A new listing can slide under the pointer after the first tap.
 // Keep keyboard and assistive activation available immediately.
 function tradeAction(action,run){
  return e=>{
   if(e.detail>0){
    const now=e.timeStamp,x=e.clientX,y=e.clientY;
    const repeat=lastTradeTap && lastTradeTap.action===action && now-lastTradeTap.at<500 &&
     Math.hypot(x-lastTradeTap.x,y-lastTradeTap.y)<24;
    lastTradeTap={action,at:now,x,y};
    if(repeat)return
   }else lastTradeTap=null;
   run()
  }
 }
 function market(){
  by('wallet').textContent=credit+' demo credits';
  const out=by('feed'),returnToCategory=out.contains(document.activeElement);
  out.replaceChildren();
  categories.forEach((b,i)=>b.setAttribute('aria-pressed',String(tabs[i]===active)));
  function line(title,action,fn){
   const row=document.createElement('div');row.className='gx-line';
   const text=document.createElement('span');text.textContent=title;row.append(text);
   if(action)row.append(button(action,tradeAction(action,fn)));out.append(row)
  }
  if(active===tabs[0]||active==='My Shop'||active==='Shops'){
   for(const l of listings){
    if(active==='My Shop'&&!l.mine||active==='Shops'&&l.mine)continue;
    line(l.stack.mark+' '+itemName(l.stack)+' · '+l.price+' credits',l.mine?'Cancel listing':'Buy in demo',()=>{
     if(!l.mine&&credit<l.price)return message('Not enough demo credits.');
     listings.splice(listings.indexOf(l),1);parcels.push(l.stack);
     if(!l.mine){credit-=l.price;history.unshift('Bought '+itemName(l.stack)+' for '+l.price+' credits')}
     message('Collect the stack under Deliveries.');render()
    })
   }
   if(!out.childElementCount)line('No listings here. Try Sell to list a sample stack.')
  }else if(active==='Sell'){
   line('List one stack for 100 credits. A sample buyer pays immediately when you choose Complete sale in My Shop.');
   slots.forEach((s,i)=>{if(s)line(s.mark+' '+itemName(s),'List stack',()=>{
    slots[i]=null;listings.push({stack:s,mine:true,price:100});active='My Shop';render();message('Listing created.')
   })})
  }else if(active==='Sales & Purchases'){
   for(const entry of history)line(entry);
   if(!history.length)line('Your completed trades will appear here.')
  }else if(active==='Deliveries'){
   parcels.forEach((s,i)=>line(s.mark+' '+itemName(s),'Claim',()=>{
    const slot=slots.indexOf(null);if(slot<0)return message('Make space in your inventory.');
    slots[slot]=parcels.splice(i,1)[0];render();message('Delivered to '+label(slot)+'.')
   }));
   if(!parcels.length)line('All caught up. No items waiting.')
  }else line(claimed?'Starter kit collected.':'Starter kit · 3 apples',claimed?null:'Collect kit',()=>{claimed=true;parcels.push(sample('Apple','🍎',3));render();message('Starter kit sent to Deliveries.')});
  if(active==='My Shop')for(const l of listings.filter(v=>v.mine)){
   line('Simulate a buyer for '+itemName(l.stack),'Complete sale',()=>{
    listings.splice(listings.indexOf(l),1);credit+=95;history.unshift('Sold '+itemName(l.stack)+' · 100 gross · 5 fee · 95 net');render();message('95 credits added after the 5% fee.')
   })
  }
  // A completed action disappears. Avoid directing a repeated key to the next trade.
  if(returnToCategory)categories[tabs.indexOf(active)].focus()
 }
 function render(){selected=drag=null;by('help').textContent='Select an item and its destination, or drag it to another slot.';drawPack();market()}
 by('reset').onclick=reset;reset()
})();
