(() => {
  const form = document.querySelector("[data-cake]");
  const group = document.getElementById("cake");
  if (!form || !group) return;
  const draw = () => {
    const size = form.querySelector("[name=cake_size]:checked");
    const flavor = form.querySelector("[name=flavor]:checked");
    const tiers = Number(size.dataset.tiers);
    const sponge = flavor.dataset.sponge, cream = flavor.dataset.cream;
    const plan = tiers === 0 ? [[110, 62]] : [[220, 78], [168, 66], [118, 58]].slice(0, tiers);
    let y = 270, out = "";
    plan.forEach(([w, h], i) => {
      const x = 160 - w / 2; y -= h;
      let drip = `M${x} ${y + 8}`;
      for (let d = 0; d <= w; d += w / 7) drip += ` Q${x + d + w / 28} ${y + 22 + (i + d) % 3 * 6} ${x + d + w / 14} ${y + 10}`;
      out += `<g class="tier" style="animation-delay:${i * 90}ms"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="${sponge}"/>` +
        `<rect x="${x}" y="${y + h * .55}" width="${w}" height="7" fill="${cream}"/>` +
        `<path d="${drip} L${x + w} ${y + 8} L${x + w} ${y + 4} Q${x + w} ${y} ${x + w - 8} ${y} L${x + 8} ${y} Q${x} ${y} ${x} ${y + 4}Z" fill="#fff4f6"/></g>`;
      y -= 2;
    });
    out += `<g fill="#c2185b"><circle cx="150" cy="${y - 6}" r="7"/><circle cx="170" cy="${y - 5}" r="6"/><path d="M160 ${y - 30}v22" stroke="#7a4a2a" stroke-width="3"/><path d="M160 ${y - 42}c5 4 5 9 0 12c-5-3-5-8 0-12z" fill="#ffb400"/></g>`;
    group.innerHTML = out;
  };
  form.addEventListener("change", draw);
  draw();
})();
