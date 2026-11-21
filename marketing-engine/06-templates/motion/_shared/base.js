/* Shared helpers. Generated into each block.html by `mb sync`. No Date.now, no Math.random, no timers. */
const MB = (() => {
  const B = BRAND;
  const raw = (window.__hyperframes && window.__hyperframes.getVariables) ? window.__hyperframes.getVariables() : {};
  return {
    params(defaults){ return Object.assign({}, defaults, raw || {}); },
    words(el, text, cls){
      el.textContent = "";
      const out = [];
      String(text).trim().split(/\s+/).forEach((w, i, a) => {
        const s = document.createElement("span");
        s.className = "w" + (cls ? " " + cls : "");
        s.textContent = w;
        el.appendChild(s);
        if (i < a.length - 1) el.appendChild(document.createTextNode(" "));
        out.push(s);
      });
      return out;
    },
    /* arrival: long-tail ease-out, small rise, opacity from 0, never from scale 0 */
    enter(tl, targets, at, o){
      o = o || {};
      tl.fromTo(targets,
        { opacity: 0, y: o.y === undefined ? B.motion.enter_distance_px : o.y, scale: o.scale === undefined ? B.motion.start_scale : o.scale },
        { opacity: 1, y: 0, scale: 1, duration: o.d || B.motion.enter_s, ease: o.ease || B.motion.ease_arrive, stagger: o.stagger === undefined ? 0 : o.stagger },
        at);
    },
    /* focus pull: already on screen and readable at frame 0 (thumbnail-safe: opacity 0.9, blur 3px), then resolves. Long-tail ease-out, no scale(0). */
    focus(tl, targets, at, o){
      o = o || {};
      tl.fromTo(targets,
        { opacity: o.from === undefined ? 0.9 : o.from, y: o.y === undefined ? B.motion.enter_distance_px : o.y, filter: "blur(" + (o.blur || 3) + "px)" },
        { opacity: 1, y: 0, filter: "blur(0px)", duration: o.d || B.motion.enter_s, ease: o.ease || B.motion.ease_arrive, stagger: o.stagger || 0 },
        at);
    },
    /* exit: shorter than the entrance, ease-in allowed only here */
    exit(tl, targets, at, o){
      o = o || {};
      tl.to(targets, { opacity: 0, y: o.y === undefined ? -B.motion.enter_distance_px * 0.5 : o.y, duration: o.d || B.motion.exit_s, ease: B.motion.ease_exit /*exit*/, stagger: o.stagger || 0 }, at);
    },
    /* hairline draw via clip-path, never scale(0) */
    draw(tl, el, at, o){
      o = o || {};
      tl.fromTo(el, { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: o.d || B.motion.move_s, ease: B.motion.ease_draw }, at);
    },
    gate: { nameApproved: B.name_approved === true, priceApproved: B.price_approved === true }
  };
})();
