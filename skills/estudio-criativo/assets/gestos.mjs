// Consome a timeline GSAP do projeto. Tempos em segundos, sem relógio paralelo.
export function gesto(tl, alvo, tipo, t, distancia=48) {
 const moves={
  pouso:[{scale:.78,opacity:0},{scale:1,opacity:1,duration:.32,ease:'back.out(1.45)'}],
  deslize:[{x:distancia,opacity:0},{x:0,opacity:1,duration:.42,ease:'power3.out'}],
  revelar:[{scaleX:0,transformOrigin:'left center'},{scaleX:1,duration:.52,ease:'power2.inOut'}],
  foco:[{scale:1.04},{scale:1,duration:.7,ease:'sine.out'}]
 };
 if(!Object.hasOwn(moves,tipo)||!Number.isFinite(t)||t<0)throw Error('Gesto ou tempo inválido');
 const [a,b]=moves[tipo];
 return tl.fromTo(alvo,a,{...b,immediateRender:false},t);
}
