document.querySelectorAll('.credential-orbit, .footer-orbit').forEach(art => {
  const footer = art.classList.contains('footer-orbit');
  const panel = art.closest(footer ? '.site-footer' : '.home-credentials');
  const enhanced = footer ? 'has-footer-orbit' : 'has-credential-orbit';
  const labelName = footer ? 'footer lock animation' : 'watermark animation';
  const button = panel?.querySelector('.orbit-toggle');
  if (!button) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const forced = matchMedia('(forced-colors: active)');
  const halves = ['back', 'front'].map(side => {
    const group = art.querySelector('[data-orbit-' + side + ']');
    const tail = Array.from({length: 5}, (_, i) => {
      const square = document.createElementNS('http://www.w3.org/2000/svg','path');
      square.setAttribute('data-orbit-square',String(i));
      square.setAttribute('fill','#ac6971');
      square.setAttribute('opacity',String(.98-i*.15));
      group.prepend(square);
      return square;
    });
    return {tail, paths:[group.querySelector('[data-orbit-wall]'), group.querySelector('[data-orbit-face]')]};
  });
  const tau = Math.PI * 2;
  const arc = 1.75, period = footer ? 5000 : 6800;
  const shape = [[0,3.5],[.15,9.6],[.69,11.5],[.700,11.5],[.701,21],[1,0]];
  const width = u => {
    for (let i = 1; i < shape.length; i++) {
      if (u <= shape[i][0]) {
        const [a,x] = shape[i-1], [b,y] = shape[i];
        return x + (y-x) * Math.max(0,(u-a)/(b-a));
      }
    }
    return 0;
  };
  function project(theta, radius, bevel) {
    const z = Math.sin(theta) * radius;
    const perspective = 520 / (520 - z * .9);
    const x = 117 + Math.cos(theta) * radius * perspective;
    const y = 154 + (z * .37 + bevel) * perspective;
    return x.toFixed(1) + ',' + y.toFixed(1);
  }
  function contour(a, b, tail, bevel) {
    const points = [a,b];
    for (let i=1; i<22; i++) points.push(a + (b-a)*i/22);
    for (const [u] of shape) {
      const angle = tail+u*arc;
      if (angle > a && angle < b) points.push(angle);
    }
    points.sort((x,y)=>x-y);
    return 'M'+points.map(t=>project(t,92+width((t-tail)/arc),bevel)).join('L')+
      'L'+points.reverse().map(t=>project(t,92-width((t-tail)/arc),bevel)).join('L')+'Z';
  }
  function paint(head) {
    const tail=head-arc, commands=[['',''],['','']];
    for (let a=tail; a<head-1e-7;) {
      // Split exactly at the sides of the orbit. The lock is painted between the two layers.
      const b=Math.min(head,(Math.floor((a+1e-7)/Math.PI)+1)*Math.PI);
      const side=Math.sin((a+b)/2)>0?1:0;
      commands[side][0] += contour(a,b,tail,6.3);
      commands[side][1] += contour(a,b,tail,0);
      a=b;
    }
    halves.forEach(({paths},i)=>paths.forEach((path,j)=>path.setAttribute('d',commands[i][j])));
    // Project square tiles into the same orbit plane and split at the lock's depth boundary.
    for (let i=0; i<5; i++) {
      const center=tail-.105-i*.16, size=11-i*1.02, half=size/(2*92);
      const end=center+half, tiles=['',''];
      const near=92+size/2, far=92-size/2;
      for (let a=center-half; a<end-1e-7;) {
        const b=Math.min(end,(Math.floor((a+1e-7)/Math.PI)+1)*Math.PI);
        const side=Math.sin((a+b)/2)>0?1:0;
        tiles[side]+='M'+[project(a,near,0),project(b,near,0),project(b,far,0),project(a,far,0)].join('L')+'Z';
        a=b;
      }
      halves.forEach(({tail:squares},side)=>squares[i].setAttribute('d',tiles[side]));
    }
  }
  let frame=0, last=0, elapsed=0, visible=false, paused=false;
  let shown=false;
  function loop(now) {
    if (!shown || !visible || paused || document.hidden) { frame=0; return; }
    if (!last) last=now;
    if (now-last>=33) {
      elapsed=(elapsed+(now-last))%period;
      last=now;
      paint((2.66+elapsed/period*tau)%tau);
    }
    frame=requestAnimationFrame(loop);
  }
  function sync() {
    shown=!reduced.matches && !forced.matches;
    art.hidden=!shown;
    button.hidden=!shown;
    panel.classList.toggle(enhanced,shown);
    const label=(paused?'Play ':'Pause ')+labelName;
    button.setAttribute('aria-label',label);
    button.title=label;
    button.dataset.paused=String(paused);
    if (shown && visible && !paused && !document.hidden) {
      if (!frame) { last=0; frame=requestAnimationFrame(loop); }
    } else if (frame) { cancelAnimationFrame(frame); frame=0; last=0; }
  }
  paint(2.66);
  // Measure the artwork after scroll/resize. Measuring on demand also works
  // in WebKit when the transformed, negative-z watermark is behind the page.
  let check=0;
  function checkViewport() {
    if (check) return;
    check=requestAnimationFrame(()=>{
      check=0;
      const box=art.getBoundingClientRect();
      const inView=box.height>0 && box.bottom>0 && box.top<innerHeight;
      if (inView!==visible) { visible=inView; sync(); }
    });
  }
  window.addEventListener('scroll',checkViewport,{passive:true});
  window.addEventListener('resize',checkViewport,{passive:true});
  window.addEventListener('pageshow',checkViewport);
  button.addEventListener('click',()=>{paused=!paused; sync();});
  const preferenceChanged=()=>{ sync(); checkViewport(); };
  reduced.addEventListener('change',preferenceChanged);
  forced.addEventListener('change',preferenceChanged);
  document.addEventListener('visibilitychange',sync);
  sync();
  checkViewport();
});
