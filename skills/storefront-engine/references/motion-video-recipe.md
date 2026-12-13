# Motion video recipe

Route B for `/product-motion`: render the moment to MP4 (and WebM for page
hero loops) with Remotion. Use the Remotion agent skills when they are
installed (https://www.remotion.dev/docs/agents/skills). Rendering runs on
the agent's own machine or a remote control session; it does not use Lexsis
credits.

## Project layout

```
motion/
  package.json        remotion, @remotion/cli, react, react-dom
  public/             brand fonts (woff2/ttf), product cut-outs (PNG with alpha)
  src/index.ts        registerRoot(Root)
  src/Root.tsx        one Composition per format, same component
  src/Moment.tsx      the animation
```

```tsx
// src/Root.tsx
import {Composition} from 'remotion';
import {Moment} from './Moment';
export const Root = () => (<>
  <Composition id="Feed" component={Moment} durationInFrames={165} fps={30} width={1080} height={1350} defaultProps={{format: 'feed'}}/>
  <Composition id="Reel" component={Moment} durationInFrames={165} fps={30} width={1080} height={1920} defaultProps={{format: 'reel'}}/>
  <Composition id="Hero" component={Moment} durationInFrames={300} fps={30} width={1920} height={1080} defaultProps={{format: 'hero'}}/>
</>);
```

## Getting cut-outs

1. `lexsis_catalog.get` for each product; read its image URLs.
2. Download at about 800 px wide and check the alpha channel. Shopify
   packshots are often already transparent.
3. When they are not, remove the background per `asset-prep.md` and view
   the result against the original with `lexsis_assets.view` before use.

## The item component (collage-pop)

Each item is card, product, label, note and optional badge, each with its
own spring that starts a few frames after the last.

```tsx
import {Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export const Item = ({item, x, y, at}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f - at;
  const card = spring({frame: t, fps, config: {damping: 12, stiffness: 190}});
  const prod = spring({frame: t - 3, fps, config: {damping: 9, stiffness: 140}});
  const label = spring({frame: t - 9, fps, config: {damping: 14, stiffness: 260}});
  const note = interpolate(t, [12, 24], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const squash = prod > 0.98 ? 1 : 1 + Math.sin(prod * Math.PI) * 0.08;
  return (
    <div style={{position: 'absolute', left: x, top: y, width: 330, height: 380}}>
      <div style={{ /* card */ background: item.tint, borderRadius: 10,
        transform: `translateY(${(1 - card) * 220}px) rotate(${item.tilt * card}deg) scale(${0.5 + 0.5 * card})`,
        opacity: Math.min(1, card * 2.5)}}>
        <span style={{clipPath: `inset(0 ${(1 - note) * 100}% 0 0)`}}>{item.note}</span>
      </div>
      <div style={{ /* label */ transform: `scaleX(${label})`, transformOrigin: 'left center', zIndex: 3}}>{item.name}</div>
      <Img src={staticFile(item.image)} style={{width: 200, transformOrigin: '50% 100%',
        transform: `translateY(${(1 - prod) * 300}px) rotate(${(1 - prod) * -30 - item.tilt * 1.2}deg) scale(${1 / squash}, ${squash})`,
        filter: 'drop-shadow(0 26px 22px rgba(0,0,0,.3))'}}/>
    </div>
  );
};
```

Stagger items 6 to 8 frames apart (`at={14 + i * 7}`). Start the accent
beat (offer, CTA pill) about 1 s after the last item lands. Load brand fonts
with `@font-face` pointing at `staticFile(...)`.

Other types reuse the same parts: `shelf-lineup` changes the entrance to
`translateX` along one baseline; `variant-swap` sequences items with
`<Sequence>` and interpolates the background colour; `ingredient-orbit`
springs ingredients from the centre to fixed ring positions;
`callout-draw` animates an SVG line's `strokeDashoffset` then pops the
label.

## Render and export

```text
npx remotion render src/index.ts Feed out/feed.mp4
npx remotion render src/index.ts Reel out/reel.mp4
npx remotion render src/index.ts Hero out/hero.mp4
# Page hero loop: WebM, small file, and a poster from the end frame
ffmpeg -i out/hero.mp4 -c:v libvpx-vp9 -b:v 0 -crf 38 -an out/hero.webm
ffmpeg -sseof -0.1 -i out/hero.mp4 -frames:v 1 -q:v 3 out/hero-poster.jpg
```

For a seamless hero loop make the last second ease back into the first
frame, or crossfade the tail over the head. Keep the page loop under
1.5 MB (`assets/video-rules.md`).

## Contact sheet

```text
ffmpeg -i out/feed.mp4 -vf "select='eq(n\,20)+eq(n\,45)+eq(n\,75)+eq(n\,160)',scale=400:-1,tile=4x1" \
  -frames:v 1 -fps_mode vfr out/contact.png
```

Review the sheet at that size before uploading. From a shell, upload the
render with `lexsis_asset_import.upload_url` and run the curl it returns;
otherwise use `lexsis_asset_upload.upload`.
