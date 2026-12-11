# Motion page recipe

Route A for `/product-motion`: a `collage-pop` built as live managed motion
on a page section. Adapt the beats for other types from
`motion-types.md`. The runtime contract is `animation-system.md`; this file
does not change it.

## 1. Author the end frame

The section HTML and CSS are the finished frame. Without the motion block
the section must look complete.

```html
<!-- section: range-pop -->
<section id="range-pop" class="range-pop">
  <h2 class="range-pop__title">Six flavours, one fridge</h2>
  <ul class="range-pop__grid">
    <li class="pop-item" style="--tilt:-5deg; --tint:var(--lx-color-accent-soft)">
      <span class="pop-item__card"></span>
      <img class="pop-item__product" src="https://cdn.example.com/strawberry-vanilla.png"
           alt="Strawberry Vanilla can" width="400" height="526">
      <span class="pop-item__label">Strawberry Vanilla</span>
      <span class="pop-item__note">tastes like the 90s</span>
    </li>
    <!-- one li per product, 3 to 8 -->
  </ul>
  <p class="range-pop__offer">Build your 12-pack and save 15%</p>
</section>
```

- Tilts and tints are CSS custom properties so the end frame owns them.
- The offer line is plain copy from the Offer ledger; the section's real
  CTA button stays an ordinary, always-visible control.
- Images are the uploaded transparent cut-outs with explicit sizes.

## 2. Add the motion block

```html
<script
  type="application/lexsis-motion"
  data-motion-id="range-pop"
  data-capabilities="gsap visibility"
  data-mode="entrance"
  data-importance="decorative"
  data-reduced-motion="static"
>
async ({ dom, gsap, visibility }) => {
  const section = dom.query(".range-pop__grid");
  if (!section) return;
  let played = false;
  let cleanupTimeline = () => {};

  const play = () => gsap.withContext((runtime) => {
    const tl = runtime.timeline({ defaults: { ease: "back.out(1.5)" } });
    tl.from(".range-pop__title", { y: 24, opacity: 0, duration: 0.5, ease: "power3.out" })
      .from(".pop-item__card", {
        y: 140, scale: 0.6, rotation: 0, opacity: 0, duration: 0.55, stagger: 0.22
      }, 0.3)
      .from(".pop-item__product", {
        y: 220, rotation: -24, opacity: 0, duration: 0.7, stagger: 0.22,
        ease: "elastic.out(1, 0.65)"
      }, 0.38)
      .from(".pop-item__label", {
        scaleX: 0, transformOrigin: "left center", duration: 0.3, stagger: 0.22
      }, 0.6)
      .from(".pop-item__note", {
        clipPath: "inset(0 100% 0 0)", duration: 0.45, stagger: 0.22, ease: "power2.out"
      }, 0.75)
      .from(".range-pop__offer", { x: -60, opacity: 0, duration: 0.5 }, ">-0.1");
    return () => tl.kill();
  });

  const observer = visibility.observe([section], (entries, instance) => {
    if (played || !entries.some((entry) => entry.isIntersecting)) return;
    played = true;
    instance.unobserve(section);
    Promise.resolve(play()).then((cleanup) => {
      if (typeof cleanup === "function") cleanupTimeline = cleanup;
    });
  }, { threshold: 0.35 });

  return () => {
    observer.disconnect();
    cleanupTimeline();
  };
}
</script>
```

Why it is built this way:

- `from()` tweens animate into the authored state, so a failed or disabled
  module leaves the finished frame (animation-system.md, progressive
  enhancement).
- One timeline, one observer, no loops: it stays well inside the per-page
  limits.
- `rotation: 0` on cards lets the CSS `--tilt` be the resting angle.
- Reduced motion shows the static end frame.

## 3. Compile and review

1. Compile with `lexsis_pages.compile` or `npx @lexsis/cli push ./page --dry-run`.
   Fix every `motion_*`, `unmanaged_*` or capability finding.
2. Confirm the animation manifest lists `gsap` and `visibility` only.
3. Hand back to `/design-page` hosted review at 390 and 1280 with reduced
   motion on and off. Check no frame covers a product, the headline or the
   CTA.
