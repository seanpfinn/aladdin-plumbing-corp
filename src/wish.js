/* Wish engine: shared by the page and the OG video. renderWish(key, p) is deterministic (p 0..1). */
var WISHES = {
  heat:  {color:'#E2552B', lead:'M208 522C224 508 240 498 262 486', segs:['p-supply','p-riser',['p-b1','p-b2','p-b3']], fx:['boiler','rad1','rad2','rad3'], rads:true, flame:true,
          cap:'<b>Heat.</b> From the boiler, up the riser, to every radiator — floor by floor.'},
  hot:   {color:'#E09900', lead:'M208 522C250 504 300 500 330 490', segs:['p-hot','p-hottub'], fx:['heater','tub'], flame:false,
          cap:'<b>Hot water.</b> From the water heater to the tub on the second floor.'},
  leak:  {color:'#1E9CC0', lead:'M208 522C300 566 470 566 556 546', segs:['p-cold',['p-tub','p-kit']], fx:['tub','sink'], drips:true,
          cap:'<b>A leak.</b> Traced from the water main to the fixture — then fixed.'},
  reno:  {color:'#12876F', lead:'M208 522C224 508 240 498 262 486', segs:[['p-supply','p-gas'],['p-riser','p-cold','p-hot'],['p-b1','p-b2','p-b3','p-tub','p-kit','p-hottub']], fx:[], rooms:true, flame:true,
          cap:'<b>A renovation.</b> Every line in the house, re-piped and done right.'},
  cool:  {color:'#2B8FD6', lead:'M208 522C250 430 560 330 490 62', segs:['p-ac','p-ac2'], fx:['condenser','vent3','vent2'], fan:true,
          cap:'<b>Cool air.</b> Central air from the roof to the upper floors.'},
  owner: {color:'#12876F', lead:'M208 522C300 548 360 528 393 504', segs:['p-gas'], fx:['gasmeter','boiler'], tag:true,
          cap:'<b>Building checks.</b> Gas piping inspections, backflow tests, boiler filings.'}
};
var AURA = {rad1:[450,363,30],rad2:[450,271,30],rad3:[450,181,30],tub:[287,270,46],sink:[299,440,30],boiler:[260,523,46],heater:[330,525,34],condenser:[471,48,40],vent3:[389,116,26],vent2:[389,216,26],gasmeter:[393,518,30]};

function wishInit(svg){
  var NS='http://www.w3.org/2000/svg', smoke=svg.querySelector('#smoke'), auras=svg.querySelector('#auras');
  Object.keys(AURA).forEach(function(k){var a=AURA[k],c=document.createElementNS(NS,'circle');c.setAttribute('cx',a[0]);c.setAttribute('cy',a[1]);c.setAttribute('r',a[2]);c.setAttribute('class','aura');c.setAttribute('data-for',k);c.setAttribute('filter','url(#hBlur)');auras.appendChild(c);});
  ['rad1','rad2','rad3'].forEach(function(id){var g=svg.querySelector('#'+id),r=g.querySelector('rect').cloneNode();r.setAttribute('class','glowr');g.insertBefore(r,g.querySelector('path'));});
  Object.keys(WISHES).forEach(function(key){
    var w=WISHES[key], g=document.createElementNS(NS,'g'); g.setAttribute('data-w',key); g.setAttribute('class','wishg'); g.style.display='none';
    var steps=[[w.lead]].concat(w.segs.map(function(s){return [].concat(s);}));
    w._steps=steps.map(function(ids,si){return ids.map(function(id){
      var p=document.createElementNS(NS,'path'); p.setAttribute('d', si===0?id:svg.querySelector('#'+id).getAttribute('d'));
      p.setAttribute('class','smk'); p.setAttribute('filter','url(#hSmokeF)'); g.appendChild(p);
      var L=p.getTotalLength(); p.style.strokeDasharray=L+' '+(L+2); p.style.strokeDashoffset=L; p._L=L; return p;});});
    smoke.appendChild(g);
  });
}
function clamp01(x){return x<0?0:x>1?1:x;}
function ease(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;}
function renderWish(svg,key,p,t){
  var w=WISHES[key]; if(!w) return;
  svg.style.setProperty('--wc',w.color);
  svg.querySelectorAll('.wishg').forEach(function(g){g.style.display=g.getAttribute('data-w')===key?'':'none';});
  var n=w._steps.length, travel=.78; // first 78% = smoke travel, rest = glow settle
  w._steps.forEach(function(paths,i){var a=i/n*travel,b=(i+1)/n*travel,q=ease(clamp01((p-a)/(b-a)));paths.forEach(function(pp){pp.style.strokeDashoffset=(pp._L*(1-q)).toFixed(2);});});
  var on=clamp01((p-.62)/.3);
  svg.querySelectorAll('.aura').forEach(function(c){c.style.opacity=(w.fx.indexOf(c.getAttribute('data-for'))>-1?on*.55:0).toFixed(3);});
  ['rad1','rad2','rad3'].forEach(function(id){svg.querySelector('#'+id).style.setProperty('--on',w.rads?on.toFixed(3):0);});
  var fl=svg.querySelector('#flame'); fl.style.opacity=w.flame?(.25+.75*on).toFixed(3):.25;
  svg.querySelectorAll('.drip').forEach(function(d){d.style.opacity=w.drips?(1-clamp01((p-.7)/.2)).toFixed(3):0;});
  svg.querySelector('#tag').style.opacity=w.tag?on.toFixed(3):0;
  svg.querySelector('.rooms').style.setProperty('--on',w.rooms?on.toFixed(3):0);
  var fan=svg.querySelector('.fan'); if(t!=null){fan.setAttribute('transform','rotate('+((w.fan?on:0)*t*540%360).toFixed(1)+' 471 48)');}
  svg.classList.toggle('fanning',!!w.fan&&on>.5);
}
